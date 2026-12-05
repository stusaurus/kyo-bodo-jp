const pw=require(process.env.PW_WRAPPER||'playwright'),http=require('node:http'),fs=require('node:fs'),path=require('node:path'),A=require('node:assert/strict');
const root=path.resolve('site'),prefix='/kyo-bodo-jp/',eng=process.env.ENGINE||'chromium';
const out=path.resolve('audit-results/rules-guides');
const all=[['lost-cities','example'],['patchwork','pw-example'],['bandido','example'],['scout','sc-example'],['love-letter','example'],['the-mind','mind-example'],['lama','lama-score'],['the-game','tg-example'],['coyote','cy-example'],['blokus','bk-example']];
const only=process.argv.slice(2),targets=only.length?all.filter(([id])=>only.includes(id)):all;
A.ok(targets.length&&(!only.length||targets.length===only.length));fs.mkdirSync(out,{recursive:true});
const server=http.createServer((req,res)=>{const u=new URL(req.url,'http://127.0.0.1'),v=path.resolve(root,u.pathname.slice(prefix.length));if(!u.pathname.startsWith(prefix)||!(v===root||v.startsWith(root+path.sep)))return res.writeHead(404).end();const f=fs.existsSync(v)&&fs.statSync(v).isDirectory()?path.join(v,'index.html'):v;if(!fs.existsSync(f))return res.writeHead(404).end();res.writeHead(200,{'Content-Type':{'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(res);});
(async()=>{await new Promise(r=>server.listen(0,'127.0.0.1',r));const b=await pw[eng].launch();try{
 for(const width of (process.env.ONLY_WIDTH?[Number(process.env.ONLY_WIDTH)]:[320,390,1440]))for(const [id,example] of targets){
 const p=await b.newPage({viewport:{width,height:900},hasTouch:width<500}),errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.route(/googletagmanager\.com|google-analytics\.com/i,x=>x.abort());
 const origin='http://127.0.0.1:'+server.address().port+prefix;
 await p.goto(origin+'games/'+id+'/',{waitUntil:'domcontentloaded'});
 const entry=p.getByRole('link',{name:'遊び方を詳しく見る'});await entry.click();await p.waitForURL('**/guides/rules/'+id+'/');await p.locator('main h1').waitFor({state:'visible'});
 A.ok(p.url().endsWith('/guides/rules/'+id+'/'));A.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));A.equal(await p.locator('h1').count(),1);
 A.equal(await p.locator('a[data-affiliate]').count(),0);
 A.ok((await p.locator('link[rel=canonical]').getAttribute('href')).endsWith('/guides/rules/'+id+'/'));
 A.equal(await p.locator('article canvas,article iframe,article button').count(),0);
 if(id==='blokus'){
  const cover=p.locator('.bk');
  A.equal(await p.locator('meta[name=robots]').count(),0);
  A.equal(await cover.locator('.bk-cases > li').count(),3);
  for(const el of await cover.locator('.bk-nav a').all()){const rect=await el.boundingBox();A.ok(rect&&rect.height>=44&&rect.width>=44);}
  const instructions=cover.locator('#bk-score summary').first();await instructions.click();A.ok(await cover.locator('#bk-score details').first().evaluate(x=>x.open));
  A.match(await cover.innerText(),/0746775363840/);A.match(await cover.innerText(),/15〜20分/);
  await cover.locator('#bk-score').screenshot({path:out+'/'+eng+'-blokus-score-'+width+'.png',animations:'disabled'});
  const times=await p.evaluate(()=>{const n=performance.getEntriesByType('navigation')[0];return {html:n.decodedBodySize,ready:n.domContentLoadedEventEnd,resources:performance.getEntriesByType('resource').length};});
  console.log('local measured',eng,width,times);
 }
 const link=p.locator('nav a[href="#'+example+'"]').first();await link.waitFor({state:"visible"});const box=await link.boundingBox();A.ok(box&&box.height>=44,JSON.stringify({id,eng,width,box}));
 await link.click();A.equal(new URL(p.url()).hash,'#'+example);
 await p.locator('#'+example).screenshot({path:out+'/'+eng+'-'+id+'-example-'+width+'.png',animations:'disabled'});
 await p.goto(origin+'guides/rules/'+id+'/',{waitUntil:'domcontentloaded'});
 await p.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}));
 await p.waitForFunction(()=>Math.abs(window.scrollY)<2);
 A.equal(new URL(p.url()).hash,'');
 await p.screenshot({path:out+'/'+eng+'-'+id+'-hero-'+width+'.png',animations:'disabled'});
 await p.locator('main a[href="'+prefix+'games/'+id+'/"]').first().click();await p.waitForURL('**/games/'+id+'/');A.ok(p.url().endsWith('/games/'+id+'/'));A.deepEqual(errors,[]);await p.close();
 console.log(eng,id,width,'actual entry, example, return; overflow and console clean');
 }
}finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exit(1)});
