/* Chromium regression for parent purchase decisions: actual age, party size, time. */
const {chromium}=require('playwright');
const fs=require('node:fs');
const path=require('node:path');
const http=require('node:http');
const assert=require('node:assert/strict');

const root=path.resolve('site');
const out=path.resolve('audit-results/children-age-comparison');
fs.mkdirSync(out,{recursive:true});
const base='/kyo-bodo-jp/';
const catalog=JSON.parse(fs.readFileSync(path.join(root,'data/games.json'),'utf8'));
function supports(g,n){
  return g.players_min<=n && (g.players_max===null ?
    g.players_open_ended===true && !!g.players_source : n<=g.players_max);
}
const eligible=catalog.filter(g=>g.age<=12&&[2,3,4,5,6].some(n=>supports(g,n)));
function idsFor(age,players,minutes){
  return eligible.filter(g=>g.age<=age&&supports(g,players)&&
    (minutes==='any'||g.play_time_max<=Number(minutes))).map(g=>g.game_id);
}
function createServer(){
  return new Promise(resolve=>{
    const app=http.createServer((req,res)=>{
      const pathname=new URL(req.url,'http://localhost').pathname;
      if(!pathname.startsWith(base)){res.writeHead(404).end();return}
      let rel;
      try{rel=decodeURIComponent(pathname.slice(base.length))}catch(_){res.writeHead(400).end();return}
      let file=path.resolve(root,rel);
      if(file!==root&&!file.startsWith(root+path.sep)){res.writeHead(403).end();return}
      if(fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');
      if(!fs.existsSync(file)){res.writeHead(404).end();return}
      const types={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.json':'application/json','.webp':'image/webp'};
      res.setHeader('Content-Type',types[path.extname(file)]||'application/octet-stream');
      fs.createReadStream(file).pipe(res);
    });
    app.listen(8794,'127.0.0.1',()=>resolve(app));
  });
}
async function visibleIds(page){
  return page.locator('#children-choice-results li:not([hidden])')
    .evaluateAll(rows=>rows.map(x=>x.dataset.childGame));
}
(async()=>{
  const app=await createServer();
  const browser=await chromium.launch();
  try{
    for(const width of [320,390,1440]){
      const ctx=await browser.newContext({viewport:{width,height:850},isMobile:width<500,hasTouch:width<500});
      await ctx.route(/google-analytics\.com|googletagmanager\.com|analytics\.google\.com/,r=>r.abort());
      const page=await ctx.newPage();
      const errors=[];
      page.on('pageerror',e=>errors.push(e.message));
      const resp=await page.goto('http://127.0.0.1:8794'+base+'scenes/children/?test=1',{waitUntil:'domcontentloaded'});
      assert.equal(resp.status(),200);
      const filter=page.locator('#children-choice-form');
      await filter.waitFor({state:'visible'});
      assert.equal(await page.locator('#children-choice-results li').count(),eligible.length);
      assert((await page.locator('h1').innerText()).includes('小学生と遊ぶ'));
      assert((await page.title()).includes('6〜12歳・人数・時間で比較'));
      assert.deepEqual(await page.locator('#children-age option').evaluateAll(nodes=>nodes.map(n=>n.value)),
        ['6','7','8','9','10','11','12']);
      const exampleRows=page.locator('[aria-labelledby="children-answer-title"] li[data-example-age]');
      assert.equal(await exampleRows.count(),7);
      const seen=new Set();
      for(let age=6;age<=12;age++){
        const row=exampleRows.filter({has:page.locator('strong',{hasText:age+'歳・大人を含む3人・30分以内'})});
        assert.equal(await row.count(),1);
        const candidates=idsFor(age,3,'30');
        assert((await row.innerText()).includes(candidates.length+'本'));
        if(candidates.length){
          const link=row.locator('a[data-game-id]');
          const gid=await link.getAttribute('data-game-id');
          assert(candidates.includes(gid));
          assert.equal((await page.request.get('http://127.0.0.1:8794'+await link.getAttribute('href'))).status(),200);
          if(age===9)assert.equal(catalog.find(g=>g.game_id===gid).age,9);
          seen.add(gid);
        }
      }
      assert(seen.size>=5);
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
      console.log('CHILDREN_EXAMPLES_BROWSER '+JSON.stringify({width,ages:7,distinct:seen.size}));
      for(let age=6;age<=12;age++){
        const button=page.locator('button[data-child-example-age="'+age+'"]');
        const expected=idsFor(age,3,'30');
        if(!expected.length)continue;
        await page.locator('#children-experience').selectOption('beginner');
        await button.click();
        assert.equal(await page.locator('#children-age').inputValue(),String(age));
        assert.equal(await page.locator('#children-players').inputValue(),'3');
        assert.equal(await page.locator('#children-time').inputValue(),'30');
        assert.equal(await page.locator('#children-experience').inputValue(),'any');
        assert.deepEqual(await visibleIds(page),expected);
        assert.equal((await page.locator('#children-choice-count').innerText()).trim(),expected.length+'本');
        assert.equal(await page.locator('#children-age').evaluate(el=>el===document.activeElement),true);
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
      }
      await page.locator('#children-choice-reset').click();
      console.log('CHILDREN_AGE_SHORTCUT_BROWSER '+JSON.stringify({width,ages:7}));
      const sets=[
        {age:6,players:2,time:'20',label:'default'},
        {age:8,players:4,time:'20',label:'age8-4p-short'},
        {age:9,players:4,time:'20',label:'age9-4p-short'},
        {age:9,players:2,time:'20',label:'age9-2p-short'},
        {age:10,players:5,time:'30',label:'age10-5p-30'},
        {age:12,players:6,time:'any',label:'age12-6p-any'}
      ];
      for(const [i,config] of sets.entries()){
        if(i){
          await page.locator('#children-age').selectOption(String(config.age));
          await page.locator('#children-players').selectOption(String(config.players));
          await page.locator('#children-time').selectOption(config.time);
        }
        const ids=await visibleIds(page);
        const expected=idsFor(config.age,config.players,config.time);
        assert.deepEqual(ids,expected,config.label+' wrong candidates at '+width);
        if(config.label==='age9-4p-short'){
          assert(ids.includes('scout')&&ids.includes('insider-game')&&ids.includes('eggsposed'), '9y 4p should contain all three age-nine games');
          assert.deepEqual(ids.filter(id=>!idsFor(8,4,'20').includes(id)),['scout','insider-game','eggsposed'],'9y must add exactly the three source-catalog age-nine games');
        }
        if(config.label==='age10-5p-30'){
          assert(ids.includes('love-letter')&&ids.includes('scout'),'corrected five-player titles must be available');
          for(const [gid,age,minutes,official] of [
            ['love-letter',10,5,'https://arclightgames.jp/product/246loveletter/'],
            ['scout',9,20,'https://oinkgames.com/ja/games/analog/scout/']
          ]){
            const row=page.locator('li[data-child-game="'+gid+'"]');
            assert(await row.isVisible());
            assert.equal(await row.getAttribute('data-child-age'),String(age));
            assert.equal(await row.getAttribute('data-child-minutes'),String(minutes));
            assert.equal(await row.getAttribute('data-child-players'),'2 3 4 5');
            const detail=await ctx.newPage();
            try{
              const response=await detail.goto('http://127.0.0.1:8794'+await row.locator('a').getAttribute('href'),{waitUntil:'domcontentloaded'});
              assert.equal(response.status(),200);
              assert.equal(await detail.locator('a[href="'+official+'"]').count(),1);
              const hero=detail.locator('.game-hero-purchase-link'),panel=detail.locator('.product-panel a.btn.rakuten.large');
              assert.equal(await hero.getAttribute('href'),await panel.getAttribute('href'));
              assert.equal(await hero.getAttribute('rel'),await panel.getAttribute('rel'));
              if(gid==='love-letter')assert((await detail.locator('body').innerText()).includes('アークライト 第2版'));
              assert(await detail.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
              await detail.screenshot({path:path.join(out,gid+'-detail-'+width+'.png'),animations:'disabled',fullPage:true});
            }finally{await detail.close();}
          }
          await page.locator('li[data-child-game="love-letter"]').screenshot({path:path.join(out,'love-letter-5p-'+width+'.png'),animations:'disabled',style:'.site-header{visibility:hidden!important}'});
          console.log('VERIFIED_SPEC_BROWSER '+JSON.stringify({width,players:5,age:10,loveLetterMinutes:5,scoutMinutes:20,officialLinks:true,purchaseParity:true}));
        }
        if(config.label==='age12-6p-any')assert(!ids.includes('love-letter')&&!ids.includes('scout'),'neither title supports six players');
        if(config.label==='age9-2p-short'){
          assert(ids.includes('scout')&&!ids.includes('insider-game')&&!ids.includes('eggsposed'), '9y 2p excludes games requiring at least three players');
        }
        assert.equal((await page.locator('#children-choice-count').innerText()).trim(),expected.length+'本');
        assert.equal(await page.locator('#children-choice-empty').isVisible(),expected.length===0);
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3),
          config.label+' horizontal overflow '+width);
        assert.equal(errors.length,0,errors.join('\n'));
        const labels=await page.locator('#children-choice-results li:not([hidden]) a').allTextContents();
        assert(labels.every(x=>x.includes('対象')&&x.includes('すること：')),'missing comparison metadata');
        if(i===0||config.label==='age9-4p-short'||config.label==='age12-6p-any'){
          await page.screenshot({path:path.join(out,config.label+'-'+width+'.png'),
                                 fullPage:true,animations:'disabled'});
        }
        console.log(JSON.stringify({width,scenario:config.label,matched:ids.length,errors:0,overflow:0}));
      }
      for(const age of [7,8,9]){
        await page.locator('#children-age').selectOption(String(age));
        await page.locator('#children-players').selectOption('4');
        await page.locator('#children-time').selectOption('30');
        await page.locator('#children-style').selectOption('cooperative');
        const base=idsFor(age,4,'30');
        const cooperative=eligible.filter(g=>base.includes(g.game_id)&&g.cooperative).map(g=>g.game_id);
        assert(cooperative.length>0&&cooperative.length<base.length);
        assert.deepEqual(await visibleIds(page),cooperative);
        assert.equal((await page.locator('#children-choice-count').innerText()).trim(),cooperative.length+'本');
        await page.locator('#children-experience').selectOption('beginner');
        assert.deepEqual(await visibleIds(page),eligible.filter(g=>cooperative.includes(g.game_id)&&g.difficulty<=2&&g.beginner>=4).map(g=>g.game_id));
        await page.locator('#children-experience').selectOption('any');
        await page.locator('#children-style').selectOption('any');
        assert.deepEqual(await visibleIds(page),base);
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
        console.log('CHILDREN_COOPERATIVE_BROWSER '+JSON.stringify({width,age,total:base.length,cooperative:cooperative.length}));
      }
      await page.locator('#children-style').selectOption('cooperative');
      await page.locator('button[data-child-example-age="8"]').click();
      assert.equal(await page.locator('#children-style').inputValue(),'any');
      await page.locator('#children-style').selectOption('cooperative');
      await page.locator('#children-nine-quick').click();
      assert.equal(await page.locator('#children-style').inputValue(),'any');
      await page.locator('#children-style').selectOption('cooperative');
      await page.locator('#children-choice-reset').click();
      assert.equal(await page.locator('#children-style').inputValue(),'any');
      await page.locator('#children-age').selectOption('9');
      await page.locator('#children-players').selectOption('2');
      await page.locator('#children-time').selectOption('20');
      await page.locator('#children-experience').selectOption('beginner');
      const baseIds=idsFor(9,2,'20');
      const beginnerIds=eligible.filter(g=>baseIds.includes(g.game_id)&&g.difficulty<=2&&g.beginner>=4).map(g=>g.game_id);
      assert(beginnerIds.length>0&&beginnerIds.length<baseIds.length);
      assert.deepEqual(await visibleIds(page),beginnerIds);
      assert.equal((await page.locator('#children-choice-count').innerText()).trim(),beginnerIds.length+'本');
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
      await page.locator('#children-experience').selectOption('any');
      assert.deepEqual(await visibleIds(page),baseIds);
      await page.locator('#children-experience').selectOption('beginner');
      await page.locator('#children-nine-quick').click();
      assert.equal(await page.locator('#children-experience').inputValue(),'any');
      assert.deepEqual(await visibleIds(page),idsFor(9,2,'30'));
      await page.locator('#children-experience').selectOption('beginner');
      await page.locator('#children-choice-reset').click();
      assert.equal(await page.locator('#children-experience').inputValue(),'any');
      const hero=page.locator('.scene-page-hero a[href="#children-age-compare"]');
      assert((await hero.innerText()).includes('掲載'+eligible.length+'作品'));
      await hero.click();
      assert.equal(new URL(page.url()).hash,'#children-age-compare');
      console.log('CHILDREN_BEGINNER_BROWSER '+JSON.stringify({width,count:beginnerIds.length}));
      assert.deepEqual(await visibleIds(page),idsFor(6,2,'20'),'reset must restore default');
      assert.equal(await page.locator('#children-age').inputValue(),'6');
      const source=page.locator('#children-choice-results li:not([hidden]) a').first();
      assert.equal(await source.getAttribute('data-source'),'children_age_filter');
      const href=await source.getAttribute('href');
      assert(href.startsWith(base+'games/'),'link must target existing game details');
      const detail=await page.request.get('http://127.0.0.1:8794'+href);
      assert.equal(detail.status(),200);
      const analytics=await page.evaluate(()=>window.dataLayer.map(x=>Array.from(x))
        .filter(x=>x[0]==='event'&&x[1]==='children_filter_change'));
      assert(analytics.length>=1,'filter change needs aggregate interaction event');
      assert(analytics.every(x=>x[2].operator_test==='1'),'operator traffic must remain test traffic');
      assert(analytics.every(x=>x[2].child_age===undefined &&
                               x[2].age===undefined),'do not transmit child ages');
      const family=await page.goto('http://127.0.0.1:8794'+base+'scenes/family/?test=1',{waitUntil:'domcontentloaded'});
      assert.equal(family.status(),200);
      await page.locator('#family-age-form').waitFor({state:'visible'});
      const familyRoot=page.locator('#family-four-player');
      const familyEligible=catalog.filter(g=>g.age<=12&&supports(g,4)&&g.play_time_max<=30);
      const familyIds=async()=>familyRoot.locator('li[data-family-game]:not([hidden])').evaluateAll(rows=>rows.map(x=>x.dataset.familyGame).sort());
      assert.deepEqual(await familyIds(),familyEligible.map(g=>g.game_id).sort());
      for(let age=4;age<=12;age++){
        await page.locator('#family-age-select').selectOption(String(age));
        const expected=familyEligible.filter(g=>g.age<=age).map(g=>g.game_id).sort();
        assert.deepEqual(await familyIds(),expected);
        assert.equal(await familyRoot.locator('li[data-family-game]:visible').count(),expected.length);
        assert((await page.locator('#family-age-count').innerText()).includes(expected.length+'本'));
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3));
      }
      await page.locator('#family-age-select').selectOption('all');
      assert.deepEqual(await familyIds(),familyEligible.map(g=>g.game_id).sort());
      assert.equal(errors.length,0,errors.join('\n'));
      console.log('FAMILY_EXACT_AGE_BROWSER '+JSON.stringify({width,ages:9,total:familyEligible.length}));
      await ctx.close();

      const noJs=await browser.newContext({viewport:{width,height:850},javaScriptEnabled:false});
      const staticPage=await noJs.newPage();
      await staticPage.goto('http://127.0.0.1:8794'+base+'scenes/children/',{waitUntil:'domcontentloaded'});
      assert.equal(await staticPage.locator('#children-choice-form').isVisible(),false);
      assert.equal(await staticPage.locator('button[data-child-example-age]:visible').count(),0);
      assert.deepEqual(await visibleIds(staticPage),idsFor(6,2,'20'));
      assert((await staticPage.locator('noscript').textContent()).includes('全作品から探す'));
      await staticPage.goto('http://127.0.0.1:8794'+base+'scenes/family/',{waitUntil:'domcontentloaded'});
      assert.equal(await staticPage.locator('#family-age-form').isVisible(),false);
      assert.equal(await staticPage.locator('#family-four-player li[data-family-game]').count(),catalog.filter(g=>g.age<=12&&supports(g,4)&&g.play_time_max<=30).length);
      await noJs.close();
    }
  }finally{
    await browser.close();
    await new Promise(resolve=>app.close(resolve));
  }
})().catch(err=>{fs.writeFileSync(path.join(out,'failure.txt'),String(err.stack));console.error(err);process.exitCode=1});
