/* Verify only local rendering; no clicks to merchant, analytics or other external sites. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright');
const root=path.resolve(__dirname,'..','site'),base='/kyo-bodo-jp/';
const wanted='https://item.rakuten.co.jp/amiami/toy-021416-s006/';
const engine=process.env.ENGINE||'chromium',width=Number(process.env.ONLY_WIDTH||390);
const mime={html:'text/html; charset=utf-8',js:'text/javascript; charset=utf-8',css:'text/css; charset=utf-8',json:'application/json',webp:'image/webp',svg:'image/svg+xml'};
const server=http.createServer((req,res)=>{
 const u=new URL(req.url,'http://localhost');if(!u.pathname.startsWith(base))return res.writeHead(404).end();
 const n=u.pathname.slice(base.length)+(u.pathname.endsWith('/')?'index.html':'');
 const f=path.resolve(root,n);
 if(!f.startsWith(root+path.sep)||!fs.existsSync(f)||!fs.statSync(f).isFile())return res.writeHead(404).end();
 res.writeHead(200,{'Content-Type':mime[f.split('.').at(-1)]||'application/octet-stream'});fs.createReadStream(f).pipe(res);
});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await pw[engine].launch(),home='http://127.0.0.1:'+server.address().port+base;
 try{
  const p=await b.newPage({viewport:{width,height:920},hasTouch:width<700}),errors=[];
  p.on('pageerror',e=>errors.push(String(e)));
  await p.route('**/*',r=>r.request().url().startsWith(home)?r.continue():r.abort());
  await p.goto(home+'games/');
  const card=p.locator('a.catalog-card[data-game-id="skull"]');assert.equal(await card.count(),1);
  assert.equal(await card.locator('.catalog-meta dd').allTextContents().then(x=>x.join('|')),'3〜6人|15〜45分|10歳〜');
  assert.equal(await card.locator('.catalog-media img').count(),0);
  await card.click();await p.waitForURL(home+'games/skull/');
  const hero=p.locator('.game-hero-card');
  assert.match(await hero.textContent(),/2023年新版 日本語版/);
  assert.match(await hero.textContent(),/3〜6人.*15〜45分.*10歳〜/s);
  await hero.getByRole('link',{name:'取扱元の商品情報'}).waitFor();
  assert.equal(await hero.getByRole('link',{name:'取扱元の商品情報'}).getAttribute('href'),'https://hobbyjapan.games/skull/');
  const search=p.locator('a[data-game-id="skull"][data-track="rakuten_search_click"]');
  assert.equal(await search.count(),2);
  for(const href of await search.evaluateAll(x=>x.map(n=>n.href))){
    assert.ok(decodeURIComponent(href).includes('スカル 2023年新版 日本語版 ホビージャパン'));
  }
  assert.equal(await p.locator('a[data-game-id="skull"][data-affiliate]').count(),0);
  const correction=p.getByRole('link',{name:/通常リンク/});
  assert.equal(await correction.count(),2);
  assert.deepEqual(await correction.evaluateAll(xs=>xs.map(e=>[e.href,e.rel,!!e.dataset.affiliate])),[[wanted,'noopener noreferrer',false],[wanted,'noopener noreferrer',false]]);
  assert.match(await hero.textContent(),/商品ページを見る（通常リンク）/);
  assert.equal(await hero.locator('.game-hero-art img').count(),0);
  assert.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://stusaurus.github.io/kyo-bodo-jp/games/skull/');
  assert.match(await p.locator('.howto').textContent(),/2勝/);
  assert.equal(await p.evaluate(()=>window.KYO_BODO_CONFIG.gaMeasurementId),'G-QATEST123');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  const touch=await p.locator('.game-hero-purchase-link').boundingBox();
  if(width<=760)assert.ok(touch.height>=44);
  const state=await p.evaluate(async()=>({
    games:await fetch('../..'+ '/data/games.json').then(r=>r.json()),
    offers:await fetch('../..'+ '/data/rakuten.json').then(r=>r.json())
  }));
  assert.equal(state.offers.skull,undefined);
  assert.ok(state.games.find(g=>g.game_id==='skull').rakuten_query.includes('2023年新版'));
  assert.deepEqual(errors,[]);
  if(process.env.PROOF_DIR)await p.screenshot({path:path.join(process.env.PROOF_DIR,engine+'-'+width+'-skull.png'),fullPage:true,animations:'disabled'});
  console.log(engine,width,'catalog entry, official edition, precise direct retailer, safe untracked search, no wrong thumbnail/affiliate, canonical and GA config');
 }finally{await b.close();await new Promise(r=>server.close(r));}
})().catch(e=>{console.error(e);process.exitCode=1});
