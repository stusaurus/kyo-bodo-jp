const pw=require(process.env.PW_WRAPPER||'playwright'),http=require('node:http'),fs=require('node:fs'),path=require('node:path'),A=require('node:assert/strict');
const root=path.resolve('site'),prefix='/kyo-bodo-jp/',eng=process.env.ENGINE||'chromium';
const out=path.resolve('audit-results/rules-guides');
const all=[['lost-cities','example'],['patchwork','pw-example'],['bandido','example'],['scout','sc-example'],['love-letter','example'],['the-mind','mind-example'],['lama','lama-score'],['the-game','tg-example'],['coyote','cy-example'],['dobble','db-example'],['codenames','cn-example'],['word-basket','wb-example'],['geistesblitz','gb-example'],['saboteur','sa-example']];
if(process.env.KYO_EDITORIAL_SKYTEAM_PREVIEW==='1')all.push(['sky-team','sky-example']);
if(process.env.KYO_EDITORIAL_CATAN_PREVIEW==='1')all.push(['catan','ct-example']);
if(process.env.KYO_EDITORIAL_SPLENDOR_PREVIEW==='1')all.push(['splendor','sp-example']);
if(process.env.KYO_EDITORIAL_CARCASSONNE_PREVIEW==='1')all.push(['carcassonne','ca-example']);
if(process.env.KYO_EDITORIAL_NANJAMONJA_PREVIEW==='1')all.push(['nanjamonja','nn-example']);
if(process.env.KYO_EDITORIAL_GEISTER_PREVIEW==='1')all.push(['geister','ge-example']);
if(process.env.KYO_EDITORIAL_BLOKUS_PREVIEW==='1')all.push(['blokus','bk-example']);
const only=process.argv.slice(2),targets=only.length?all.filter(([id])=>only.includes(id)):all;
A.ok(targets.length&&(!only.length||targets.length===only.length));fs.mkdirSync(out,{recursive:true});
const server=http.createServer((req,res)=>{const u=new URL(req.url,'http://127.0.0.1'),v=path.resolve(root,u.pathname.slice(prefix.length));if(!u.pathname.startsWith(prefix)||!(v===root||v.startsWith(root+path.sep)))return res.writeHead(404).end();const f=fs.existsSync(v)&&fs.statSync(v).isDirectory()?path.join(v,'index.html'):v;if(!fs.existsSync(f))return res.writeHead(404).end();res.writeHead(200,{'Content-Type':{'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.webp':'image/webp'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(res);});
(async()=>{await new Promise(r=>server.listen(0,'127.0.0.1',r));const b=await pw[eng].launch();try{
 for(const width of (process.env.ONLY_WIDTH?[Number(process.env.ONLY_WIDTH)]:[320,390,1440]))for(const [id,example] of targets){
 const p=await b.newPage({viewport:{width,height:900},hasTouch:width<500}),errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.route(/googletagmanager\.com|google-analytics\.com/i,x=>x.abort());
 const origin='http://127.0.0.1:'+server.address().port+prefix;
 await p.goto(origin+'games/'+id+'/',{waitUntil:'domcontentloaded'});
 const entry=p.getByRole('link',{name:'遊び方を詳しく見る'});await entry.click();await p.waitForURL('**/guides/rules/'+id+'/');await p.locator('main h1').waitFor({state:'visible'});
 A.ok(p.url().endsWith('/guides/rules/'+id+'/'));A.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));A.equal(await p.locator('h1').count(),1);
 A.equal(await p.locator('a[data-affiliate]').count(),0);
 A.ok((await p.locator('link[rel=canonical]').getAttribute('href')).endsWith('/guides/rules/'+id+'/'));
 A.equal(await p.locator('article canvas,article iframe,article button').count(),0);
 if(id==="dobble"){
  const jump=p.locator('.db-toc a[href="#db-modes"]'),r=await jump.boundingBox();A.ok(r&&r.height>=44&&r.width>=44);
  await jump.click();await p.waitForURL('**/#db-modes');
  const f=p.locator('.db-proof');await f.waitFor({state:'visible'});
  const panels=f.locator('.db-proof-panel');A.equal(await panels.count(),2);
  A.deepEqual(await panels.first().locator('[data-symbol]').evaluateAll(n=>n.map(e=>e.dataset.symbol)),['wave','diamond','wave','ring','diamond','ring']);
  A.deepEqual(await panels.last().locator('[data-symbol]').evaluateAll(n=>n.map(e=>e.dataset.symbol)),['wave','wave','wave']);
  A.equal(await f.getByRole('heading',{name:'不成立：組ごとに印が違う'}).count(),1);
  A.equal(await f.getByRole('heading',{name:'成立：同じ印が3枚にある'}).count(),1);
  A.ok(await f.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  A.equal(await f.locator('.db-proof-pair').evaluate(e=>getComputedStyle(e).gridTemplateColumns.trim().split(/\s+/).length),width<=580?1:2);
  await f.screenshot({path:out+'/'+eng+'-dobble-three-'+width+'.png',animations:'disabled'});
 }
 if(id==="lama"){
  const jump=p.locator('.lama-nav a[href="#lama-turn"]'),r=await jump.boundingBox();
  A.ok(r&&r.width>=44&&r.height>=44);await jump.click();await p.waitForURL('**/#lama-turn');
  const f=p.locator('.lama-solo');await f.waitFor({state:'visible'});
  A.deepEqual(await f.locator('li b').allTextContents(),['出発：場は3','進む：4 → 5','行き止まり：2']);
  A.deepEqual(await f.locator('.lama-solo-path i').allTextContents(),['3','4','5','2']);
  A.match(await f.locator('li').last().textContent(),/山札が残っていても引けない/);
  A.match(await f.locator('figcaption').textContent(),/2失点/);
  A.ok(await f.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  A.equal(await f.locator('ol').evaluate(e=>getComputedStyle(e).gridTemplateColumns.trim().split(/\s+/).length),width<=640?1:3);
  await f.screenshot({path:out+'/'+eng+'-lama-solo-'+width+'.png',animations:'disabled'});
 }
 if(id==="the-mind"){
  const jump=p.locator('.mind-nav a[href="#mind-example"]'),rect=await jump.boundingBox();
  A.ok(rect&&rect.height>=44&&rect.width>=44);
  await jump.click();await p.waitForURL('**/#mind-example');
  const f=p.locator('.mind-recovery');await f.waitFor({state:'visible'});
  A.equal(await f.getByRole('heading',{name:'2枚飛ばしても、減るHPは1'}).count(),1);
  A.match(await f.locator('.mind-pause').textContent(),/HP 2 → 1/);
  A.deepEqual(await f.locator('.mind-set-aside b').allTextContents(),['24','37']);
  A.deepEqual(await f.locator('.mind-keep b').allTextContents(),['62','89']);
  A.match(await f.locator('figcaption').textContent(),/配り直さず同じレベル.*HPが0なら再開せず/);
  const cols=await f.locator('.mind-destinations').evaluate(e=>getComputedStyle(e).gridTemplateColumns.trim().split(/\s+/).length);
  A.equal(cols,width<471?1:2);
  A.ok(await f.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  await f.screenshot({path:out+'/'+eng+'-the-mind-recovery-'+width+'.png',animations:'disabled'});
 }
 if(id==="scout"){
  const jump=p.locator('.sc-nav a[href="#sc-two"]'),rect=await jump.boundingBox();
  A.ok(rect&&rect.width>=44&&rect.height>=44);
  await jump.click();await p.waitForURL('**/#sc-two');
  const fig=p.locator('.sc-duet');await fig.waitFor({state:'visible'});
  A.equal(await fig.getByRole('heading',{name:/最後の場札を取ったら、\s*誰の番？/}).count(),1);
  A.match(await fig.locator('.sc-duet-live').innerText(),/場札は0枚[\s\S]*まだ自分の番[\s\S]*手札から4/);
  A.match(await fig.locator('.sc-duet-stop').innerText(),/8を取れない[\s\S]*この場でラウンド終了/);
  const cols=await fig.locator('.sc-duet-split').evaluate(e=>getComputedStyle(e).gridTemplateColumns.trim().split(/\s+/).length);
  A.equal(cols,width<511?1:2);
  A.ok(await fig.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  await fig.screenshot({path:out+'/'+eng+'-scout-two-'+width+'.png',animations:'disabled'});
 }
 if(id==="patchwork"){
  const jump=p.locator('a[href="#pw-score"]');const rect=await jump.boundingBox();
  A.ok(rect&&rect.height>=44&&rect.width>=44);
  await jump.click();await p.waitForURL('**/#pw-score');
  const score=p.locator('.pw-square-check');await score.waitFor({state:'visible'});
  A.equal(await score.locator('svg[data-pw-covered="49"]').count(),2);
  A.equal(await score.getByRole('img',{name:'49マスがひとつの7×7'}).count(),1);
  A.equal(await score.getByRole('img',{name:'同じ49マスでも真ん中に穴'}).count(),1);
  A.equal(await score.locator('.pw-square-cross').count(),1);
  A.ok(await score.evaluate(el=>el.scrollWidth<=el.clientWidth+1));
  await score.screenshot({path:out+'/'+eng+'-patchwork-seven-'+width+'.png',animations:'disabled'});
 }
 if(id==="coyote"){
  const start=p.locator('.cy-nav a[href="#cy-example"]'),startBox=await start.boundingBox();
  A.ok(startBox&&startBox.height>=44&&startBox.width>=44);
  await start.click();await p.waitForURL('**/#cy-example');
  const scene=p.locator('#cy-example');
  A.deepEqual(await scene.locator('.cy-sequence strong').allTextContents(),['8','11','コヨーテ！']);
  A.match(await scene.locator('.cy-reveal-line').textContent(),/5 ＋ 3 ＋ 2 ＋ 1 ＝ 11/);
  A.deepEqual(await scene.locator('.cy-reckon .cy-role strong').allTextContents(),['疑ったCがライフを1','宣言したBがライフを1']);
  A.ok(await scene.evaluate(x=>x.scrollWidth<=x.clientWidth+1));
  await scene.screenshot({path:out+'/'+eng+'-coyote-declaration-flow-'+width+'.png',animations:'disabled'});
  const jump=p.locator('.cy-nav a[href="#cy-special"]'),rect=await jump.boundingBox();
  A.ok(rect&&rect.height>=44&&rect.width>=44);
  await jump.click();await p.waitForURL('**/#cy-special');
  const fox=p.locator('.cy-fox-ledger');await fox.waitFor({state:'visible'});
  A.equal(await fox.getByRole('heading',{name:'最大値が2枚。片方だけ0'}).count(),1);
  A.equal(await fox.locator('.cy-fox-slots li').count(),4);
  A.equal(await fox.locator('.cy-fox-zero').count(),1);
  A.deepEqual(await fox.locator('.cy-fox-slots strong').allTextContents(),['0','5','2']);
  A.match(await fox.locator('.cy-fox-total').textContent(),/0 ＋ 5 ＋ 2 ＝ 7/);
  A.match(await fox.locator('figcaption').textContent(),/宣言が7なら.*8なら/);
  A.ok(await fox.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  await fox.screenshot({path:out+'/'+eng+'-coyote-fox-'+width+'.png',animations:'disabled'});
 }
 if(id==="bandido"){
  const jump=p.locator('.bd-toc a[href="#turn"]'),rect=await jump.boundingBox();
  A.ok(rect&&rect.height>=44&&rect.width>=44);
  await jump.click();await p.waitForURL('**/#turn');
  const fig=p.locator('.bd-join-check');await fig.waitFor({state:'visible'});
  A.equal(await fig.getByRole('img',{name:'左と上、両方で通路が合う'}).count(),1);
  A.equal(await fig.getByRole('img',{name:'左は合っているが、上の通路が壁に当たる'}).count(),1);
  A.equal(await fig.locator('.bd-joint-no').count(),1);
  A.match(await fig.innerText(),/一辺でも道と壁がぶつかったら/);
  A.ok(await fig.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  await fig.screenshot({path:out+'/'+eng+'-bandido-two-edges-'+width+'.png',animations:'disabled'});
 }
 if(id==="lost-cities"){
  const jump=p.locator('.rules-toc a[href="#score"]');const rect=await jump.boundingBox();
  A.ok(rect&&rect.height>=44,JSON.stringify({eng,width,rect}));
  await jump.click();await p.waitForURL('**/#score');
  const score=p.locator('.expedition-ledger');await score.waitFor({state:'visible'});
  A.equal(await score.locator('.expedition-ledger-steps li').count(),3);
  A.equal(await score.locator('.expedition-ledger-strip li').count(),8);
  A.equal(await score.locator('.expedition-stake').count(),2);
  A.match(await score.locator('.expedition-ledger-loss').innerText(),/−2点[\s\S]*−4点/);
  A.match(await score.locator('.expedition-ledger-gain').innerText(),/（27 − 20）× 3 ＋ 20[\s\S]*41点/);
  A.ok(await score.evaluate(el=>el.scrollWidth<=el.clientWidth+1));
  await score.screenshot({path:out+'/'+eng+'-lost-cities-score-'+width+'.png',animations:'disabled'});
 }
 if(id==="codenames"){for(const key of ["cn-setup","cn-example","cn-end","cn-clues"]){const link=p.locator(".cn-toc a[href='#"+key+"']");const bounds=await link.boundingBox();A.ok(bounds&&bounds.height>=44,key);}}
 if(id==="word-basket"){
  const tabs=p.locator(".wb-toc a");A.equal(await tabs.count(),4);
  for(const a of await tabs.all()){const box=await a.boundingBox();A.ok(box&&box.height>=44&&box.width>=44,JSON.stringify({width,box}));}
  await tabs.last().click();const help=p.locator('#wb-rules details').first();
  await help.locator("summary").press("Enter");A.equal(await help.getAttribute("open"),"");
  await help.locator("summary").press("Enter");A.equal(await help.getAttribute("open"),null);
  A.ok(await p.locator('svg[aria-labelledby="wb-ill"]').isVisible());
 }
 if(id==="geistesblitz"){
  const tabs=p.locator('.gb-tabs a');A.equal(await tabs.count(),3);for(const a of await tabs.all()){const rect=await a.boundingBox();A.ok(rect&&rect.height>=44&&rect.width>=44);}
  await tabs.last().click();const help=p.locator('#gb-end details');await help.locator('summary').press('Enter');A.equal(await help.getAttribute('open'),'');
  await help.locator('summary').press('Enter');A.equal(await help.getAttribute('open'),null);
  A.match(await p.locator('.gb-answer').textContent(),/白いおばけ/);
 }
 if(id==="carcassonne"){
  const nav=p.locator('.ca-jump a');A.equal(await nav.count(),4);
  for(const a of await nav.all()){const b=await a.boundingBox();A.ok(b&&b.width>=44&&b.height>=44,JSON.stringify({eng,width,b}));}
  A.equal(await p.locator('meta[name=robots]').getAttribute('content'),'noindex, nofollow');
  A.ok(await p.locator('.ca-hero svg').isVisible());
  A.equal(await p.locator('.ca-steps li').count(),3);
  A.match(await p.locator('.ca-example').innerText(),/タイル3枚 → 3点/);
  A.equal(await p.locator('.ca-score tbody tr').count(),3);
  const faq=p.locator('#ca-turn details');await faq.locator('summary').press('Enter');A.equal(await faq.getAttribute('open'),'');
  A.match(await faq.innerText(),/同数最多なら全員が満点/);
  await faq.locator('summary').press('Enter');A.equal(await faq.getAttribute('open'),null);
  const xml=await (await p.request.get(origin+'sitemap.xml')).text();
  A.ok(!xml.includes('/guides/rules/carcassonne/'));A.ok(xml.includes('/journal/winter-game-gathering/'));
 }
 if(id==="splendor"){
  const nav=p.locator('.sp-index a');A.equal(await nav.count(),4);
  for(const a of await nav.all()){const b=await a.boundingBox();A.ok(b&&b.width>=44&&b.height>=44,JSON.stringify({eng,width,b}));}
  A.equal(await p.locator('meta[name=robots]').getAttribute('content'),'noindex, nofollow');
  A.ok(await p.locator('.sp-engraving').isVisible());
  A.equal(await p.locator('.sp-choices li').count(),4);
  A.match(await p.locator('.sp-paid').innerText(),/白 1\s+緑 1/);
  const faq=p.locator('#sp-win details');
  await faq.locator('summary').press('Enter');A.equal(await faq.getAttribute('open'),'');
  A.match(await faq.innerText(),/購入した発展カードが少ない/);
  await faq.locator('summary').press('Enter');A.equal(await faq.getAttribute('open'),null);
  const xml=await (await p.request.get(origin+'sitemap.xml')).text();
  A.ok(!xml.includes('/guides/rules/splendor/'));A.ok(xml.includes('/journal/winter-game-gathering/'));
 }
 if(id==="catan"){
  const nav=p.locator('.ct-toc a');A.equal(await nav.count(),4);
  for(const a of await nav.all()){const box=await a.boundingBox();A.ok(box&&box.height>=44&&box.width>=44);}
  A.equal(await p.locator('meta[name=robots]').getAttribute('content'),'noindex, nofollow');
  A.ok(await p.locator('.ct-map').isVisible());A.ok(await p.locator('.ct-road').isVisible());
  A.match(await p.locator('.ct-exchange').innerText(),/羊毛 2/);
  A.match(await p.locator('.ct-exchange').innerText(),/レンガ 1/);
  const faq=p.locator('#ct-turn details');await faq.locator('summary').press('Enter');A.equal(await faq.getAttribute('open'),'');
  A.match(await faq.innerText(),/端数は切り捨て/);
  await faq.locator('summary').press('Enter');A.equal(await faq.getAttribute('open'),null);
  const xml=await (await p.request.get(origin+'sitemap.xml')).text();A.ok(!xml.includes('/guides/rules/catan/'));
 }
 if(id==="sky-team"){
  const tabs=p.locator('.sky-toc a');A.equal(await tabs.count(),4);
  for(const a of await tabs.all()){await a.waitFor({state:'visible'});const rect=await a.boundingBox();A.ok(rect&&rect.height>=44&&rect.width>=44,JSON.stringify({eng,width,rect}));}
  await p.locator('.sky-canvas').evaluate(img=>img.decode());
  A.equal(await p.locator('meta[name=robots]').getAttribute('content'),'noindex, nofollow');
  A.match(await p.locator('.sky-demo').innerText(),/＝ 7/);
  const url=await p.evaluate(async()=>{const r=await fetch('../../../sitemap.xml');if(!r.ok)throw Error('sitemap '+r.status);return r.text();});A.ok(!url.includes('/rules/sky-team/'));
  await tabs.last().click();const help=p.locator('#sky-end details');
  await help.locator('summary').press('Enter');A.equal(await help.getAttribute('open'),'');
  A.match(await help.innerText(),/同じでは止まりきれず敗北/);
  await help.locator('summary').press('Enter');A.equal(await help.getAttribute('open'),null);
 }
 if(id==="blokus"){
  A.equal(await p.locator('meta[name=robots]').getAttribute('content'),'noindex, nofollow');
  const cases=p.locator('.bk-cases li');A.deepEqual(await cases.evaluateAll(v=>v.map(x=>x.dataset.bkCase)),['corner','own-edge','other-edge']);
  A.equal(await p.locator('.bk-cases svg').count(),3);
  A.equal(await p.locator('.bk-cases').evaluate(x=>getComputedStyle(x).gridTemplateColumns.trim().split(/\s+/).length),width<=650?1:3);
  for(const x of await p.locator('.bk-nav a').all()){const r=await x.boundingBox();A.ok(r&&r.height>=44&&r.width>=44);}
  const wins=p.locator('#bk-score'),adv=wins.locator('details').first();
  await p.locator('.bk-nav a[href="#bk-score"]').click();await p.waitForURL('**/#bk-score');await adv.locator('summary').press('Enter');
  A.equal(await adv.getAttribute('open'),'');A.match(await adv.innerText(),/＋15点[\s\S]*さらに＋5点/);
  A.match(await wins.innerText(),/残り6マスで勝ち[\s\S]*3ピース/);
  await wins.screenshot({path:out+'/'+eng+'-blokus-scoring-'+width+'.png',animations:'disabled'});
 }
 if(id==="geister"){
  A.equal(await p.locator('meta[name=robots]').getAttribute('content'),'noindex, nofollow');
  A.equal(await p.locator(".ge-nav a:visible").count(),3);
  for(const el of await p.locator(".ge-nav a").all()){const b=await el.boundingBox();A.ok(b&&b.height>=44&&b.width>=44);}
  A.equal(await p.locator('#ge-setup svg rect').count(),36);
  A.match(await p.locator("#ge-grid").textContent(),/中央4列・各自の手前2段/);
  A.equal(await p.locator('#ge-setup svg circle').count(),16);
  const wins=p.locator('.ge-win li');
  A.deepEqual(await wins.evaluateAll(es=>es.map(x=>x.dataset.goal)),['capture','sacrifice','escape']);
  A.match(await wins.last().innerText(),/角に着くだけでは勝ちではありません[\s\S]*盤の外/);
  A.equal(await p.locator('.ge-example').evaluate(e=>getComputedStyle(e).gridTemplateColumns.split(/\s+/).length),width<=650?1:2);
  await p.locator('#ge-win').screenshot({path:out+'/'+eng+'-geister-winning-'+width+'.png',animations:'disabled'});
 }
 if(id==="nanjamonja"){
  A.equal(await p.locator('meta[name=robots]').getAttribute('content'),'noindex, nofollow');
  const editions=p.locator('.nn-editions');
  A.match(await editions.locator('[data-nn-edition=one]').innerText(),/どちらか1箱[\s\S]*2〜6人/);
  A.match(await editions.locator('[data-nn-edition=both]').innerText(),/2箱を混ぜる[\s\S]*最大12人/);
  A.equal(await editions.evaluate(e=>getComputedStyle(e).gridTemplateColumns.trim().split(/\s+/).length),width<=350?1:2);
  A.ok(await editions.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  await editions.screenshot({path:out+"/"+eng+"-nanjamonja-boxes-"+width+".png",animations:"disabled"});
  const seq=p.locator('.nn-lanes'),cards=seq.locator('li');
  A.deepEqual(await cards.evaluateAll(a=>a.map(i=>i.dataset.namePhase)),['name','new','call']);
  A.equal(await cards.nth(0).locator('svg').innerHTML(),await cards.nth(2).locator('svg').innerHTML());
  A.notEqual(await cards.nth(0).locator('svg').innerHTML(),await cards.nth(1).locator('svg').innerHTML());
  A.match(await cards.nth(2).innerText(),/そよたこ！[\s\S]*中央の3枚全部/);
  A.equal(await seq.evaluate(e=>getComputedStyle(e).gridTemplateColumns.trim().split(/\s+/).length),width<=640?1:3);
  A.ok(await seq.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  const sm=await p.evaluate(async()=>await (await fetch('../../../sitemap.xml')).text());A.ok(!sm.includes('/rules/nanjamonja/'));
 }
 if(id==="saboteur"){
  const tabs=p.locator('.sa nav a');A.equal(await tabs.count(),3);
  for(const a of await tabs.all()){const rect=await a.boundingBox();A.ok(rect&&rect.height>=44&&rect.width>=44);}
  const help=p.locator('#sa-setup details');await help.locator('summary').press('Enter');A.equal(await help.getAttribute('open'),'');
  A.equal(await help.locator('tbody tr').count(),8);const tb=await help.locator('table').boundingBox();A.ok(tb&&tb.x+tb.width<=width+1);
  await help.locator('summary').press('Enter');A.equal(await help.getAttribute('open'),null);
  A.ok(await p.locator('svg[aria-labelledby="sa-illustration"]').isVisible());
  const survey=p.locator('.sa-goals'),single=survey.locator('[data-goal-example="single"]'),double=survey.locator('[data-goal-example="double"]');
  A.match(await single.innerText(),/下は伏せたまま/); A.match(await double.innerText(),/上下の両方をめくる/);
  const [s1,s2]=await survey.locator('figure').evaluateAll(figures=>figures.map(x=>x.getBoundingClientRect().toJSON()));
  A.ok(s1&&s2&&s1.x+s1.width<=width+1&&s2.x+s2.width<=width+1);
  A.ok(width<=640?s2.y>s1.y+s1.height-2:s2.x>s1.x+s1.width-2,JSON.stringify({eng,width,s1,s2}));
  A.equal(await survey.getByRole('img').count(),2);
  A.match(await survey.innerText(),/手札から出す通路札にはこの例外を使えません/);
  await survey.screenshot({path:out+'/'+eng+'-saboteur-goals-'+width+'.png',animations:'disabled'});
 }
 const link=p.locator('nav a[href="#'+example+'"]').first();await link.waitFor({state:"visible"});const box=await link.boundingBox();A.ok(box&&box.height>=44,JSON.stringify({id,eng,width,box}));
 await link.click();A.equal(new URL(p.url()).hash,'#'+example);
 await p.locator('#'+example).screenshot({path:out+'/'+eng+'-'+id+'-example-'+width+'.png',animations:'disabled'});
 await p.goto(origin+'guides/rules/'+id+'/',{waitUntil:'domcontentloaded'});
 await p.locator('main h1').waitFor({state:'visible'});
 await p.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}));
 await p.waitForFunction(()=>Math.abs(window.scrollY)<2);
 A.equal(new URL(p.url()).hash,'');
 await p.screenshot({path:out+'/'+eng+'-'+id+'-hero-'+width+'.png',animations:'disabled'});
 await p.locator('main a[href="'+prefix+'games/'+id+'/"]').first().click();await p.waitForURL('**/games/'+id+'/');A.ok(p.url().endsWith('/games/'+id+'/'));A.deepEqual(errors,[]);await p.close();
 console.log(eng,id,width,'actual entry, example, return; overflow and console clean');
 }
}finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exit(1)});
