const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright');
const prefix='/kyo-bodo-jp/',slug='sagrada',product='games/sagrada/',guide='guides/rules/sagrada/',entry=['journal/game-mechanisms/','scenes/two-player/','scenes/solo/','scenes/think/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const outbound=p=>p.locator('[data-game-id="sagrada"][data-track^="rakuten"]').evaluateAll(rows=>rows.map(x=>[x.getAttribute('href'),x.dataset.track,x.dataset.source,x.target,x.rel]));
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="sagrada"][data-track^="rakuten"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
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
 A.match(await p.locator('main').innerText(),/1〜4人[\s\S]*30〜45分/);
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('sagrada'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'サグラダ遊び方ガイド');
 A.ok(await p.locator('main h1').evaluate(e=>e.getBoundingClientRect().right<=innerWidth));await p.locator('.sg-glazier-art').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.sg-folio button,.sg-folio input,.sg-folio canvas,.sg-folio iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 A.ok(await p.locator('.sg-ribbon a,.sg-sources a').evaluateAll(a=>a.every(e=>e.getBoundingClientRect().height>=44)));
 if(mobile)await p.locator('.sg-folio').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  const target=after.url+entry[i];
  const response=await p.goto(target,{waitUntil:'domcontentloaded'});
  A.equal(response.status(),200,target);
  const x=p.locator('a[href="'+prefix+guide+'#sg-neighbor"]');
  await x.waitFor({state:'visible'});
  A.equal(await x.count(),1,p.url()+' anchor '+(await p.title()));
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#sg-neighbor');
  const panel=p.locator('.sg-panel');
  A.match(await panel.innerText(),/青の2と黄の4。両方の隣に置けるのは？/);
  A.match(await panel.innerText(),/斜めだけで接する場合は、同じ色・同じ出目でも構いません/);
  A.equal(await panel.locator('ol li').count(),3); A.ok(await hasRoom(p));
 }
 await p.locator('.sg-panel').screenshot({path:'proof/'+engine+'-'+width+'-transcript.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).press('Enter');await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/short/');
 A.equal(await p.locator('[data-short-game=sagrada]').count(),0);

 await p.goto(after.url+guide);
 A.match(await p.locator('#sg-start').innerText(),/人数×2＋1個[\s\S]*A → B → B → A/);
 A.match(await p.locator('#sg-neighbor').innerText(),/最初は窓の端か角[\s\S]*マスに色や数字の指定/);
 A.match(await p.locator('#sg-score').innerText(),/空きマス[\s\S]*毎ラウンド4個[\s\S]*高い[\s\S]*1マス−3点/);
 A.equal(await p.locator('a[href="https://floodgategames.com/Sagrada/Sagrada-Rules-Floodgate-Games-SA01.pdf"]').count(),1);
 A.deepEqual(await p.locator('.sg-inspection li > strong:first-child').allTextContents(),['青の5：置けない','緑の2：置けない','紫の3：置ける']);
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,nonInteractive:true,unlistedInShort:true,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
