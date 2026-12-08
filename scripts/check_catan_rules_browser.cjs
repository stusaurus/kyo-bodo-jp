const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require('playwright');
const prefix='/kyo-bodo-jp/',slug='catan',product='games/catan/',guide='guides/rules/catan/',entry=['journal/game-mechanisms/','scenes/family/','scenes/friends/','scenes/long/','guides/three-player/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const outbound=p=>p.locator('[data-game-id="catan"][data-track^="rakuten"]').evaluateAll(rows=>rows.map(x=>[x.getAttribute('href'),x.dataset.track,x.dataset.source,x.target,x.rel]));
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="catan"][data-track^="rakuten"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
(async()=>{
 const before=await serve('baseline/site'),after=await serve('repo/site'),outs=[];
 try{for(const engine of ['chromium','webkit']){
 const b=await pw[engine].launch(engine==='chromium'?{executablePath:process.env.CHROMIUM_BINARY,args:['--no-sandbox']}:{});
 try{for(const width of [320,390,1440]){
 const mobile=width<500,pc=await b.newContext({viewport:{width,height:870},hasTouch:mobile});
 try{
 const p=await pc.newPage(),errors=[];p.setDefaultTimeout(9000);
 p.on('pageerror',x=>errors.push(x.message));await p.route(/^https?:\/\//,r=>r.request().url().startsWith(before.url)||r.request().url().startsWith(after.url)?r.continue():r.abort());
 await p.goto(before.url+product);const old=await buy(p);A.equal(old.length,2);
 await p.goto(after.url+product);A.deepEqual(await buy(p),old);
 A.match(await p.locator('main').innerText(),/3〜4人[\s\S]*60分/);
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('catan'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'カタンの遊び方');await p.locator('.ct-coast').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.ct-folio button,.ct-folio input,.ct-folio canvas,.ct-folio iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 A.ok(await p.locator('.ct-nav a').evaluateAll(a=>a.every(e=>e.getBoundingClientRect().height>=44)));
 if(mobile)await p.locator('.ct-coast').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  await p.goto(after.url+entry[i]);const x=p.locator('a[href="'+prefix+guide+'#ct-market"]');
  A.equal(await x.count(),1);
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#ct-market');
  const panel=p.locator('.ct-trade');
  A.match(await panel.innerText(),/木材1枚を渡して羊毛1枚を受け取る/);
  A.match(await panel.innerText(),/木材とレンガで街道を1本伸ばし/);
  A.equal(await panel.locator('ol li').count(),3); A.ok(await hasRoom(p));
 }
 await p.locator('.ct-trade').screenshot({path:'proof/'+engine+'-'+width+'-transcript.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).click();await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/short/');
 A.equal(await p.locator('[data-short-game=catan]').count(),0);
 await p.goto(after.url+'scenes/two-player/');
 A.equal(await p.locator('a[href="'+prefix+guide+'#ct-market"]').count(),0);
 await p.goto(after.url+guide);
 A.match(await p.locator('#ct-seven').innerText(),/8枚以上[\s\S]*端数は切り捨て/);
 A.match(await p.locator('#ct-settlement').innerText(),/自分の手番で10点以上/);
 A.equal(await p.locator('a[href="https://gp-inc.biz/items/catan-standard/"]').count(),1);
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,nonInteractive:true,unlistedInShortAndTwoPlayer:true,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
