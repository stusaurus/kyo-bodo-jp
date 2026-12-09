const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright');
const prefix='/kyo-bodo-jp/',slug='wingspan',product='games/wingspan/',guide='guides/rules/wingspan/',entry=['journal/game-mechanisms/','scenes/solo/','scenes/long/','scenes/think/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const outbound=p=>p.locator('[data-game-id="wingspan"][data-track^="rakuten"]').evaluateAll(rows=>rows.map(x=>[x.getAttribute('href'),x.dataset.track,x.dataset.source,x.target,x.rel]));
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="wingspan"][data-track^="rakuten"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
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
 A.match(await p.locator('main').innerText(),/1〜5人[\s\S]*40〜70分/);
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('wingspan'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'ウイングスパンの遊び方');await p.locator('.wn-marsh-art').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.wn-notebook button,.wn-notebook input,.wn-notebook canvas,.wn-notebook iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 A.ok(await p.locator('.wn-jump a').evaluateAll(a=>a.every(e=>e.getBoundingClientRect().height>=44)));
 if(mobile)await p.locator('.wn-notebook').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  const target=after.url+entry[i];
  const response=await p.goto(target,{waitUntil:'domcontentloaded'});
  A.equal(response.status(),200,target);
  const x=p.locator('a[href="'+prefix+guide+'#wn-chain"]');
  await x.waitFor({state:'visible'});
  A.equal(await x.count(),1,p.url()+' anchor '+(await p.title()));
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#wn-chain');
  const panel=p.locator('.wn-wetland');
  A.match(await panel.innerText(),/左端の空き枠で、まず2枚引く/);
  A.match(await panel.innerText(),/森林・草原の鳥はこの手番の連鎖に入りません/);
  A.equal(await panel.locator('ol li').count(),3); A.ok(await hasRoom(p));
 }
 await p.locator('.wn-wetland').screenshot({path:'proof/'+engine+'-'+width+'-transcript.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).click();await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/short/');
 A.equal(await p.locator('[data-short-game=wingspan]').count(),0);
 await p.goto(after.url+'scenes/two-player/');
 A.equal(await p.locator('a[href="'+prefix+guide+'#wn-chain"]').count(),0);
 await p.goto(after.url+guide);
 A.match(await p.locator('#wn-habitat').innerText(),/鳥カード5枚[\s\S]*餌を1個戻し/);
 A.match(await p.locator('#wn-rounds').innerText(),/8 → 7 → 6 → 5/);
 A.equal(await p.locator('a[href="https://arclightgames.jp/product/437byw/"]').count(),1);
 A.deepEqual(await p.locator('.wn-flight strong').allTextContents(),['左端の空き枠で、まず2枚引く','右の鳥へ','左の鳥へ']);
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,nonInteractive:true,unlistedInShortAndTwoPlayer:true,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
