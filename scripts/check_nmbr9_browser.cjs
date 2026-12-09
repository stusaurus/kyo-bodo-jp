const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright');
const prefix='/kyo-bodo-jp/',slug='nmbr9',product='games/nmbr9/',guide='guides/rules/nmbr9/',entry=['journal/game-mechanisms/','scenes/solo/','scenes/short/','scenes/family/','scenes/think/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="nmbr9"][data-track^="rakuten"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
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
 A.match(await p.locator('main').innerText(),/1〜4人[\s\S]*20分/);
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('nmbr9'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'ナンバーナイン遊び方ガイド');
 A.ok(await p.locator('main h1').evaluate(e=>e.getBoundingClientRect().right<=innerWidth));await p.locator('.nm-hero-art').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.nm-guide button,.nm-guide input,.nm-guide canvas,.nm-guide iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 A.ok(await p.locator('.nm-rail a,.nm-refs a').evaluateAll(a=>a.every(e=>e.getBoundingClientRect().height>=44)));
 if(mobile)await p.locator('.nm-guide').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  const target=after.url+entry[i];
  const response=await p.goto(target,{waitUntil:'domcontentloaded'});
  A.equal(response.status(),200,target);
  const x=p.locator('a[href="'+prefix+guide+'#nm-support"]');
  await x.waitFor({state:'visible'});
  A.equal(await x.count(),1,p.url()+' anchor '+(await p.title()));
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#nm-support');
  const panel=p.locator('.nm-sheet');
  A.deepEqual(await panel.locator('.nm-case-line b').allTextContents(),['置ける','置けない','置けない']);
  A.equal(await panel.locator('svg').count(),3);
  A.equal(await panel.locator('[data-nm-case="gap"] svg text').last().textContent(),'B');
  A.equal(await panel.locator('[data-nm-case="gap"] svg text').filter({hasText:"空"}).count(),1);
  A.ok(await hasRoom(p));
 }
 A.match(await p.locator('.nm-facts').innerText(),/1〜4人[\s\S]*20分[\s\S]*8歳以上/);
 const route=p.locator('a[href="'+prefix+'journal/game-mechanisms/#experience-nmbr9"]');
 A.equal(await route.count(),1);await route.press('Enter');await p.waitForURL('**/journal/game-mechanisms/#experience-nmbr9');
 const again=p.locator('a[href="'+prefix+guide+'#nm-support"]');await again.press('Enter');await p.waitForURL('**/'+guide+'#nm-support');
 await p.locator('.nm-sheet').screenshot({path:'proof/'+engine+'-'+width+'-support.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).press('Enter');await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/cooperative/');
 A.equal(await p.locator('a[href="'+prefix+guide+'#nm-support"]').count(),0);
 await p.goto(after.url+guide);
 A.match(await p.locator('#nm-start').innerText(),/全部で20枚[\s\S]*置き場所を決めたら動かしません/);
 A.match(await p.locator('#nm-score').innerText(),/8 × 2 ＝ 16点[\s\S]*7 × 0 ＝ 0点[\s\S]*20点/);
 A.match(await p.locator('#nm-support').innerText(),/角だけではつながりません/);
 A.equal(await p.locator('a[href="https://www.mobius-games.co.jp/ProductList/Abacus/NMBR9/NMBR9.html"]').count(),1);
 const art=p.locator('.nm-hero-art'), size=await art.evaluate(async el=>{await el.decode();return [el.naturalWidth,el.naturalHeight,el.complete]});
 A.ok(size[0]>0&&size[1]>0&&size[2],JSON.stringify(size));
 A.equal(await art.getAttribute('width'),'1080');A.equal(await art.getAttribute('height'),'720');
 A.match(new URL(await art.getAttribute('src'),p.url()).pathname,/nmbr9-strata-pavilion[.]svg$/);
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,artNaturalSize:size.slice(0,2),nonInteractive:true,unlistedInCooperative:true,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
