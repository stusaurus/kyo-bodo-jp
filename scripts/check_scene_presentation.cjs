const {chromium}=require('playwright');
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const assert=require('node:assert/strict');
const out=path.resolve('audit-results/scene-presentation');fs.mkdirSync(out,{recursive:true});
function serve(root,port){return new Promise(resolve=>{
 const server=http.createServer((req,res)=>{
  const rel=decodeURIComponent(new URL(req.url,'http://localhost').pathname).replace(/^\/kyo-bodo-jp\//,'');
  let file=path.resolve(root,rel);if(!file.startsWith(path.resolve(root)+path.sep)&&file!==path.resolve(root)){res.writeHead(403).end();return;}
  if(fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');
  if(!fs.existsSync(file)){res.writeHead(404).end();return;}
  const types={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.json':'application/json','.webp':'image/webp'};
  res.setHeader('Content-Type',types[path.extname(file)]||'application/octet-stream');fs.createReadStream(file).pipe(res);
 });server.listen(port,'127.0.0.1',()=>resolve(server));
});}
(async()=>{
 const servers=[await serve('audit-results/baseline/site',8765),await serve('site',8766)];
 const browser=await chromium.launch();const records=[];
 try{
  for(const width of [320,390,1440]){
   const context=await browser.newContext({viewport:{width,height:900},isMobile:width<500,hasTouch:width<500});
   await context.route(/google-analytics\.com|googletagmanager\.com|analytics\.google\.com/,r=>r.abort());
   const snapshots=[];
   for(const [index,label] of ['before','after'].entries()){
    const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
    const response=await page.goto(`http://127.0.0.1:${8765+index}/kyo-bodo-jp/scenes/two-player/?test=1`,{waitUntil:'networkidle'});
    assert.equal(response.status(),200);
    const images=page.locator('.game-card img');const imageCount=await images.count();
    // Preserve original sources from published HTML, independent of volatile
    // third-party image availability and the intentional accessible fallback.
    const sourceImages=await page.evaluate(markup=>{
      const source=new DOMParser().parseFromString(markup,'text/html');
      return [...source.querySelectorAll('.game-card')].map(card=>
        card.querySelector('img')?.getAttribute('src')||null);
    },await response.text());
    const media=page.locator('.game-card .game-media');
    for(let i=0;i<await media.count();i++){
      const img=media.nth(i).locator('img');
      if(await img.count()){
        await img.scrollIntoViewIfNeeded();
        // A Rakuten thumbnail may fail; the site's own accessible fallback
        // must render rather than treating an unrenderable image as success.
        await img.evaluate(el=>el.decode()).catch(()=>{});
      }
      await page.waitForFunction(idx=>{
        const cell=document.querySelectorAll('.game-card .game-media')[idx];
        if(!cell)return false;
        const picture=cell.querySelector('img');
        if(picture?.complete && picture.naturalWidth>0)return true;
        const replacement=cell.querySelector('.game-placeholder');
        return !!(replacement && replacement.getAttribute('aria-label'));
      },i,{timeout:10000});
    }
    await page.evaluate(()=>scrollTo(0,0));
    const snapshot=await page.evaluate(originalImages=>({
     title:document.title,description:document.querySelector('meta[name="description"]').content,
     canonical:document.querySelector('link[rel="canonical"]').href,h1:document.querySelector('h1').textContent,
     schema:JSON.parse(document.querySelector('script[type="application/ld+json"]').textContent),
     cards:[...document.querySelectorAll('.game-card')].map((el,i)=>{
      const outgoing=el.querySelector('[data-affiliate="rakuten"], [data-track="rakuten_search_click"]');
      if(!outgoing)throw new Error('Missing classified Rakuten outbound');
      return {title:el.querySelector('h3').textContent,
       game:outgoing.dataset.gameId,href:outgoing.href,
       affiliate:outgoing.dataset.affiliate||'',search:outgoing.dataset.track||'',
       rel:outgoing.rel,image:originalImages[i]};
     }),
     width:innerWidth,documentWidth:document.documentElement.scrollWidth,
     note:document.querySelector('.scene-result-head span').textContent,
     table:document.querySelector('.scene-table-scroll').scrollWidth>document.querySelector('.scene-table-scroll').clientWidth,
     body:document.body.textContent
    }),sourceImages);
    assert(snapshot.documentWidth<=width+2,'document overflow');assert.equal(errors.length,0,errors.join(','));
    await page.screenshot({path:path.join(out,`${label}-${width}.png`),fullPage:true,animations:'disabled'});
    if(index){assert(snapshot.note.includes('カタログ掲載順'));assert(!snapshot.body.includes('None人'));assert(snapshot.body.includes('2人以上'));}
    if(index){
     const guide=page.locator('[data-two-player-format]');
     assert.equal(await guide.count(),1);
     assert((await guide.innerText()).includes('掲載人数が2人だけ'));
     assert((await guide.innerText()).includes('2人を含む複数人数に対応'));
     const formatGroups=guide.locator('[data-format-group]');
     assert.equal(await formatGroups.count(),2);
     for(const group of ['two-only','multi']){
      const panel=guide.locator('[data-format-group="'+group+'"]');
      const count=Number((await panel.locator('h3').innerText()).match(/(\d+)本/)[1]);
      assert(count>0);
      const links=panel.locator('a[data-two-player-sample]');
      assert.equal(await links.count(),Math.min(3,count));
      for(const href of await links.evaluateAll(els=>els.map(el=>el.getAttribute('href')))){
       assert(href.startsWith('/kyo-bodo-jp/games/'));
       assert.equal((await page.request.get('http://127.0.0.1:8766'+href)).status(),200);
      }
     }
     assert((await guide.locator('a[href="#two-player-comparison"]').count())===1);
     await guide.locator('a[href="#two-player-comparison"]').click();
     assert.equal(await page.evaluate(()=>location.hash),'#two-player-comparison');
     assert(await page.locator('#two-player-comparison').isVisible());
     assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
     await guide.screenshot({path:path.join(out,'player-format-'+width+'.png'),animations:'disabled'});
     const table=page.locator('#two-player-comparison .scene-data-table');
     assert.equal(await table.locator('thead th').count(),7,'Factual play-step column missing');
     assert.equal(await table.locator('tbody tr').count(),12);
     const quick=page.locator('[data-two-player-quick-filter]');
     const heroQuick=page.locator('.scene-hero-copy a[href="#two-player-quick-filter"]');
     assert.equal(await heroQuick.count(),1);
     const quickCount=await quick.locator('[data-two-game]').count();
     assert((await heroQuick.innerText()).includes(String(quickCount)+'作品'));
     await heroQuick.click();
     assert.equal(await page.evaluate(()=>location.hash),'#two-player-quick-filter');
     await page.waitForFunction(()=>{
       const title=document.querySelector('#two-player-quick-title');
       const header=document.querySelector('.site-header');
       if(!title||!header)return false;
       const box=title.getBoundingClientRect();
       return box.top>=header.getBoundingClientRect().bottom-2 && box.bottom<=innerHeight;
     });
     assert(await quick.isVisible());
     assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
     console.log('TWO_PLAYER_HERO_QUICK '+JSON.stringify({width,count:quickCount}));
     await quick.locator('input[name="style"][value="versus"]').check();
     assert.equal(await quick.locator('[data-two-game]:visible').count(),3);
     assert((await quick.locator('[data-two-game]:visible').evaluateAll(els=>els.map(x=>x.dataset.cooperative))).every(x=>x==='0'));
     await quick.locator('input[name="style"][value="cooperative"]').check();
     assert((await quick.locator('[data-two-game]:visible').evaluateAll(els=>els.map(x=>x.dataset.cooperative))).every(x=>x==='1'));
     await quick.locator('input[name="age"][value="4"]').check();
     assert.equal(await quick.locator('[data-two-game]:visible').count(),0);
     assert.equal(await quick.locator('[data-two-quick-count]').innerText(),'この条件に合う掲載候補はありません。');
     assert(await quick.locator('[data-two-quick-empty]').isVisible());
     await quick.locator('input[name="style"][value="any"]').check();
     await quick.locator('input[name="age"][value="0"]').check();
     // Real browser: all eligible results, exact filters, collapse/reset and empty state.
     const more=quick.locator('[data-two-quick-more]');
     const visibleIds=()=>quick.locator('[data-two-game]:visible a').evaluateAll(els=>els.map(x=>x.dataset.gameId));
     const expectedIds=(minutes,age,style)=>quick.locator('[data-two-game]').evaluateAll((els,criteria)=>els.filter(x=>
       (!criteria.minutes||Number(x.dataset.timeMax)<=criteria.minutes)&&
       (!criteria.age||Number(x.dataset.minAge)<=criteria.age)&&
       (criteria.style==='any'||x.dataset.cooperative===(criteria.style==='cooperative'?'1':'0'))
     ).map(x=>x.querySelector('a').dataset.gameId),{minutes,age,style});
     const all=await expectedIds(0,0,'any');
     assert(all.length>3);
     assert.deepEqual(await visibleIds(),all.slice(0,3));
     assert(await more.isVisible());
     await more.click();
     assert.deepEqual(await visibleIds(),all);
     assert.equal(await more.getAttribute('aria-expanded'),'true');
     assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'expanded result page overflow');
     await more.click();
     assert.deepEqual(await visibleIds(),all.slice(0,3));
     assert.equal(await more.getAttribute('aria-expanded'),'false');
     await quick.locator('input[name="minutes"][value="20"]').check();
     await quick.locator('input[name="age"][value="7"]').check();
     const filtered=await expectedIds(20,7,'any');
     assert(filtered.length>3,'fixture needs more than three age-7 short games');
     assert.deepEqual(await visibleIds(),filtered.slice(0,3));
     await more.click();
     assert.deepEqual(await visibleIds(),filtered);
     assert.equal(await more.getAttribute('aria-expanded'),'true');
     assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'filtered result page overflow');
     await quick.locator('input[name="age"][value="9"]').check();
     const nine=await expectedIds(20,9,'any');
     await quick.locator('input[name="experience"][value="beginner"]').check();
     const beginnerIds=await quick.locator('[data-two-game]').evaluateAll(els=>els.filter(x=>x.dataset.beginner==='1'&&Number(x.dataset.timeMax)<=20&&Number(x.dataset.minAge)<=9).map(x=>x.querySelector('a').dataset.gameId));
     assert(beginnerIds.length>0 && beginnerIds.length<nine.length,'beginner criteria must narrow actual catalog');
     assert.deepEqual(await visibleIds(),beginnerIds.slice(0,3));
     if(beginnerIds.length>3){await more.click();assert.deepEqual(await visibleIds(),beginnerIds);}
     assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
     await quick.locator('input[name="experience"][value="any"]').check();
     console.log('TWO_PLAYER_BEGINNER_BROWSER '+JSON.stringify({width,count:beginnerIds.length}));
     assert.deepEqual(await visibleIds(),nine.slice(0,3));
     assert.equal(await more.getAttribute('aria-expanded'),'false');
     await quick.locator('input[name="style"][value="cooperative"]').check();
     await quick.locator('input[name="age"][value="4"]').check();
     assert.equal((await visibleIds()).length,0);
     assert(!(await more.isVisible()));
     assert(await quick.locator('[data-two-quick-empty]').isVisible());
     await quick.locator('input[name="minutes"][value="60"]').check();
     await quick.locator('input[name="style"][value="any"]').check();
     await quick.locator('input[name="age"][value="13"]').check();
     assert.deepEqual(await visibleIds(),(await expectedIds(60,13,'any')).slice(0,3));
     await quick.locator('input[name="minutes"][value="0"]').check();
     await quick.locator('input[name="age"][value="0"]').check();
     await quick.screenshot({path:path.join(out,'two-player-expanded-controls-'+width+'.png'),animations:'disabled'});
     console.log('TWO_PLAYER_EXPAND_BROWSER '+JSON.stringify({width,all:all.length,age7_20min:filtered.length,age9_20min:nine.length,overflow:0}));
    }
    if(index){
     const shortcut=page.locator('.scene-hero-copy a[href="#two-player-choices"]');
     assert.equal(await shortcut.count(),1); await shortcut.click();
     assert.equal(await page.evaluate(()=>location.hash),"#two-player-choices");
     assert(await page.locator("#two-player-choices").isVisible());
     const groups=page.locator('details.two-player-choices');assert.equal(await groups.count(),3);
     for(let group=0;group<3;group++){
      const details=groups.nth(group);await details.locator(':scope > summary').click();
      const count=Number((await details.locator(':scope > summary').textContent()).match(/（(\d+)本）/)[1]);
      assert.equal(await details.locator(':scope > ul > li').count(),count);assert(count>0);
      const rules=details.locator('details.choice-rules').first();
      await rules.locator('summary').click();
      assert(await rules.locator('ol').isVisible());
      assert((await rules.locator('ol > li').count())>0);
      if(group===1){
       assert.match(await details.locator(':scope > summary').innerText(),/15分以内/);
       assert(await details.locator('[data-choice-game="gobblet-gobblers"]').isVisible());
       assert.equal(await details.locator('[data-choice-game="sky-team"]').count(),0);
       const times=await details.locator(':scope > ul > li').evaluateAll(els=>els.map(el=>{
        // Point estimates ("15分") and ranges ("10〜15分") both use the same catalog max.
        const match=(el.textContent||'').match(/／(\d+)(?:〜(\d+))?分／対象/);
        return match?Number(match[2]??match[1]):null;
       }));
       assert(times.length>0&&times.every(t=>Number.isInteger(t)&&t>0&&t<=15),'15-minute section must contain only actual 15-minute games');
      }else{
       assert(await details.locator('[data-choice-game="sky-team"]').isVisible());
      }
      const links=await details.locator('a').evaluateAll(els=>els.map(a=>a.getAttribute('href')));
      for(const href of links){const response=await page.request.get(`http://127.0.0.1:8766${href}`);assert.equal(response.status(),200);}
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'expanded choices overflow');
     }
     await page.screenshot({path:path.join(out,`choices-${width}.png`),fullPage:true,animations:'disabled'});
     await page.locator('#two-player-choices a[data-game-id="sky-team"]').first().click();
     assert((await page.locator('h1').textContent()).includes('スカイチーム'));
     const purchase=page.locator('.product-panel a.btn.rakuten.large');
     const affiliate=await purchase.getAttribute('data-affiliate');
     const tracking=await purchase.getAttribute('data-track');
     const rel=await purchase.getAttribute('rel');
     const href=await purchase.getAttribute('href');
     if(affiliate==='rakuten'){
      assert.equal(rel,'sponsored noopener');
      assert(href.startsWith('https://hb.afl.rakuten.co.jp/'));
     }else{
      assert.equal(tracking,'rakuten_search_click');
      assert.equal(rel,'noopener');
      assert(href.startsWith('https://search.rakuten.co.jp/'));
     }
     assert.equal(errors.length,0,errors.join(','));
    }
    if(index){
     for(const preset of ['two-short','two-coop','unknown']){
      await page.goto('http://127.0.0.1:8766/kyo-bodo-jp/diagnosis/?test=1&preset='+preset,{waitUntil:'networkidle'});
      const count=preset==='unknown'?6:4;
      assert((await page.locator('.step-counter').textContent()).includes('/ 0'+count));
      if(count===4){assert(await page.locator('.preset-context').isVisible());}
      const choices=preset==='two-short'?['couple','think','1','half']:preset==='two-coop'?['couple','30','1','half']:['couple','2','coop','30','1','half'];
      for(const value of choices)await page.locator('.answer[data-v="'+value+'"]').click();
      const event=await page.evaluate(()=>window.dataLayer.map(x=>Array.from(x)).find(x=>x[0]==='event'&&x[1]==='diagnosis_complete'));
      assert(event);assert.equal(event[2].players,'2');assert.equal(event[2].operator_test,'1');
      if(preset==='two-short')assert.equal(event[2].desired_time,'15');
      if(preset==='two-coop')assert.equal(event[2].mood,'coop');
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
      assert.deepEqual(errors,[]);
      await page.screenshot({path:path.join(out,`preset-${preset}-${width}.png`),fullPage:true});
     }
    }
    // An intentional, bounded 12-item sample correction is permitted here.
    // Every retained offer and every newly surfaced offer is checked against
    // the *same* public, original-sale snapshot; no affiliate links, images,
    // or edition details can change silently with the presentation sample.
    if(index){
      assert(snapshot.title.includes('2人用ボードゲームおすすめ比較'),'SEO title not search aligned');
      assert(snapshot.description.includes('2人専用と複数人数対応'),'SEO description not specific');
      assert(snapshot.h1.includes('2人用・2人でも遊べる'),'SEO H1 not specific');
      assert(snapshot.description.includes('人気順位ではありません'),'no popularity overclaim allowed');
    }
    snapshots.push(snapshot);
    records.push({label,width,documentWidth:snapshot.documentWidth,images:imageCount,errors,tableScroll:snapshot.table,note:snapshot.note,title:snapshot.title,h1:snapshot.h1});
    // Baseline detail pages are the existing source of truth for newly
    // featured items. Validate them *before* closing the browser page.
    if(index){
      const previouslyShown=new Set(snapshots[0].cards.map(c=>c.game));
      for(const card of snapshot.cards.filter(c=>!previouslyShown.has(c.game))){
        const response=await page.request.get(`http://127.0.0.1:8765/kyo-bodo-jp/games/${card.game}/`);
        assert.equal(response.status(),200,'New sample must have an existing baseline game page');
        const detail=await page.evaluate(source=>{
          const doc=new DOMParser().parseFromString(source,'text/html');
          return {title:doc.querySelector('.game-hero-copy h1')?.textContent,
                  href:doc.querySelector('.product-panel a[data-affiliate="rakuten"], .product-panel a[data-track="rakuten_search_click"]')?.getAttribute('href'),
                  image:doc.querySelector('.game-hero-art img')?.getAttribute('src')||null};
        },await response.text());
        assert.deepEqual({title:card.title,href:card.href,image:card.image},detail,
          'Newly featured offer/image/title differs from existing baseline game detail');
      }
    }
    await page.close();
   }
   const [before,after]=snapshots;
   assert.equal(before.canonical,after.canonical,'Canonical changed');
   assert.equal(before.title,after.title,'No SEO title rewrite requested');
   assert.equal(before.description,after.description,'No meta description rewrite requested');
   assert.equal(before.h1,after.h1,'No H1 rewrite requested');
   assert.equal(before.width,after.width,'Browser viewport changed');
   assert.equal(before.documentWidth,after.documentWidth,'Unexpected horizontal page width change');
   assert.deepEqual(after.cards.map(c=>c.game),before.cards.map(c=>c.game),
     'This text/selector-only change must preserve the current published 12 cards');
   const baselineByGame=new Map(before.cards.map(c=>[c.game,c]));
   for(const card of after.cards){
     if(baselineByGame.has(card.game)){
       const original=baselineByGame.get(card.game);
       // Allow exactly these observed incompatible variants to disappear from
       // the affiliate stream; a normal Rakuten search must replace them.
       const rejectedVariants=new Set(['dobble','codenames','blokus','qwirkle','haa-game']);
       if(rejectedVariants.has(card.game) && original.affiliate==='rakuten' &&
          card.search==='rakuten_search_click'){
         assert.equal(card.game,original.game);
         assert.equal(card.title,original.title);
         assert.equal(card.affiliate,'');
         assert.equal(card.rel,'noopener');
         assert(card.href.startsWith('https://search.rakuten.co.jp/search/mall/'));
         assert.equal(card.image,null,'Wrong-edition product image must not remain');
       }else{
         assert.deepEqual(card,original,
           'Unexpected offer/title/image/attribution change outside explicit safety fix');
       }
     }
   }
   assert.equal(after.schema['@context'],before.schema['@context']);
   assert.equal(after.schema['@type'],'ItemList');
   assert.equal(after.schema.name,before.schema.name);
   assert.deepEqual(after.schema.itemListElement.map(x=>({url:x.url,name:x.name,position:x.position})),
     after.cards.map((c,i)=>({url:'https://stusaurus.github.io/kyo-bodo-jp/games/'+c.game+'/',
       name:c.title,position:i+1})),
     'Structured-data ItemList must exactly match approved page cards, not an invented ranking');
   const family=await context.newPage();const familyErrors=[];
   family.on('pageerror',error=>familyErrors.push(error.message));
   const familyResponse=await family.goto('http://127.0.0.1:8766/kyo-bodo-jp/scenes/family/?test=1',{waitUntil:'domcontentloaded'});
   assert.equal(familyResponse.status(),200);
   await family.locator('.scene-hero-copy a[href="#family-four-player"]').click();
   assert.equal(await family.evaluate(()=>location.hash),'#family-four-player');
   const familySection=family.locator('#family-four-player');
   const familyGroups=familySection.locator('details');
   assert((await familyGroups.count())>0);
   const familyIds=new Set();
   for(let i=0;i<await familyGroups.count();i++){
     const group=familyGroups.nth(i);
     if(!await group.evaluate(el=>el.open))await group.locator('summary').click();
     const rows=group.locator('[data-family-game]');
     const count=Number((await group.locator('summary').innerText()).match(/（(\d+)本）/)[1]);
     assert.equal(await rows.count(),count);
     for(const row of await rows.evaluateAll(els=>els.map(el=>({id:el.dataset.familyGame,href:el.querySelector('a').getAttribute('href')})))){
       assert(!familyIds.has(row.id));familyIds.add(row.id);
       assert.equal(row.href,'/kyo-bodo-jp/games/'+row.id+'/');
       assert.equal((await family.request.get('http://127.0.0.1:8766'+row.href)).status(),200);
     }
     assert.equal(await group.locator('[data-family-game]:visible').count(),count);
     assert(await family.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'family comparison overflow');
   }
   assert(!familyIds.has('gobblet-gobblers'));
   await familySection.screenshot({path:path.join(out,'family-four-player-'+width+'.png'),animations:'disabled'});
   const firstFamilyLink=familySection.locator('a[data-game-id]').first();
   const firstFamilyHref=await firstFamilyLink.getAttribute('href');
   await firstFamilyLink.click();
   assert.equal(await family.evaluate(()=>location.pathname),firstFamilyHref);
   assert.equal(familyErrors.length,0,familyErrors.join(','));
   records.push({label:'family-four-player',width,gameCount:familyIds.size,errors:familyErrors});
   await family.close();
   const groupPage=await context.newPage();const groupErrors=[];
   groupPage.on('pageerror',error=>groupErrors.push(error.message));
   assert.equal((await groupPage.goto('http://127.0.0.1:8766/kyo-bodo-jp/scenes/large-group/?test=1',{waitUntil:'domcontentloaded'})).status(),200);
   await groupPage.locator('.scene-hero-copy a[href="#group-size-comparison"]').click();
   assert.equal(await groupPage.evaluate(()=>location.hash),'#group-size-comparison');
   const groupSection=groupPage.locator('#group-size-comparison');
   assert.equal(await groupSection.locator('details').count(),5);
   const checkedLinks=new Set();
   for(const n of [4,5,6,7,8]){
     const panel=groupSection.locator('details[data-group-size="'+n+'"]');
     await panel.locator('summary').click();
     const rows=panel.locator('[data-group-game]:visible');
     const count=Number((await panel.locator('summary').innerText()).match(/（(\d+)本）/)[1]);
     assert.equal(await rows.count(),count);
     const ids=await rows.evaluateAll(els=>els.map(el=>el.dataset.groupGame));
     assert.equal(new Set(ids).size,ids.length);assert(!ids.includes('gobblet-gobblers'));
     if(n===8)assert(!ids.includes('just-one'));
     for(const href of await rows.locator('a').evaluateAll(els=>els.map(a=>a.getAttribute('href')))){
       assert(href.startsWith('/kyo-bodo-jp/games/'));
       if(!checkedLinks.has(href)){assert.equal((await groupPage.request.get('http://127.0.0.1:8766'+href)).status(),200);checkedLinks.add(href);}
     }
     assert(await groupPage.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'group comparison overflow');
     if(n!==8)await panel.locator('summary').click();
   }
   await groupSection.screenshot({path:path.join(out,'group-size-'+width+'.png'),animations:'disabled'});
   const groupLink=groupSection.locator('details[data-group-size="8"] a[data-game-id]').first();
   const groupHref=await groupLink.getAttribute('href');await groupLink.click();
   assert.equal(await groupPage.evaluate(()=>location.pathname),groupHref);
   assert.equal(groupErrors.length,0,groupErrors.join(','));
   await groupPage.close();
   await context.close();
  }
  fs.writeFileSync(path.join(out,'report.json'),JSON.stringify({status:'PASS',records},null,2));
  // A finite before/after quality check using the same actual offer snapshot.
  const {default:lighthouse}=await import(require.resolve('lighthouse'));
  const launcher=await import(require.resolve('chrome-launcher'));
  const chrome=await launcher.launch({chromePath:chromium.executablePath(),chromeFlags:['--headless','--no-sandbox']});
  try{
   for(const desktop of [false,true])for(const [index,label] of ['before','after'].entries()){
    const result=await lighthouse(`http://127.0.0.1:${8765+index}/kyo-bodo-jp/scenes/two-player/?test=1`,
      {port:chrome.port,output:'json',onlyCategories:['performance','accessibility','best-practices','seo'],
       ...(desktop?{formFactor:'desktop',screenEmulation:{mobile:false,width:1440,height:900,deviceScaleFactor:1,disabled:false},throttlingMethod:'provided'}:{})});
    assert(!result.lhr.runtimeError,JSON.stringify(result.lhr.runtimeError));
    fs.writeFileSync(path.join(out,`lighthouse-${label}-${desktop?'desktop':'mobile'}.json`),result.report);
    console.log('LIGHTHOUSE',label,desktop?'desktop':'mobile',JSON.stringify(Object.fromEntries(Object.entries(result.lhr.categories).map(([k,v])=>[k,v.score]))));
   }
  }finally{await chrome.kill();}
 }finally{await browser.close();servers.forEach(s=>s.close());}
})().catch(error=>{fs.writeFileSync(path.join(out,'failure.txt'),String(error.stack));console.error(error);process.exitCode=1;});
