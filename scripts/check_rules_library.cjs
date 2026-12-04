const pw=require(process.env.PW_WRAPPER||'playwright');
const http=require('node:http'),fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve('site'), prefix='/kyo-bodo-jp/', engine=process.env.ENGINE||'chromium', width=+process.env.ONLY_WIDTH||390;
const out=path.resolve(process.env.SHOT_DIR||'../kyo-rules-library-audit/shots');fs.mkdirSync(out,{recursive:true});
const server=http.createServer((rq,rs)=>{
 const url=new URL(rq.url,'http://127.0.0.1'),p=path.resolve(root,url.pathname.slice(prefix.length));if(!url.pathname.startsWith(prefix)||!(p===root||p.startsWith(root+path.sep)))return rs.writeHead(404).end();
 const f=p+(url.pathname.endsWith('/')?'/index.html':'');if(!fs.existsSync(f))return rs.writeHead(404).end();rs.writeHead(200,{'Content-Type':{'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.webp':'image/webp','.xml':'application/xml'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(rs);
});
(async()=>{await new Promise(r=>server.listen(0,'127.0.0.1',r));const browser=await pw[engine].launch();try{
 const p=await browser.newPage({viewport:{width,height:900},hasTouch:width<500,javaScriptEnabled:!process.env.OFFLINE_READ});const errors=[];
 p.on('pageerror',e=>errors.push(e.message));await p.route(/^https?:\/\/(?!127\.0\.0\.1:)/,r=>r.abort());
 const base='http://127.0.0.1:'+server.address().port+prefix;
 const goto=async(target)=>p.goto(base+target,{waitUntil:'domcontentloaded'});
 await goto('');const journal=p.locator('#play-journal');assert.equal(await journal.locator('.journal-card .journal-art').count(),2);
 await journal.getByRole('link',{name:/読み物一覧/}).click();await p.waitForURL('**/journal/');
 const journalPaths=await p.locator('main .journal-card-link').evaluateAll(nodes=>nodes.map(a=>a.pathname));
 assert.equal(new Set(journalPaths).size,2);
 for(const target of journalPaths){
  await p.locator('main .journal-card-link[href="'+target+'"]').click();await p.waitForURL(u=>u.pathname===target);
  assert.ok(await p.locator('.journal-hero .journal-art').isVisible());
  assert.equal(await p.locator('.journal-body .step-card').count(),4);
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  await p.locator('.journal-hero .breadcrumb a[href="'+prefix+'journal/"]').click();await p.waitForURL('**/journal/');
 }
 await goto(process.env.OFFLINE_READ?'games/':'');await p.locator('.rules-library-entry').click();
 await p.waitForURL('**/guides/rules/');assert.equal(await p.locator('.rules-library h1').textContent(),'遊び方の図解棚');
 const main=p.locator('.rules-library');
 assert.equal(await main.locator('a[data-rules-slug]').count(),11);
 assert.deepEqual(await main.locator('a[data-rules-slug]').evaluateAll(n=>n.map(x=>x.getAttribute('data-rules-slug'))),['coyote','6nimmt','scout','love-letter','lama','lost-cities','patchwork','bandido','the-game','the-mind','ito']);
 assert.equal(await main.locator('a[data-affiliate],canvas,iframe,button').count(),0);
 const cover=p.locator('.lib-feature img');await cover.evaluate(i=>i.decode());const source=await cover.evaluate(i=>i.currentSrc);assert.ok(new URL(source).pathname.endsWith(width<681?'640.webp':'1120.webp'),source);
 for(const item of await main.locator('.lib-nav a, .lib-row').all()){
  assert.ok(await item.isVisible());const box=await item.boundingBox();assert.ok(box.height>=44&&box.width>=44,JSON.stringify({width,box}));
 }
 assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 if(!process.env.OFFLINE_READ){
  await p.screenshot({path:out+'/'+engine+'-'+width+'-hub.png',animations:'disabled',fullPage:true});
  await main.locator('.lib-nav a[href="#lib-make"]').focus();await p.keyboard.press('Enter');assert.equal(new URL(p.url()).hash,'#lib-make');
  await main.locator('a[data-rules-slug="patchwork"]').click();await p.waitForURL('**/rules/patchwork/');await p.locator('nav a[href="#pw-example"]').first().click();
  await p.locator('#pw-example').waitFor({state:'visible'});
  await p.goBack();if(p.url().includes('/rules/patchwork/'))await p.goBack();await p.waitForURL('**/guides/rules/#lib-make');
 }
 await main.locator('a[data-rules-slug="coyote"]').click();await p.waitForURL('**/rules/coyote/');assert.ok(await p.locator('h1').isVisible());
 await p.locator('main a[href="'+prefix+'games/coyote/"]').first().click();await p.waitForURL('**/games/coyote/');
 await p.locator('.game-hero-purchase-link:visible, .product-panel a.btn.rakuten:visible').first().waitFor({state:'visible'});if(!process.env.OFFLINE_READ)assert.deepEqual(errors,[]);
 await p.close();console.log(engine,width,process.env.OFFLINE_READ?'no JavaScript':'UI journey','entry / 11 exact guides / accessible links / Coyote -> product');
}finally{await browser.close();server.close()}})().catch(e=>{console.error(e);process.exit(1)});
