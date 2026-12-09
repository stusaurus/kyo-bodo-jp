const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright');
const prefix='/kyo-bodo-jp/',slug='wavelength',product='games/wavelength/',guide='guides/rules/wavelength/',entry=['journal/game-mechanisms/','scenes/two-player/','scenes/friends/','scenes/large-group/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="wavelength"][data-track^="rakuten"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
(async()=>{
 const before=await serve('baseline/site'),after=await serve('repo/site'),outs=[];
 try{for(const engine of ['chromium','webkit']){
 const b=await pw[engine].launch(engine==='chromium'?{executablePath:process.env.CHROMIUM_BINARY,args:['--no-sandbox']}:{});
 try{for(const width of [320,390,1440]){
 const mobile=width<500,pc=await b.newContext({viewport:{width,height:870},hasTouch:mobile,reducedMotion:'reduce'});
 try{
 const p=await pc.newPage(),errors=[];p.setDefaultTimeout(18000);
 p.on('pageerror',x=>errors.push(x.message));await p.route(/^https?:\/\//,r=>r.request().url().startsWith(before.url)||r.request().url().startsWith(after.url)?r.continue():r.abort());
 await p.goto(before.url+product);const old=await buy(p);A.equal(old.length>0,true);
 await p.goto(after.url+product);A.deepEqual(await buy(p),old);
 A.match(await p.locator('main').innerText(),/2〜12人[\s\S]*30〜45分/);
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('wavelength'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'ウェーブレングス遊び方ガイド');
 A.ok(await p.locator('main h1').evaluate(e=>e.getBoundingClientRect().right<=innerWidth));await p.locator('.wl-street-image').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.wl-guide button,.wl-guide input,.wl-guide canvas,.wl-guide iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 A.ok(await p.locator('.wl-dials a,.wl-references a').evaluateAll(a=>a.every(e=>e.getBoundingClientRect().height>=44)));
 if(mobile)await p.locator('.wl-guide').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  const target=after.url+entry[i];
  const response=await p.goto(target,{waitUntil:'domcontentloaded'});
  A.equal(response.status(),200,target);
  const x=p.locator('a[href="'+prefix+guide+'#wl-example"]');
  await x.waitFor({state:'visible'});
  A.equal(await x.count(),1,p.url()+' anchor '+(await p.title()));
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#wl-example');
  const panel=p.locator('.wl-show');
  A.match(await panel.innerText(),/放課後の商店街/);
  A.match(await panel.innerText(),/手番チーム[\s\S]*3点[\s\S]*相手チーム[\s\S]*1点/);
  A.equal(await panel.locator('svg').count(),1);A.ok(await hasRoom(p));
 }
 A.match(await p.locator('#wl-small').innerText(),/2〜5人[\s\S]*左右を予想する相手はいません/);
 A.match(await p.locator('.wl-facts').innerText(),/2〜12人以上[\s\S]*約30〜45分[\s\S]*14歳以上/);
 const route=p.locator('a[href="'+prefix+'journal/game-mechanisms/#experience-wavelength"]');
 A.equal(await route.count(),1);await route.press('Enter');await p.waitForURL('**/journal/game-mechanisms/#experience-wavelength');
 const again=p.locator('a[href="'+prefix+guide+'#wl-example"]');await again.press('Enter');await p.waitForURL('**/'+guide+'#wl-example');
 await p.locator('.wl-show').screenshot({path:'proof/'+engine+'-'+width+'-transcript.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).press('Enter');await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/short/');
 A.equal(await p.locator('[data-short-game=wavelength]').count(),0);

 await p.goto(after.url+guide);
 A.match(await p.locator('#wl-start').innerText(),/先攻0点、後攻1点[\s\S]*4点の部分が全部見えなければ/);
 A.match(await p.locator('#wl-finish').innerText(),/手番側が4点なら相手は0点[\s\S]*まだ負けているなら[\s\S]*どちらかが10点に達した/);
 A.equal(await p.locator('a[href="https://hobbyjapan.games/wavelength/"]').count(),1);
 A.deepEqual(await p.locator('.wl-wave svg text').allTextContents(),['2','3','4','3','2']);
 A.ok(await p.locator('.wl-street-image').evaluate(el=>el.naturalWidth===1080&&el.naturalHeight===720));
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,nonInteractive:true,unlistedInShort:true,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
