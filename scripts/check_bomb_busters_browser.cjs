const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright');
const prefix='/kyo-bodo-jp/',slug='bomb-busters',product='games/bomb-busters/',guide='guides/rules/bomb-busters/',entry=['journal/game-mechanisms/','scenes/two-player/','scenes/friends/','scenes/cooperative/','scenes/think/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="bomb-busters"][data-track^="rakuten"],[data-game-id="bomb-busters"][data-track^="yahoo"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
(async()=>{
 const before=await serve('baseline'),after=await serve('repo/site'),outs=[];
 try{for(const engine of ['chromium','webkit']){
 const b=await pw[engine].launch(engine==='chromium'?{executablePath:process.env.CHROMIUM_BINARY,args:['--no-sandbox']}:{});
 try{for(const width of [320,390,1440]){
 const mobile=width<500,pc=await b.newContext({viewport:{width,height:870},hasTouch:mobile,reducedMotion:'reduce'});
 try{
 const p=await pc.newPage(),errors=[];p.setDefaultTimeout(18000);
 p.on('pageerror',x=>errors.push(x.message));await p.route(/^https?:\/\//,r=>r.request().url().startsWith(before.url)||r.request().url().startsWith(after.url)?r.continue():r.abort());
 await p.goto(before.url+product);const old=await buy(p);A.equal(old.length>0,true);
 await p.goto(after.url+product);A.deepEqual(await buy(p),old);
 A.match(await p.locator('main').innerText(),/2〜5人[\s\S]*30分/);
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('bomb-busters'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'ボムバスターズ遊び方ガイド');
 A.ok(await p.locator('main h1').evaluate(e=>e.getBoundingClientRect().right<=innerWidth));await p.locator('.bb-hero-art').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.bb-guide button,.bb-guide input,.bb-guide canvas,.bb-guide iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 A.ok(await p.locator('.bb-nav a,.bb-sources a').evaluateAll(a=>a.every(e=>e.getBoundingClientRect().height>=44)));
 if(mobile)await p.locator('.bb-guide').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  const target=after.url+entry[i];
  const response=await p.goto(target,{waitUntil:'domcontentloaded'});
  A.equal(response.status(),200,target);
  const x=p.locator('a[href="'+prefix+guide+'#bb-match"]');
  await x.waitFor({state:'visible'});
  A.equal(await x.count(),1,p.url()+' anchor '+(await p.title()));
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#bb-match');
  const panel=p.locator('.bb-radar');
  A.deepEqual(await panel.locator('.bb-tiles').allTextContents(),['5','3','?','8']);
  A.equal(await p.locator('[data-bb-outcome]').count(),2);
  A.match(await p.locator('[data-bb-outcome="match"]').innerText(),/5 ＋ 5[\s\S]*2枚を解除/);
  A.match(await p.locator('[data-bb-outcome="miss"]').innerText(),/ダイヤル＋1[\s\S]*「7」の情報トークン/);
  A.ok(await hasRoom(p));
 }
 A.match(await p.locator('.bb-facts').innerText(),/2〜5人[\s\S]*30分[\s\S]*10歳以上/);
 const route=p.locator('a[href="'+prefix+'journal/game-mechanisms/#experience-bomb-busters"]');
 A.equal(await route.count(),1);await route.press('Enter');await p.waitForURL('**/journal/game-mechanisms/#experience-bomb-busters');
 const again=p.locator('a[href="'+prefix+guide+'#bb-match"]');await again.press('Enter');await p.waitForURL('**/'+guide+'#bb-match');
 await p.locator('.bb-radar').screenshot({path:'proof/'+engine+'-'+width+'-support.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).press('Enter');await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/short/');
 A.equal(await p.locator('a[href="'+prefix+guide+'#bb-match"]').count(),0);
 await p.goto(after.url+guide);
 A.match(await p.locator('#bb-setup').innerText(),/2人は各2台[\s\S]*一人1枚/);
 A.match(await p.locator('#bb-talk').innerText(),/自分のタイルの数字[\s\S]*全員のスタンドが空/);
 A.equal(await p.locator('a[href="https://www.engames-s.com/product/3642"]').count(),1);
 await p.locator('.bb-outcomes').screenshot({path:'proof/'+engine+'-'+width+'-outcomes.jpg',type:'jpeg',quality:86});
 const art=p.locator('.bb-hero-art'), size=await art.evaluate(async el=>{await el.decode();return [el.naturalWidth,el.naturalHeight,el.complete]});
 A.ok(size[0]>0&&size[1]>0&&size[2],JSON.stringify(size));
 A.equal(await art.getAttribute('width'),'1060');A.equal(await art.getAttribute('height'),'680');
 A.match(new URL(await art.getAttribute('src'),p.url()).pathname,/bomb-busters-signal-archive[.]svg$/);
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,artNaturalSize:size.slice(0,2),nonInteractive:true,unlistedIn20Minutes:true,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
