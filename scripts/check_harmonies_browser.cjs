const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright');
const prefix='/kyo-bodo-jp/',slug='harmonies',product='games/harmonies/',guide='guides/rules/harmonies/',entry=['journal/game-mechanisms/','scenes/two-player/','scenes/family/','scenes/solo/','scenes/think/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const outbound=p=>p.locator('[data-game-id="harmonies"][data-track^="rakuten"]').evaluateAll(rows=>rows.map(x=>[x.getAttribute('href'),x.dataset.track,x.dataset.source,x.target,x.rel]));
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="harmonies"][data-track^="rakuten"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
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
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('harmonies'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'ハーモニーズ遊び方ガイド');
 A.ok(await p.locator('main h1').evaluate(e=>e.getBoundingClientRect().right<=innerWidth));await p.locator('.ha-riparian-art').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.ha-survey button,.ha-survey input,.ha-survey canvas,.ha-survey iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 A.ok(await p.locator('.ha-map-nav a,.ha-sources a').evaluateAll(a=>a.every(e=>e.getBoundingClientRect().height>=44)));
 if(mobile)await p.locator('.ha-survey').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  const target=after.url+entry[i];
  const response=await p.goto(target,{waitUntil:'domcontentloaded'});
  A.equal(response.status(),200,target);
  const x=p.locator('a[href="'+prefix+guide+'#ha-height"]');
  await x.waitFor({state:'visible'});
  A.equal(await x.count(),1,p.url()+' anchor '+(await p.title()));
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#ha-height');
  const panel=p.locator('.ha-cutaway');
  A.match(await panel.innerText(),/高さ2の樹木なら、茶1枚の上に緑1枚。/);
  A.match(await panel.innerText(),/高さ1でも3でも置けません/);
  A.equal(await panel.locator('.ha-column').count(),3); A.ok(await hasRoom(p));
 }
 A.match(await p.locator('#ha-settle').innerText(),/反転して初めて一致[\s\S]*同じマスに動物駒を2個は置けません/);
 A.equal(await p.locator('.ha-column[data-target=true]').innerText().then(s=>s.replace(/\s+/g,'')),'高さ2茶1＋緑1');
 A.match(await p.locator('.ha-stamp').innerText(),/公式目安 約30分/);
 const route=p.locator('a[href="'+prefix+'journal/game-mechanisms/#experience-harmonies"]');
 A.equal(await route.count(),1);await route.press('Enter');await p.waitForURL('**/journal/game-mechanisms/#experience-harmonies');
 const again=p.locator('a[href="'+prefix+guide+'#ha-height"]');await again.press('Enter');await p.waitForURL('**/'+guide+'#ha-height');
 await p.locator('.ha-cutaway').screenshot({path:'proof/'+engine+'-'+width+'-transcript.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).press('Enter');await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/short/');
 A.equal(await p.locator('[data-short-game=harmonies]').count(),0);

 await p.goto(after.url+guide);
 A.match(await p.locator('#ha-grove').innerText(),/同じ場所のトークンを3個[\s\S]*任意・何回でも/);
 A.match(await p.locator('#ha-height').innerText(),/空いているマスなら[\s\S]*動物駒のマス/);
 A.match(await p.locator('#ha-score').innerText(),/空きマスが2つ以下[\s\S]*選ばなかった6個[\s\S]*コウノトリ」は6点/);
 A.equal(await p.locator('a[href="https://hobbyjapan.games/harmonies/"]').count(),1);
 A.deepEqual(await p.locator('.ha-altitudemap .ha-column > strong').allTextContents(),['高さ1','高さ2','高さ3']);
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,nonInteractive:true,unlistedInShort:true,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
