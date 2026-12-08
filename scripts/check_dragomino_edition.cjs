const pw=require(process.env.PLAYWRIGHT_PACKAGE||'playwright'),fs=require('node:fs'),{join,resolve,extname}=require('node:path'),{createServer}=require('node:http'),A=require('node:assert/strict');
const proof=process.env.PROOF_DIR; if(proof)fs.mkdirSync(proof,{recursive:true});
const test='games/dragomino/',guide='guides/rules/dragomino/',jp='https://tendaysgames.shop-pro.jp/?pid=163285200';
async function serve(root){const server=createServer((request,response)=>{const rel=decodeURIComponent(new URL(request.url,'http://localhost').pathname.slice(1));let p=resolve(root,rel);if(!(p===root||p.startsWith(root+'/')))return response.writeHead(400).end();try{if(fs.statSync(p).isDirectory())p=join(p,'index.html');response.writeHead(200,{'Content-Type':{'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp'}[extname(p)]||'application/octet-stream'}).end(fs.readFileSync(p));}catch{if(!response.headersSent)response.writeHead(404);response.end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));return [server,'http://127.0.0.1:'+server.address().port+'/'];}
const links=p=>p.locator('[data-game-id="dragomino"][data-track^="rakuten"]').evaluateAll(rows=>rows.map(x=>[x.getAttribute('href'),x.dataset.track,x.dataset.source,x.target,x.rel]));
const noOverflow=p=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+3);
(async()=>{const [s0,base]=await serve(resolve(process.argv[2]||'site-before')),[s1,url]=await serve(resolve(process.argv[3]||'site'));
try{for(const eng of (process.env.ENGINE?[process.env.ENGINE]:['chromium','webkit'])){
 const b=await pw[eng].launch(eng==='chromium'&&process.env.CHROMIUM_BINARY?{executablePath:process.env.CHROMIUM_BINARY}:{});try{for(const width of [320,390,1440]){
  const p=await b.newPage({viewport:{width,height:980},hasTouch:width<500});p.setDefaultTimeout(6000);
  const errors=[];p.on('pageerror',e=>errors.push(e.message));await p.route(/^https:.*$/,r=>r.abort());
  await p.goto(base+test+'?test=1');let old=await links(p);A.equal(old.length,2);
  A.match(await p.locator('main').innerText(),/5歳/);
  A.match(await p.locator('.howto').innerText(),/同じ地形が触れるよう/);
  if(proof)await p.screenshot({path:join(proof,eng+'-'+width+'-before.jpg'),type:'jpeg',quality:75});
  await p.goto(url+test+'?test=1');
  A.deepEqual(await links(p),old);
  A.ok(await noOverflow(p));
  A.match(await p.locator('main').innerText(),/6歳/);
  A.match(await p.locator('.howto').innerText(),/違う地形でも置ける/);
  A.match(await p.locator('.howto').innerText(),/新しく辺で接した組ごとに、たまごを1個/);
  A.ok(await p.evaluate(()=>[...document.scripts].some(e=>e.textContent.includes('game_detail_view')&&e.textContent.includes('dragomino'))));
  if(proof)await p.screenshot({path:join(proof,eng+'-'+width+'-after.jpg'),type:'jpeg',quality:75});
  await p.getByRole('link',{name:'遊び方を詳しく見る',exact:true}).click();await p.waitForURL('**/'+guide);
  A.ok(await p.locator('a[href="'+jp+'"]').count());A.ok(await noOverflow(p));
  await p.locator('#dg-two-eggs').scrollIntoViewIfNeeded();A.match(await p.locator('#dg-two-eggs').innerText(),/たまご1個/);
  A.ok(await p.locator('[href="/games/dragomino/"]').count());
  await p.goto(url+'scenes/children/?test=1');
  A.equal(await p.locator('#children-age').inputValue(),'6');
  await p.locator('#children-players').selectOption('4');await p.locator('#children-time').selectOption('20');
  const row=p.locator('#children-choice-results li[data-child-game="dragomino"]');
  A.equal(await row.count(),1);await row.waitFor({state:'visible'});
  A.match(await row.innerText(),/6歳/);A.ok(await noOverflow(p));
  A.deepEqual(errors,[]); console.log(eng,width,'local before and after, Japanese age/rule, two unchanged Rakuten URL/event entries, guide and children filter');
  await p.close();
 }}finally{await b.close();}
}}finally{s0.close();s1.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
