const pw=require(process.env.PLAYWRIGHT_PACKAGE),{createServer}=require('node:http'),fs=require('node:fs'),path=require('node:path'),A=require('node:assert/strict');
const eng=process.env.ENGINE,width=Number(process.env.ONLY_WIDTH),root=path.resolve('site'),out=path.resolve('shots');
fs.mkdirSync(out,{recursive:true});
const prefix='/kyo-bodo-jp/',server=createServer((req,res)=>{
 const u=new URL(req.url,'http://localhost').pathname;if(!u.startsWith(prefix)){res.writeHead(404).end();return;}
 let f=path.join(root,u.slice(prefix.length));if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');
 if(!fs.existsSync(f)){res.writeHead(404).end();return;}
 const types={html:'text/html; charset=utf-8',css:'text/css',js:'application/javascript',webp:'image/webp',svg:'image/svg+xml'};
 res.writeHead(200,{'Content-Type':types[f.split('.').at(-1)]||'application/octet-stream'});fs.createReadStream(f).pipe(res);
});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const browser=await pw[eng].launch();try{
  const p=await browser.newPage({viewport:{width,height:900},hasTouch:width<500});
  const base='http://127.0.0.1:'+server.address().port+prefix, errors=[],missing=[],external=[];
  p.on('pageerror',e=>errors.push(e.message));p.on('response',r=>{if(r.status()>=400&&!r.url().endsWith('/favicon.ico'))missing.push(r.url());});
  await p.route('**/*',x=>{const u=x.request().url();if(!u.startsWith(base)){external.push(u);return x.abort();}return x.continue()});
  const game='games/quarto/';
  await p.goto(base+game,{waitUntil:'domcontentloaded'});
  const buy=p.locator('a[data-game-id="quarto"][data-track="rakuten_search_click"]');const links=await buy.evaluateAll(els=>els.map(e=>e.getAttribute('href')));A.ok(links.length);
  const entry=p.getByRole('link',{name:'遊び方を詳しく見る'});A.equal(await entry.getAttribute('rel'),'nofollow');await entry.click();
  await p.waitForURL('**/guides/rules/quarto/');
  A.equal(await p.locator('h1').innerText(),'クアルトの遊び方');
  A.equal(await p.locator('meta[name=robots]').getAttribute('content'),'noindex, nofollow');
  A.match(await p.locator('link[rel=canonical]').getAttribute('href'),/guides\/rules\/quarto\/$/);
  A.equal(await p.locator('article canvas,article iframe,article button').count(),0);
  A.equal(await p.locator('article a[data-game-id="quarto"][data-track="rakuten_search_click"]').count(),0);
  A.equal(await p.locator('.qt-index a:visible').count(),3);
  await p.locator('.qt-museum').screenshot({path:out+'/'+eng+'-'+width+'-hero.png'});
  for(const key of ['first','see','call']){
   const item=p.locator('.qt-index a[href="#qt-'+key+'"]'),box=await item.boundingBox();
   A.ok(box&&box.height>=44&&box.width>=44,[key,box]);await item.click();await p.waitForURL('**/#qt-'+key);
   const f=p.locator('#qt-'+key);A.ok(await f.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
   if(key==='see'){
    A.deepEqual(await f.locator('[data-qt-choice]').evaluateAll(a=>a.map(e=>e.dataset.qtChoice)),['shared','broken']);
    A.match(await f.locator('[data-qt-choice=shared]').getByRole('img').getAttribute('aria-labelledby'),/shared/);
    A.match(await f.locator('[data-qt-choice=broken]').innerText(),/4個並ぶだけでは勝てない/);
    A.equal(await f.locator('.qt-compare').evaluate(e=>getComputedStyle(e).gridTemplateColumns.split(' ').length),width<681?1:2);
   }
   if(key==='call'){
    A.match(await f.innerText(),/受け取った相手がその場で宣言/);
    await f.locator('summary').click();A.equal(await f.locator('details').getAttribute('open'),'');
    A.match(await f.innerText(),/2×2の正方形.*上級/);
   }
   await f.screenshot({path:out+'/'+eng+'-'+width+'-'+key+'.png'});
  }
  A.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  A.deepEqual(errors,[]);A.deepEqual(missing,[]);
  await p.getByRole('link',{name:'作品情報に戻る'}).click();await p.waitForURL(base+game);
  A.deepEqual(await buy.evaluateAll(els=>els.map(e=>e.getAttribute('href'))),links);
  console.log(JSON.stringify({engine:eng,width,proof:'product → guide → 3 anchors incl declaration → product; no overflow/console/errors; exact purchase links intact',externalBlocked:external.length}));
 }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;server.close()});
