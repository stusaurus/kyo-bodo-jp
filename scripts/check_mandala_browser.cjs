const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright');
const prefix='/kyo-bodo-jp/',slug='mandala',product='games/mandala/',guide='guides/rules/mandala/',entry=['journal/game-mechanisms/','scenes/two-player/','scenes/short/','scenes/couple/','scenes/think/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="mandala"][data-track^="rakuten"],[data-game-id="mandala"][data-track^="yahoo"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
(async()=>{
 const before=await serve('baseline'),after=await serve('repo/site'),outs=[];
 try{for(const engine of ['chromium','webkit']){
 const b=await pw[engine].launch(engine==='chromium'?{executablePath:process.env.CHROMIUM_BINARY,args:['--no-sandbox']}:{});
 try{for(const width of [320,390,1440]){
 const mobile=width<500,pc=await b.newContext({viewport:{width,height:870},hasTouch:mobile,reducedMotion:'reduce'});
 try{
 const p=await pc.newPage(),errors=[];p.setDefaultTimeout(18000);
 p.on('pageerror',x=>errors.push(x.message));await p.route(/^https?:\/\//,r=>r.request().url().startsWith(before.url)||r.request().url().startsWith(after.url)?r.continue():r.abort());
 await p.goto(before.url+product,{waitUntil:'domcontentloaded'});const old=await buy(p);A.equal(old.length>0,true);
 await p.goto(after.url+product,{waitUntil:'domcontentloaded'});A.deepEqual(await buy(p),old);
 A.match(await p.locator('main').innerText(),/2人(?:専用|対応)?[\s\S]*20分/);
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('mandala'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'マンダラ遊び方ガイド');
 A.ok(await p.locator('main h1').evaluate(e=>e.getBoundingClientRect().right<=innerWidth));await p.locator('.md-sand-art').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.md-guide button,.md-guide input,.md-guide canvas,.md-guide iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 const targets=await p.locator('.md-menu a,.md-source a').evaluateAll(a=>a.map(e=>[e.textContent,e.getBoundingClientRect().height,getComputedStyle(e).display]));A.ok(targets.every(t=>t[1]>=44),JSON.stringify(targets));
 if(mobile)await p.locator('.md-guide').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  const target=after.url+entry[i];
  const response=await p.goto(target,{waitUntil:'domcontentloaded'});
  A.equal(response.status(),200,target);
  const x=p.locator('a[href="'+prefix+guide+'#md-six"]');
  await x.waitFor({state:'visible'});
  A.equal(await x.count(),1,p.url()+' anchor '+(await p.title()));
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#md-six');
  const panel=p.locator('.md-zones');
  A.deepEqual(await panel.locator('.md-swatches b').allTextContents(),['赤 2枚','橙 1枚','紫 2枚','黄 1枚','黒 1枚','緑 1枚']);
  A.equal(await p.locator('[data-md-choice]').count(),2);
  A.match(await p.locator('[data-md-choice="purple"]').innerText(),/紫2枚 × 4点 ＝ 8点/);
  A.match(await p.locator('[data-md-choice="yellow"]').innerText(),/この1枚は0点/);
  A.ok(await hasRoom(p));
 }
 A.match(await p.locator('.md-facts').innerText(),/2人(?:専用|対応)?[\s\S]*20分[\s\S]*7歳以上/);
 const route=p.locator('a[href="'+prefix+'journal/game-mechanisms/#experience-mandala"]');
 A.equal(await route.count(),1);await route.press('Enter');await p.waitForURL('**/journal/game-mechanisms/#experience-mandala');
 const again=p.locator('a[href="'+prefix+guide+'#md-six"]');await again.press('Enter');await p.waitForURL('**/'+guide+'#md-six');
 await p.locator('.md-zones').screenshot({path:'proof/'+engine+'-'+width+'-support.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).press('Enter');await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/cooperative/',{waitUntil:'domcontentloaded'});
 A.equal(await p.locator('a[href="'+prefix+guide+'#md-six"]').count(),0);
 await p.goto(after.url+guide,{waitUntil:'domcontentloaded'});
 A.match(await p.locator('#md-prepare').innerText(),/手札を6枚[\s\S]*裏向きで2枚/);
 A.match(await p.locator('#md-end').innerText(),/高得点[\s\S]*6色目/);
 A.equal(await p.locator('a[href="https://hobbyjapan.games/mandala/"]').count(),1);
 await p.locator('.md-ledgers').screenshot({path:'proof/'+engine+'-'+width+'-outcomes.jpg',type:'jpeg',quality:86});
 const art=p.locator('.md-sand-art'), size=await art.evaluate(async el=>{await el.decode();return [el.naturalWidth,el.naturalHeight,el.complete]});
 A.ok(size[0]>0&&size[1]>0&&size[2],JSON.stringify(size));
 A.equal(await art.getAttribute('width'),'1080');A.equal(await art.getAttribute('height'),'520');
 A.match(new URL(await art.getAttribute('src'),p.url()).pathname,/mandala-pigment-delta[.]svg$/);
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,artNaturalSize:size.slice(0,2),nonInteractive:true,correctShortAndNotCooperative:true,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
