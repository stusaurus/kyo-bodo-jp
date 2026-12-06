/* Chromium QA of a real pre-purchase gift guide, without GA4 test traffic. */
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), http = require('node:http');
const assert = require('node:assert/strict');
const root = path.resolve('site'), base = '/kyo-bodo-jp/', port = 8793;
const out = path.resolve('audit-results/gift-guide');
fs.mkdirSync(out, { recursive: true });
const games = JSON.parse(fs.readFileSync(path.join(root, 'data/games.json'), 'utf8'));
const groups = [
  {age:6,ids:['dobble','nine-tiles','bandido']},
  {age:8,ids:['zombie-kidz','kingdomino','the-game']},
  {age:10,ids:['harmonies','splendor-duel','the-crew-deep-sea']}
];
const allIds = groups.flatMap(g=>g.ids);
function server(){
  return new Promise(resolve=>{
    const httpServer=http.createServer((req,res)=>{
      const url=new URL(req.url,'http://127.0.0.1');
      if(!url.pathname.startsWith(base)){res.writeHead(404).end();return;}
      let rel;try{rel=decodeURIComponent(url.pathname.slice(base.length));}
      catch(_){res.writeHead(400).end();return;}
      let file=path.resolve(root,rel);
      if(file!==root&&!file.startsWith(root+path.sep)){res.writeHead(403).end();return;}
      if(fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');
      if(!fs.existsSync(file)){res.writeHead(404).end();return;}
      const types={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.json':'application/json','.webp':'image/webp'};
      res.setHeader('Content-Type',types[path.extname(file)]||'application/octet-stream');
      fs.createReadStream(file).pipe(res);
    });
    httpServer.listen(port,'127.0.0.1',()=>resolve(httpServer));
  });
}
(async()=>{
  const serve=await server(),browser=await chromium.launch();
  try{
    for(const width of [320,390,1440]){
      const ctx=await browser.newContext({viewport:{width,height:900},isMobile:width<500,hasTouch:width<500,locale:'ja-JP',reducedMotion:'reduce'});
      await ctx.route(/googletagmanager\.com|google-analytics\.com|analytics\.google\.com|stats\.g\.doubleclick\.net/i,r=>r.abort());
      const page=await ctx.newPage(),errors=[];
      page.on('pageerror',e=>errors.push(e.message));
      const guidePath=base+'guides/gift-board-games/';
      const res=await page.goto('http://127.0.0.1:'+port+guidePath,{waitUntil:'domcontentloaded'});
      assert.equal(res.status(),200);
      assert((await page.title()).includes('ボードゲームのプレゼント'));
      assert.equal(await page.locator('link[rel="canonical"]').getAttribute('href'),'https://stusaurus.github.io'+guidePath);
      assert.equal(await page.locator('h1').count(),1);
      assert.equal(await page.locator('.gift-checklist-grid li').count(),3);
      assert.equal(await page.locator('.gift-age').count(),3);
      assert.equal(await page.locator('.gift-age .game-card').count(),9);
      assert.equal(await page.locator('a[data-gift-detail]').count(),9);
      const links=await page.locator('.gift-age .gift-cards a[data-track="game_detail_click"][data-source="gift_guide"]').evaluateAll(xs=>
        xs.map(x=>({id:x.dataset.gameId,href:x.getAttribute('href')})));
      assert.deepEqual(links.map(x=>x.id),allIds);
      const tableLinks=await page.locator('.gift-age .gift-table a[data-gift-detail][data-track="game_detail_click"][data-source="gift_guide"]').evaluateAll(xs=>
        xs.map(x=>({id:x.dataset.gameId,href:x.getAttribute('href')})));
      assert.deepEqual(tableLinks,links,'table links must mirror the nine card links');
      for(const group of groups){
        const section=page.locator('#age-'+group.age);
        const ids=await section.locator('.gift-cards a[data-track="game_detail_click"][data-source="gift_guide"]').evaluateAll(xs=>xs.map(x=>x.dataset.gameId));
        assert.deepEqual(ids,group.ids);
        const text=await section.innerText();
        for(const id of group.ids){
          const game=games.find(g=>g.game_id===id);
          assert(game&&game.age<=group.age,'wrong age for '+id);
          assert(game.players_min<=2 && (game.players_max>=2 || (game.players_open_ended && game.players_source)));
          assert(text.includes(game.title),'missing title '+id);
          assert(text.includes(String(game.age)+'歳〜'),'missing age '+id);
        }
      }
      for(const link of links){
        assert.equal(link.href,base+'games/'+link.id+'/');
        const response=await page.request.get('http://127.0.0.1:'+port+link.href);
        assert.equal(response.status(),200,'missing detail '+link.id);
      }
      const nav=page.locator('.gift-jumps a');
      assert.equal(await nav.count(),4);
      const preschool=page.locator('#gift-preschool');
      const preschoolIds=['houseki-ippai','nanjamonja','animal-upon-animal','rhino-hero'];
      const preschoolLinks=preschool.locator('a[data-source="gift_preschool"]');
      assert.deepEqual(await preschoolLinks.evaluateAll(xs=>xs.map(x=>x.dataset.gameId)),preschoolIds);
      for(const id of preschoolIds){
        const g=games.find(x=>x.game_id===id);
        assert(g && g.age<=5 && g.players_min<=2 && g.players_max>=4 && g.play_time_max<=20);
        const href=await preschool.locator('a[data-game-id="'+id+'"]').getAttribute('href');
        assert.equal(href,base+'games/'+id+'/');
        assert.equal((await page.request.get('http://127.0.0.1:'+port+href)).status(),200);
      }
      // Compare exactly the 13 existing gifts; no filter values sent to analytics.
      const finder=page.locator('#gift-recipient');
      const candidates=[...preschoolIds,...allIds];
      assert.equal(await finder.locator('li[data-gift-match]').count(),13);
      const chosen=async()=>finder.locator('li[data-gift-match]:not([hidden])').evaluateAll(xs=>xs.map(x=>x.dataset.giftMatch));
      assert.deepEqual(await chosen(),candidates);
      for(const [age,size] of [[4,4],[5,2],[7,4],[9,5],[10,2],[12,6]]){
        await finder.locator('#gift-recipient-age').selectOption(String(age));
        await finder.locator('#gift-recipient-players').selectOption(String(size));
        const expected=candidates.filter(id=>{const g=games.find(x=>x.game_id===id);
          return g.age<=age&&g.players_min<=size&&(g.players_max>=size||(g.players_open_ended&&g.players_source))});
        assert.deepEqual(await chosen(),expected);
        assert.equal((await finder.locator('#gift-recipient-count').innerText()).trim(),expected.length+'作品');
        assert.equal(await finder.locator('#gift-recipient-empty').isVisible(),expected.length===0);
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
        if(age===4&&size===4){
          await page.evaluate(async()=>{await document.fonts.ready;document.documentElement.style.scrollBehavior='auto';});
          const tail=finder.locator('p').last();
          assert.equal(await tail.locator('a').count(),2);
          for(const link of await tail.locator('a').all()){
            assert(await link.isVisible());
            const href=await link.getAttribute('href');
            const dest=await page.request.get('http://127.0.0.1:'+port+href.split('#')[0]);
            assert.equal(dest.status(),200);
            assert((await dest.text()).includes('id="'+href.split('#')[1]+'"'));
          }
          await finder.screenshot({path:path.join(out,'gift-recipient-age4-4p-'+width+'.png'),animations:'disabled',style:'html{scroll-behavior:auto!important}.site-header{visibility:hidden!important}'});
          await tail.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
          await page.waitForFunction(()=>{
            const root=document.querySelector('#gift-recipient'),tail=root.querySelector('p:last-of-type');
            const r=tail.getBoundingClientRect(),h=document.querySelector('.site-header').getBoundingClientRect();
            return r.top>=h.bottom&&r.bottom<=innerHeight;
          });
          await page.screenshot({path:path.join(out,'gift-recipient-tail-'+width+'.png'),animations:'disabled'});
        }
      }
      // Time filtering uses the conservative upper endpoint, with exact boundaries.
      const durationCases=[[6,2,10],[6,2,15],[10,5,15],[10,5,20],[8,4,20],[4,4,10],[12,6,30]];
      for(const [age,size,minutes] of durationCases){
        await finder.locator('#gift-recipient-age').selectOption(String(age));
        await finder.locator('#gift-recipient-players').selectOption(String(size));
        await finder.locator('#gift-recipient-minutes').selectOption(String(minutes));
        const expected=candidates.filter(id=>{const g=games.find(x=>x.game_id===id);
          return g.age<=age&&g.players_min<=size&&(g.players_max>=size||(g.players_open_ended&&g.players_source))&&g.play_time_max<=minutes;});
        assert.deepEqual(await chosen(),expected);
        assert.equal((await finder.locator('#gift-recipient-count').innerText()).trim(),expected.length+'作品');
        assert.equal(await finder.locator('#gift-recipient-empty').isVisible(),expected.length===0);
        const ids=await chosen();
        if(age===6&&size===2)assert.equal(ids.includes('nine-tiles'),minutes>=15);
        if(age===10&&size===5)assert.equal(ids.includes('the-crew-deep-sea'),minutes>=20);
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
        if(age===10&&size===5&&minutes===20){
          await page.evaluate(async()=>{await document.fonts.ready;document.documentElement.style.scrollBehavior='auto';});
          await finder.screenshot({path:path.join(out,'gift-recipient-duration20-'+width+'.png'),animations:'disabled',style:'html{scroll-behavior:auto!important}.site-header{visibility:hidden!important}'});
        }
      }
      await finder.locator('#gift-recipient-reset').click();
      assert.deepEqual(await chosen(),candidates);
      assert.equal(await finder.locator('#gift-recipient-age').inputValue(),'any');
      assert.equal(await finder.locator('#gift-recipient-players').inputValue(),'any');
      assert.equal(await finder.locator('#gift-recipient-minutes').inputValue(),'any');
      assert.equal(await finder.locator('#gift-recipient-age').evaluate(el=>el===document.activeElement),true);
      const nojs=await browser.newContext({viewport:{width,height:900},javaScriptEnabled:false});
      const fallback=await nojs.newPage();
      await fallback.goto('http://127.0.0.1:'+port+guidePath,{waitUntil:'domcontentloaded'});
      assert.equal(await fallback.locator('#gift-recipient-form').isVisible(),false);
      assert.equal(await fallback.locator('#gift-recipient-results li:visible').count(),13);
      await nojs.close();
      console.log('GIFT_RECIPIENT '+JSON.stringify({width,scenarios:13,durationCases:7,reset:true,staticFallback:13,overflow:0}));
      await nav.first().click();
      assert.equal(new URL(page.url()).hash,'#gift-preschool');
      await nav.nth(1).click();
      assert.equal(new URL(page.url()).hash,'#age-6');
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+3),false,'overflow '+width);
      assert.deepEqual(errors,[],errors.join('; '));
      await page.locator('.gift-age').first().screenshot({path:path.join(out,'age-six-'+width+'.png'),animations:'disabled'});
      // Actual journey: gift guide -> chosen gift -> return to the comparison.
      await page.locator('.gift-table a[data-gift-detail="dobble"]').first().click();
      assert.equal(new URL(page.url()).pathname,base+'games/dobble/');
      const back=page.locator('.product-panel a[data-source="game_detail_gift"]');
      assert.equal(await back.count(),1,'gift-detail return link missing');
      assert.equal(await back.getAttribute('href'),guidePath);
      assert.equal(await back.getAttribute('data-track'),'guide_entry');
      assert.equal(await back.getAttribute('data-affiliate'),null);
      await back.click();
      assert.equal(new URL(page.url()).pathname,guidePath,'return does not lead to guide');
      assert.equal(await page.locator('.gift-age').count(),3);
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+3),false,'gift return overflow '+width);
      for(const entry of ['', 'scenes/children/', 'scenes/family/']){
        await page.goto('http://127.0.0.1:'+port+base+entry,{waitUntil:'domcontentloaded'});
        assert(await page.locator('a[href="'+guidePath+'"]').count()>0,'no discovery link: '+entry);
      }
      assert.deepEqual(errors,[],errors.join('; '));
      console.log(JSON.stringify({width,guide200:true,groups:3,qualifiedGames:9,preschoolGames:4,detailLinks200:13,discoveredFrom:3,ga4Blocked:true,jsErrors:0,overflow:0}));
      // Editorial discovery: home -> journal -> each article, at all three widths.
      await page.goto('http://127.0.0.1:'+port+base,{waitUntil:'domcontentloaded'});
      await Promise.all([
        page.waitForURL('http://127.0.0.1:'+port+base+'journal/',{waitUntil:'domcontentloaded'}),
        page.locator('#play-journal a[href="'+base+'journal/"]').click()
      ]);
      await page.locator('main h1').waitFor({state:'visible'});
      assert.equal(new URL(page.url()).pathname,base+'journal/');
      assert.equal(await page.locator('.journal-card .journal-art').count(),5);
      await page.screenshot({path:path.join(out,'journal-index-'+width+'.png'),animations:'disabled',fullPage:true});
      for(const slug of ['teach-rules','family-game-night','winter-game-gathering','two-dice-probability','game-mechanisms']){
        await Promise.all([
          page.waitForURL('http://127.0.0.1:'+port+base+'journal/'+slug+'/',{waitUntil:'domcontentloaded'}),
          page.locator('a[href="'+base+'journal/'+slug+'/"]').click()
        ]);
        await page.locator('main h1').waitFor({state:'visible'});
        await page.locator('article .journal-tips .step-card').last().waitFor({state:'visible'});
        assert.equal(new URL(page.url()).pathname,base+'journal/'+slug+'/');
        assert.equal(await page.locator('h1').count(),1);
        assert.equal(await page.locator('article .journal-tips .step-card').count(),4);
        assert.equal(await page.locator('.journal-hero .journal-art').count(),1);
        assert.equal(await page.locator('.journal-related .journal-card-link').count(),4);
        assert(await page.locator('.journal-hero .journal-art').isVisible());
        assert(await page.locator('.journal-body .step-card p').first().evaluate(el=>parseFloat(getComputedStyle(el).fontSize)>=15));
        assert.equal(await page.locator('main [data-affiliate]').count(),0);
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
        if(slug==='game-mechanisms'){
          const atlas=page.locator('#mechanism-atlas');
          assert.equal(await atlas.locator('.mechanism-entry').count(),6);
          assert.equal(await atlas.locator('svg[role="img"]').count(),6);
          for(const card of await atlas.locator('.mechanism-entry').all()){
            assert(await card.evaluate(el=>{const w=el.getBoundingClientRect().width;return [...el.querySelectorAll('h3,p,svg')].every(child=>child.getBoundingClientRect().width>=w*.8);}), 'mechanism content squeezed into narrow column');
          }
          for(const link of await atlas.locator('a').all()){
            const href=new URL(await link.getAttribute('href'),page.url());
            assert.equal(href.origin,new URL(page.url()).origin,'mechanism atlas links must stay in this site');
            const fragment=href.hash.slice(1);
            href.hash='';
            const dest=await page.request.get(href.href);
            assert.equal(dest.status(),200,href.href);
            if(fragment){
              const html=await dest.text();
              assert(html.includes('id="'+fragment+'"')||html.includes("id='"+fragment+"'"),'missing destination anchor: '+fragment);
            }
          }
          await atlas.screenshot({path:path.join(out,'journal-mechanism-atlas-'+width+'.png'),animations:'disabled'});
        }
        if(slug==='two-dice-probability'){
          const lab=page.locator('#dice-lab');
          assert.equal(await lab.locator('tr[data-sum]').count(),11);
          assert.equal(await lab.locator('[data-sum="7"] td').nth(0).textContent(),'6/36');
          // Inject a deterministic independent face sequence: 1,6,1,6...
          await page.evaluate(()=>{window.__originalRandom=Math.random;let i=0;Math.random=()=>i++%2?0.99:0;});
          await lab.locator('[data-roll="1"]').click();
          assert.equal(await lab.locator('[data-sum="7"] [data-observed]').textContent(),'1');
          await lab.locator('[data-roll="100"]').click();
          assert.equal(await lab.locator('[data-sum="7"] [data-observed]').textContent(),'101');
          assert.equal(await lab.locator('[data-sum="7"] [data-share]').textContent(),'100.0%');
          await page.evaluate(()=>{Math.random=window.__originalRandom;delete window.__originalRandom;});
          await lab.locator('[data-reset]').click();
          assert.equal(await lab.locator('[data-sum="7"] [data-observed]').textContent(),'0');
          assert.equal(await lab.locator('[data-sum="7"] [data-share]').textContent(),'—');
          await lab.locator('[data-roll="100"]').click();
          assert.equal(await lab.locator('[data-observed]').evaluateAll(els=>els.reduce((sum,e)=>sum+Number(e.textContent),0)),100);
          assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
          await lab.screenshot({path:path.join(out,'journal-dice-lab-'+width+'.png'),animations:'disabled'});
          await lab.locator('[data-reset]').click();
          const staticContext=await browser.newContext({viewport:{width,height:900},javaScriptEnabled:false});
          try{
            const staticPage=await staticContext.newPage();
            await staticPage.goto('http://127.0.0.1:'+port+base+'journal/two-dice-probability/',{waitUntil:'domcontentloaded'});
            assert.equal(await staticPage.locator('#dice-controls').isVisible(),false);
            assert.equal(await staticPage.locator('#dice-lab tr[data-sum]').count(),11);
            assert.equal(await staticPage.locator('#dice-lab [data-sum="7"] td').nth(0).textContent(),'6/36');
          }finally{await staticContext.close();}
        }
        await page.screenshot({path:path.join(out,'journal-'+slug+'-'+width+'.png'),animations:'disabled',fullPage:true});
        await Promise.all([
          page.waitForURL('http://127.0.0.1:'+port+base+'journal/',{waitUntil:'domcontentloaded'}),
          page.locator('main a[href="'+base+'journal/"]').last().click()
        ]);
        await page.locator('main h1').waitFor({state:'visible'});
        assert.equal(new URL(page.url()).pathname,base+'journal/');
      }
      assert.deepEqual(errors,[]);
      console.log('PLAY_JOURNAL '+JSON.stringify({width,articles:5,overflow:0,errors:0}));
      await ctx.close();
    }
  }finally{await browser.close();await new Promise(resolve=>serve.close(resolve));}
})().catch(e=>{fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack));console.error(e);process.exitCode=1;});
