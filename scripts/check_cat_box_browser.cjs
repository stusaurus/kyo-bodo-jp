const A=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{resolve,join,extname}=require('node:path');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright'),prefix='/kyo-bodo-jp/',guide='guides/rules/cat-in-the-box/',product='games/cat-in-the-box/';
const scenes=['journal/game-mechanisms/','scenes/two-player/','scenes/friends/','scenes/think/'];
async function serve(path){const base=resolve(path),mime={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.svg':'image/svg+xml','.json':'application/json','.webp':'image/webp'};
 const s=createServer((req,res)=>{try{let f=resolve(base,decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname).replace(/^\/kyo-bodo-jp\//,''));if(f!==base&&!f.startsWith(base+'/'))throw Error();if(fs.statSync(f).isDirectory())f=join(f,'index.html');
 res.writeHead(200,{'Content-Type':mime[extname(f)]||'application/octet-stream'}).end(fs.readFileSync(f));}catch{res.writeHead(404).end();}});
 await new Promise(r=>s.listen(0,'127.0.0.1',r));return {s,url:'http://127.0.0.1:'+s.address().port+prefix};}
const size=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1);
const buy=p=>p.locator('a[data-game-id="cat-in-the-box"][data-track^="rakuten"],a[data-game-id="cat-in-the-box"][data-track^="yahoo"]').evaluateAll(a=>a.map(e=>[e.getAttribute('href'),e.dataset.track,e.dataset.source,e.target,e.rel]));
(async()=>{
 const before=await serve('baseline'),after=await serve('repo/site'),rows=[];
 try{for(const engine of ['chromium','webkit']){
  const b=await pw[engine].launch(engine==='chromium'?{executablePath:process.env.CHROMIUM_BINARY,args:['--no-sandbox']}:{});
  try{for(const width of [320,390,1440]){
   const mobile=width<500,c=await b.newContext({viewport:{width,height:865},hasTouch:mobile,reducedMotion:'reduce'});
   try{
    const p=await c.newPage(),errors=[];p.setDefaultTimeout(20000);p.on('pageerror',e=>errors.push(e.message));
    await p.route(/^https?:\/\//,r=>r.request().url().startsWith(before.url)||r.request().url().startsWith(after.url)?r.continue():r.abort());
    await p.goto(before.url+product,{waitUntil:'domcontentloaded'});const purchase=await buy(p);
    await p.goto(after.url+product,{waitUntil:'domcontentloaded'});A.deepEqual(await buy(p),purchase);
    A.ok(await p.evaluate(()=>[...document.scripts].some(s=>s.textContent.includes('game_detail_view')&&s.textContent.includes('cat-in-the-box'))));
    await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();
    A.equal(new URL(p.url()).pathname,prefix+guide);
    A.match(await p.locator('main h1').textContent(),/キャット・イン・ザ・ボックス/);
    const art=p.locator('.cbx-art');const decoded=await art.evaluate(async t=>{await t.decode();return [t.naturalWidth,t.naturalHeight,t.complete]});A.ok(decoded[0]&&decoded[1]&&decoded[2]);
    A.equal(await art.getAttribute('width'),'1080');A.equal(await art.getAttribute('height'),'500');
    A.equal(await p.locator('.cbx-guide button,.cbx-guide input,.cbx-guide canvas,.cbx-guide iframe').count(),0);
    A.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/'+guide);
    A.match(await p.locator('.cbx-meta').innerText(),/2〜5人[\s\S]*30分[\s\S]*13歳以上/);
    const hits=await p.locator('.cbx-route a,.cbx-source a').evaluateAll(a=>a.map(x=>[x.textContent,x.getBoundingClientRect().height]));A.ok(hits.every(x=>x[1]>=44),JSON.stringify(hits));
    A.ok(await size(p));
    await p.screenshot({path:'proof/'+engine+'-'+width+'-cover.jpg',type:'jpeg',quality:86});
    for(let i=0;i<scenes.length;i++){
     const s=await p.goto(after.url+scenes[i],{waitUntil:'domcontentloaded'});A.equal(s.status(),200);
     const l=p.locator('a[href="'+prefix+guide+'#cbx-trick"]');await l.waitFor();A.equal(await l.count(),1);
     if(!i){await l.focus();await l.press('Enter');}else if(mobile)await l.tap();else await l.click();
     await p.waitForURL('**/'+guide+'#cbx-trick',{waitUntil:'domcontentloaded'});
     const body=p.locator('#cbx-trick');await body.waitFor().catch(async err=>{
      throw Error(JSON.stringify({engine,width,entry:scenes[i],url:p.url(),title:await p.title(),snippet:(await p.content()).slice(0,220)}),{cause:err});
     });
     A.deepEqual(await body.locator('tbody th').allTextContents(),['A','B','C']);
     A.deepEqual(await body.locator('tbody td').allTextContents(),['青 3','黄 5','青 4']);
     A.match(await body.innerText(),/この回を取るのはC/);
     A.match(await body.innerText(),/自分のボードの青の目印を外します/);
     A.ok(await size(p));
    }
    const atlas=p.locator('a[href="'+prefix+'journal/game-mechanisms/#experience-cat-in-the-box"]');A.equal(await atlas.count(),1);await atlas.press('Enter');await p.waitForURL('**/journal/game-mechanisms/#experience-cat-in-the-box');
    await p.locator('a[href="'+prefix+guide+'#cbx-trick"]').press('Enter');await p.waitForURL('**/'+guide+'#cbx-trick');
    await p.locator('.cbx-ledger').screenshot({path:'proof/'+engine+'-'+width+'-cases.jpg',type:'jpeg',quality:87});
    await p.getByRole('link',{name:'作品情報を見る',exact:true}).press('Enter');await p.waitForURL('**/'+product);A.deepEqual(await buy(p),purchase);
    await p.goto(after.url+'scenes/solo/',{waitUntil:'domcontentloaded'});
    A.equal(await p.locator('a[href="'+prefix+guide+'#cbx-trick"]').count(),0);
    await p.goto(after.url+guide,{waitUntil:'domcontentloaded'});
    A.match(await p.locator('#cbx-setup').innerText(),/2人用に勝つ回数の予想はありません/);
    A.match(await p.locator('#cbx-paradox').innerText(),/黄の2・黄の5・緑の2・緑の5/);
    A.match(await p.locator('#cbx-score').innerText(),/4回以下/);
    A.match(await p.locator('#cbx-score').innerText(),/4色の欄にも目印を戻します/);
    A.deepEqual(errors,[]);A.ok(await size(p));
    const row={engine,width,entries:scenes.length,keyboardAndTouch:true,nonInteractive:true,decodedArt:decoded.slice(0,2),affiliateExact:purchase.length,overflow:false};rows.push(row);console.log(JSON.stringify(row));
   }finally{await c.close();}
  }}finally{await b.close();}
 }
 fs.writeFileSync('browser-proof.json',JSON.stringify(rows,null,2)+'\n');
 }finally{before.s.close();after.s.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
