/* Actual before/after preview evidence for the individually illustrated details. */
const {chromium,webkit}=require('playwright');
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),assert=require('node:assert/strict');
const out=path.resolve('audit-results/game-worlds');
fs.mkdirSync(out,{recursive:true});
const fixtureDir=process.env.GAME_WORLD_QA_FIXTURES;
const base='/kyo-bodo-jp/', ids=['lost-cities','patchwork','bandido'];
function serve(root,port){
  root=path.resolve(root);
  return new Promise(resolve=>{
    const s=http.createServer((req,res)=>{
      let p;try{p=decodeURIComponent(new URL(req.url,'http://localhost').pathname)}catch(_){res.writeHead(400).end();return}
      if(!p.startsWith(base)){res.writeHead(404).end();return}
      let file=path.resolve(root,p.slice(base.length));
      if(file!==root&&!file.startsWith(root+path.sep)){res.writeHead(403).end();return}
      if(fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');
      if(!fs.existsSync(file)){res.writeHead(404).end();return}
      res.setHeader('Content-Type',({'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.webp':'image/webp','.json':'application/json'})[path.extname(file)]||'application/octet-stream');
      fs.createReadStream(file).pipe(res);
    });
    s.listen(port,'127.0.0.1',()=>resolve(s));
  });
}
(async()=>{
  const now=await serve('site',8795),prior=await serve('audit-results/baseline/site',8796);
  try{
    for(const [engine,launcher] of [['chromium',chromium],['webkit',webkit]]){
      const browser=await launcher.launch();
      try{
        for(const width of [320,390,1440]){
          const ctx=await browser.newContext({viewport:{width,height:900},isMobile:width<500,hasTouch:width<500,locale:'ja-JP',reducedMotion:'reduce'});
          await ctx.route(/googletagmanager\.com|google-analytics\.com|analytics\.google\.com/i,r=>r.abort());
          for(const id of ids){
            const page=await ctx.newPage(),before=await ctx.newPage(),errors=[];
            const loadedArt=[];let confirmedArtBytes;
            page.on('response',r=>{if(r.url().match(/river-(editorial|mobile)\.webp/))loadedArt.push(r.status());});
            const qaOffer=require(path.resolve('site/data/rakuten.json'))[id];
            if(fixtureDir&&qaOffer?.image_url){
              const url=new URL(qaOffer.image_url); url.searchParams.set('_ex','320x320');
              const image=fs.readFileSync(path.join(fixtureDir,id+'.jpg'));
              for(const target of [page,before])await target.route(url.href,r=>r.fulfill({status:200,body:image,contentType:'image/jpeg'}));
            }
            page.on('pageerror',e=>errors.push(e.message));
            try{
              const rel=base+'games/'+id+'/';
              assert.equal((await page.goto('http://127.0.0.1:8795'+rel,{waitUntil:'domcontentloaded'})).status(),200);
              assert.equal((await before.goto('http://127.0.0.1:8796'+rel,{waitUntil:'domcontentloaded'})).status(),200);
              const hero=page.locator('.game-detail-hero'),rules=page.locator('.world-howto');
              if(fixtureDir&&qaOffer?.image_url)await page.waitForFunction(()=>document.querySelector('.world-product img')?.naturalWidth>0,null,{polling:50,timeout:6000});
              if(id==='lost-cities'){
                const plate=hero.locator('.lc-atlas-plate'),box=await plate.boundingBox();
                assert(box&&box.height>=150,'the expedition illustration needs a visible plot');
                const uri=await plate.locator('picture img').evaluate(n=>n.currentSrc);
                assert(uri.includes(width<500?'river-mobile.webp':'river-editorial.webp'));
                const art=await page.request.get(new URL(uri,page.url()).href);
                assert.equal(art.status(),200);confirmedArtBytes=(await art.body()).length;
                assert.equal(await page.locator('.lc-score-path strong').innerText(),'= −2点');
              }
              assert.equal(await hero.locator(id==='lost-cities'?'.world-artwork picture img':'.world-artwork svg').count(),1);
              assert.equal(await rules.locator('li').count(),3);
              assert.equal(await hero.locator('.world-product').count(),1);
              const copy=await rules.locator('.world-step-copy p').allTextContents();
              assert.deepEqual(copy,await before.locator('.howto li').allTextContents());
              for(const sel of ['.game-hero-purchase-link','.product-panel a.btn.rakuten.large']){
                for(const attr of ['href','rel','data-affiliate','data-track','data-source'])assert.equal(await page.locator(sel).getAttribute(attr),await before.locator(sel).getAttribute(attr),id+' '+attr);
              }
              assert.equal(await page.locator('link[rel="canonical"]').getAttribute('href'),await before.locator('link[rel="canonical"]').getAttribute('href'));
              assert.equal(await page.title(),await before.title());
              for(const selector of ['meta[name="description"]','meta[property="og:image"]','script[defer][src*="analytics.js"]']){
                const attr=selector.startsWith('script')?'src':'content';
                assert.equal(await page.locator(selector).getAttribute(attr),await before.locator(selector).getAttribute(attr));
              }
              assert.equal(await page.locator('script[type="application/ld+json"]').first().textContent(),await before.locator('script[type="application/ld+json"]').first().textContent());
              assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
              const artwork=await hero.locator('.game-hero-art').boundingBox();
              const label=await hero.locator('.world-art-label').boundingBox();
              const product=await hero.locator('.world-product').boundingBox();
              assert(artwork&&label&&product,'hero compositions must render');
              const overlap=(a,b)=>Math.max(0,Math.min(a.x+a.width,b.x+b.width)-Math.max(a.x,b.x))*Math.max(0,Math.min(a.y+a.height,b.y+b.height)-Math.max(a.y,b.y));
              assert(overlap(label,product)<2,'editorial label overlaps product '+id+' '+width);
              if(width<500){
                const cta=await page.locator('.game-hero-purchase-link').boundingBox();
                const facts=await hero.locator('.game-fast-facts').boundingBox();
                assert(cta.height>=44);
                assert(artwork.y+artwork.height<=facts.y+2,'mobile art should precede facts');
                assert(facts.y+facts.height<=cta.y+2,'facts should precede purchase');
                assert(product.width>=artwork.width*.5,'product image too small');
              }
              assert.deepEqual(errors,[]);
              const opts={animations:'disabled',style:'.site-header{visibility:hidden!important}'};
              await hero.screenshot({...opts,path:path.join(out,engine+'-'+id+'-after-hero-'+width+'.png')});
              await before.locator('.game-detail-hero').screenshot({...opts,path:path.join(out,engine+'-'+id+'-before-hero-'+width+'.png')});
              await rules.screenshot({...opts,path:path.join(out,engine+'-'+id+'-after-rules-'+width+'.png')});
              await before.locator('.howto').screenshot({...opts,path:path.join(out,engine+'-'+id+'-before-rules-'+width+'.png')});
              const supplemental=page.locator('.lc-score-note,.pw-sampler,.bandido-rule-source').first();
              if(await supplemental.count())await supplemental.screenshot({...opts,path:path.join(out,engine+'-'+id+'-after-example-'+width+'.png')});
              const perf=await page.evaluate(()=>({
                html:performance.getEntriesByType('navigation')[0]?.encodedBodySize,
                artwork:performance.getEntriesByType('resource').filter(r=>r.name.match(/river-(editorial|mobile)\.webp/)).map(r=>({bytes:r.encodedBodySize,durationMs:Math.round(r.duration)})),
                scripts:[...document.querySelectorAll('script[src]')].map(n=>new URL(n.src).pathname)
              }));
              const priorScripts=await before.evaluate(()=>[...document.querySelectorAll('script[src]')].map(n=>new URL(n.src).pathname));
              assert.deepEqual(perf.scripts,priorScripts,'No new JS for artwork');
              if(id==='lost-cities')assert(loadedArt.length===1&&loadedArt[0]===200&&confirmedArtBytes>1000&&confirmedArtBytes<=(width<500?70000:170000),'local editorial art must arrive in one request within budget');
              perf.confirmedArtBytes=confirmedArtBytes;
              console.log('GAME_WORLD '+JSON.stringify({engine,width,id,ruleText:true,purchaseParity:true,seoParity:true,noOverflow:true,perf}));
            }finally{await page.close();await before.close();}
          }
          await ctx.close();
        }
      }finally{await browser.close()}
    }
  }finally{await Promise.all([now,prior].map(s=>new Promise(resolve=>s.close(resolve))))}
})().catch(e=>{fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));console.error(e);process.exitCode=1});
