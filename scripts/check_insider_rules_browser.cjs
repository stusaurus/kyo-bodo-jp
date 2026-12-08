const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require('playwright');
const prefix='/kyo-bodo-jp/',slug='insider-game',product='games/insider-game/',guide='guides/rules/insider-game/',entry=['journal/game-mechanisms/','scenes/first-meeting/','scenes/short/','scenes/friends/'];
async function serve(dir){const root=resolve(dir),t={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'};const server=createServer((req,res)=>{try{let p=resolve(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname.replace(/^\/kyo-bodo-jp\//,'').replace(/^\//,'')));if(!p.startsWith(root+'/')&&p!==root)return res.writeHead(400).end();if(fs.statSync(p).isDirectory())p=join(p,'index.html');const data=fs.readFileSync(p);res.writeHead(200,{'Content-Type':t[extname(p)]||'application/octet-stream'}).end(data);}catch{res.writeHead(404).end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return {server,url:'http://127.0.0.1:'+server.address().port+prefix};}
const outbound=p=>p.locator('[data-game-id="insider-game"][data-track^="rakuten"]').evaluateAll(rows=>rows.map(x=>[x.getAttribute('href'),x.dataset.track,x.dataset.source,x.target,x.rel]));
const hasRoom=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('[data-game-id="insider-game"][data-track^="rakuten"]').evaluateAll(xs=>xs.map(el=>[el.getAttribute('href'),el.dataset.track,el.dataset.source,el.target,el.rel]));
(async()=>{
 fs.mkdirSync('proof',{recursive:true});
 const before=await serve(process.argv[2]||'../baseline/site'),after=await serve(process.argv[3]||'site'),outs=[];
 try{for(const engine of ['chromium','webkit']){
 const b=await pw[engine].launch(engine==='chromium'?{executablePath:process.env.CHROMIUM_BINARY,args:['--no-sandbox']}:{});
 try{for(const width of [320,390,1440]){
 const mobile=width<500,pc=await b.newContext({viewport:{width,height:870},hasTouch:mobile});
 try{
 const p=await pc.newPage(),errors=[];p.setDefaultTimeout(9000);
 p.on('pageerror',x=>errors.push(x.message));await p.route(/^https?:\/\//,r=>r.request().url().startsWith(before.url)||r.request().url().startsWith(after.url)?r.continue():r.abort());
 await p.goto(before.url+product);const old=await buy(p);A.equal(old.length,2);
 await p.goto(after.url+product);A.deepEqual(await buy(p),old);
 A.match(await p.locator('main').innerText(),/4〜8人[\s\S]*15分/);
 A.ok(await p.evaluate(()=>[...document.scripts].some(t=>t.textContent.includes('game_detail_view')&&t.textContent.includes('insider-game'))));
 await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
 A.equal(new URL(p.url()).pathname,prefix+guide);
 A.equal(await p.locator('main h1').textContent(),'インサイダー・ゲームの遊び方');A.ok(await p.locator('.in-game-name').evaluate(n=>{const box=n.getBoundingClientRect(),head=n.closest('h1').getBoundingClientRect();return box.width<=head.width+1&&box.height<=parseFloat(getComputedStyle(n).lineHeight)*1.1;}));await p.locator('.in-roundtable').evaluate(x=>x.decode());A.ok(await hasRoom(p));
 A.equal(await p.locator('.in-dossier button,.in-dossier input,.in-dossier canvas,.in-dossier iframe').count(),0);
 A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
 A.ok(await p.locator('.in-route a').evaluateAll(a=>a.every(e=>e.getBoundingClientRect().height>=44)));
 if(mobile)await p.locator('.in-roundtable').scrollIntoViewIfNeeded();
 await p.screenshot({path:'proof/'+engine+'-'+width+'-guide.jpg',type:'jpeg',quality:86});
 for(let i=0;i<entry.length;i++){
  await p.goto(after.url+entry[i]);const x=p.locator('a[href="'+prefix+guide+'#in-replay"]');
  A.equal(await x.count(),1);
  if(!i){await x.focus();await x.press('Enter');}else if(mobile)await x.tap();else await x.click();
  await p.waitForURL('**/'+guide+'#in-replay');
  A.deepEqual(await p.locator('.in-transcript strong').allTextContents(),['いいえ','はい','はい','正解']);
  A.match(await p.locator('.in-lens').innerText(),/二つの読み方[\s\S]*正体は決まりません/);A.ok(await hasRoom(p));
 }
 await p.locator('.in-answer').screenshot({path:'proof/'+engine+'-'+width+'-transcript.jpg',type:'jpeg',quality:88});
 await p.getByRole('link',{name:'作品情報に戻る'}).click();await p.waitForURL('**/'+product);A.deepEqual(await buy(p),old);
 await p.goto(after.url+'scenes/short/');const f=p.locator('[data-short-game=insider-game]');A.equal(await p.locator('[data-short-game]').count(),40);
 const controls=[p.locator('#short-time-minutes'),p.locator('#short-time-players'),p.locator('#short-time-age')];
 for(const [minutes,players,age,want] of [['15','4','10',true],['15','8','12',true],['15','3','10',false],['15','1','10',false],['15','4','8',false],['10','4','12',false]]){
   await controls[0].selectOption(minutes);await controls[1].selectOption(players);await controls[2].selectOption(age);A.equal(await f.isVisible(),want,[minutes,players,age]);
 }
 await p.goto(after.url+'scenes/large-group/');A.equal(await p.locator('a[href="'+prefix+guide+'#in-replay"]').count(),0);
 A.deepEqual(errors,[]);A.ok(await hasRoom(p));
 const row={engine,width,entries:entry.length,originalArtDecoded:true,nonInteractive:true,filters:6,affiliateExact:old.length,overflow:false,errors};
 outs.push(row);console.log(JSON.stringify(row));
 }finally{await pc.close();}
 }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(outs,null,2));
 }finally{before.server.close();after.server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
