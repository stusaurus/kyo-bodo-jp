/* Real Chromium checks and targeted WebKit checks; never click external Rakuten links. */
const {chromium,webkit}=require('playwright');
const engine=process.env.EXPEDITION_WEBKIT==='1'?'webkit':'chromium';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const http=require('node:http');
const root=path.resolve('site'),base='/kyo-bodo-jp/';
const out=path.resolve('audit-results/mobile-purchase',engine==='webkit'?'webkit':'.');
const port=8789;
fs.mkdirSync(out,{recursive:true});
function server(){
  return new Promise(resolve=>{
    const s=http.createServer((req,res)=>{
      let p;
      try{p=decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname);}
      catch(_){res.writeHead(400).end();return;}
      if(!p.startsWith(base)){res.writeHead(404).end();return;}
      let file=path.resolve(root,p.slice(base.length));
      if(file!==root&&!file.startsWith(root+path.sep)){res.writeHead(403).end();return;}
      if(fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');
      if(!fs.existsSync(file)){res.writeHead(404).end();return;}
      const type={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.json':'application/json','.webp':'image/webp','.svg':'image/svg+xml'};
      res.setHeader('Content-Type',type[path.extname(file)]||'application/octet-stream');
      fs.createReadStream(file).pipe(res);
    });
    s.listen(port,'127.0.0.1',()=>resolve(s));
  });
}
(async()=>{
  const serve=await server();
  const browser=await (engine==='webkit'?webkit:chromium).launch();
  try{
    for(const width of [320,390,1440]){
      const ctx=await browser.newContext({viewport:{width,height:900},isMobile:width<500,hasTouch:width<500,locale:'ja-JP'});
      await ctx.route(/googletagmanager\.com|google-analytics\.com|analytics\.google\.com|stats\.g\.doubleclick\.net/i,r=>r.abort());
      for(const id of (engine==='webkit'?['lost-cities']:['dobble','the-game','splendor-duel','lost-cities'])){
        const page=await ctx.newPage(),errors=[];
        page.on('pageerror',e=>errors.push(e.message));
        const rel=base+'games/'+id+'/';
        const response=await page.goto('http://127.0.0.1:'+port+rel,{waitUntil:'domcontentloaded'});
        assert.equal(response.status(),200);
        const hero=page.locator('.game-hero-purchase');
        const heroLink=hero.locator('a.game-hero-purchase-link');
        const panelLink=page.locator('.product-panel a.btn.rakuten.large');
        assert.equal(await heroLink.count(),1);
        assert.equal(await panelLink.count(),1);
        const info=await page.evaluate(()=>{
          const h=document.querySelector('.game-hero-purchase a');
          const p=document.querySelector('.product-panel a.btn.rakuten.large');
          const hero=document.querySelector('.game-hero-purchase');
          return {heroHref:h.getAttribute('href'),panelHref:p.getAttribute('href'),
            heroRel:h.rel,panelRel:p.rel,heroAffiliate:h.dataset.affiliate||'',
            panelAffiliate:p.dataset.affiliate||'',heroTrack:h.dataset.track||'',
            panelTrack:p.dataset.track||'',heroSource:h.dataset.source,
            heroVisible:getComputedStyle(hero).display!=='none',
            docWidth:document.documentElement.scrollWidth,viewport:innerWidth,
            height:h.getBoundingClientRect().height,
            disclosure:hero.innerText};
        });
        assert.equal(info.heroHref,info.panelHref,'same outbound URL');
        assert.equal(info.heroRel,info.panelRel,'same safety policy');
        assert.equal(info.heroAffiliate,info.panelAffiliate,'affiliate must be consistent');
        assert.equal(info.heroTrack,info.panelTrack,'search event must be consistent');
        assert.equal(info.heroSource,'game_detail_hero');
        assert.equal(info.heroVisible,width<=760,'desktop must hide duplicate CTA');
        assert(info.docWidth<=info.viewport+2,'mobile horizontal overflow');
        if(width<=760)assert(info.height>=44,'touch target too short');
        if(info.heroAffiliate==='rakuten'){
          assert(info.heroRel.includes('sponsored'));
          assert(info.disclosure.includes('PR：'));
          assert(info.heroHref.startsWith('https://hb.afl.rakuten.co.jp/'));
        }else{
          assert.equal(info.heroTrack,'rakuten_search_click');
          assert(!info.heroRel.includes('sponsored'));
          assert(info.disclosure.includes('検索結果には別作品'));
          assert(info.heroHref.startsWith('https://search.rakuten.co.jp/'));
        }
        if(id==='lost-cities'){
          const trial=page.locator('#expedition-trial');
          const scene=trial.locator('.expedition-landscape');
          await scene.evaluate(img=>img.decode());
          assert(await scene.evaluate(img=>img.complete&&img.naturalWidth===600&&img.naturalHeight===240));
          assert((await page.locator('.expedition-hero .game-hero-art').evaluate(el=>getComputedStyle(el).backgroundImage)).includes('expedition-world.svg'));
          assert(await page.locator('.expedition-hero-caption').isVisible());
          await page.locator('.expedition-entry').click();
          await trial.locator('.expedition-controls').waitFor({state:'visible'});
          const seven=trial.locator('[data-expedition-step="7"]'),ten=trial.locator('[data-expedition-step="10"]'),reset=trial.locator('#expedition-reset'),finish=trial.locator('#expedition-finish'),score=trial.locator('#expedition-score');
          assert.equal(await score.innerText(),'−16点');
          const explanation=trial.locator('#expedition-explanation');
          assert(await explanation.isHidden());
          assert.equal(await trial.locator('#expedition-formula').innerText(),'4 − 20');
          assert(await trial.locator('.expedition-disclaimer details summary').isVisible());
          assert.equal(await trial.locator('.expedition-node.is-current').getAttribute('data-expedition-node'),'4');
          await ten.click();
          assert.equal(await score.innerText(),'−6点');
          assert(await explanation.isVisible());
          assert.deepEqual(await trial.locator('.expedition-edge.is-active').evaluateAll(xs=>xs.map(x=>x.dataset.expeditionEdge)),['4-10']);
          assert.equal(await trial.locator('.expedition-node.is-skipped').getAttribute('data-expedition-node'),'7');
          assert(await seven.isDisabled());
          assert(await finish.isDisabled());
          await reset.click();
          await seven.press('Enter');
          assert.equal(await score.innerText(),'−9点');
          assert(await explanation.isHidden());
          assert.equal(await trial.locator('.expedition-node.is-current').getAttribute('data-expedition-node'),'7');
          await ten.click();
          assert.equal(await score.innerText(),'1点');
          assert.equal(await trial.locator('#expedition-formula').innerText(),'4 + 7 + 10 − 20');
          assert.equal(await trial.locator('#expedition-map-label').textContent(),'遠征記録 / 探索終了');
          assert.equal(await trial.evaluate(el=>el.classList.contains('is-profitable')),true);
          assert.equal(await trial.locator('#expedition-route').innerText(),'4 → 7 → 10');
          assert.deepEqual(await trial.locator('.expedition-edge.is-active').evaluateAll(xs=>xs.map(x=>x.dataset.expeditionEdge)),['4-7','7-10']);
          assert.equal(await trial.locator('.expedition-node.is-visited').count(),3);
          assert(await explanation.isVisible());
          await trial.screenshot({path:path.join(out,'expedition-result-'+width+'.png'),animations:'disabled'});
          await reset.click();
          await finish.click();
          assert.equal(await score.innerText(),'−16点');
          await reset.click();
          assert(await seven.isEnabled());
          assert(await explanation.isHidden());
          assert.equal(await trial.locator('.expedition-edge.is-active').count(),0);
          assert.equal(await trial.locator('.expedition-node.is-visited').count(),1);
          assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
          for(const button of await trial.locator('button').all())assert((await button.boundingBox()).height>=44);
          await trial.screenshot({path:path.join(out,'expedition-start-'+width+'.png'),animations:'disabled'});
          await page.screenshot({path:path.join(out,'expedition-page-'+width+'.png'),animations:'disabled',fullPage:true});
          const fallback=await browser.newContext({viewport:{width,height:900},javaScriptEnabled:false});
          try{
            const fp=await fallback.newPage();await fp.goto('http://127.0.0.1:'+port+rel,{waitUntil:'domcontentloaded'});
            assert(await fp.locator('#expedition-explanation').isVisible());
            assert(await fp.locator('.expedition-controls').isHidden());
            assert((await fp.locator('#expedition-explanation').innerText()).includes('21−20＝1点'));
          }finally{await fallback.close();}
          await page.emulateMedia({reducedMotion:'reduce'});
          assert.equal(await trial.locator('.expedition-edge').first().evaluate(el=>getComputedStyle(el).transitionDuration),'0s');
          assert.equal(await trial.locator('.expedition-node circle').first().evaluate(el=>getComputedStyle(el).transitionDuration),'0s');
          await seven.click();
          assert.equal(await score.innerText(),'−9点');
          await reset.click();
          assert.equal(await score.innerText(),'−16点');
          console.log('EXPEDITION_TRIAL '+JSON.stringify({engine,width,paths:3,reset:true,keyboard:true,map:true,spoilerHidden:true,noJS:true,reducedMotion:true}));
        }
        assert.deepEqual(errors,[]);
        if(width<500 && id==='dobble')await page.screenshot({path:path.join(out,'dobble-'+width+'.png'),animations:'disabled'});
        console.log(JSON.stringify({width,id,heroVisible:info.heroVisible,affiliate:!!info.heroAffiliate,
          search:!!info.heroTrack,overflow:false,jsErrors:0}));
        await page.close();
      }
      await ctx.close();
    }
  }finally{await browser.close();await new Promise(resolve=>serve.close(resolve));}
})().catch(e=>{fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));console.error(e);process.exitCode=1;});
