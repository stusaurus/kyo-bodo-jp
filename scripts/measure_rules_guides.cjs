/* Local cold-navigation lab for standalone rules; does not send analytics. */
const pw=require(process.env.PW_WRAPPER||'playwright'),http=require('node:http'),fs=require('node:fs'),path=require('node:path'),A=require('node:assert/strict');
// With title arguments, measure new pages in the candidate only: the current
// main has no equivalent guide. Without them, retain the wave-one A/B protocol.
const newTitles=process.argv.slice(4);
const ids=newTitles.length?newTitles:['lost-cities','patchwork','bandido'];
const kinds=newTitles.length?['after']:['before','after'];
const roots=[process.argv[2],process.argv[3]].map(v=>path.resolve(v));
const hosts=roots.map(base=>http.createServer((req,res)=>{
 const u=new URL(req.url,'http://127.0.0.1'),m=u.pathname.match(/^\/kyo-bodo-jp\/(.*)$/);
 if(!m)return res.writeHead(404).end();const p=path.resolve(base,m[1]);
 if(!p.startsWith(base+path.sep))return res.writeHead(404).end();
 const f=fs.existsSync(p)&&fs.statSync(p).isDirectory()?path.join(p,'index.html'):p;
 if(!fs.existsSync(f))return res.writeHead(404).end();
 const data=fs.readFileSync(f);
 res.writeHead(200,{'Cache-Control':'no-store','Content-Length':data.length,'Content-Type':{'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.svg':'image/svg+xml'}[path.extname(f)]||'application/octet-stream'});
 res.end(data);
}));
(async()=>{
 await Promise.all(hosts.map(h=>new Promise(r=>h.listen(0,'127.0.0.1',r))));const b=await pw.chromium.launch();const stats=[];
 try{for(const id of ids)for(let seq=0;seq<3;seq++)for(const kind of (seq%2?[...kinds].reverse():kinds)){
   const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true});
   const c=await p.context().newCDPSession(p);
   await c.send('Network.enable');await c.send('Network.setCacheDisabled',{cacheDisabled:true});
   await c.send('Network.emulateNetworkConditions',{offline:false,latency:120,downloadThroughput:200000,uploadThroughput:92000});
   await p.route(/googletagmanager\.com|google-analytics\.com|rakuten\.co\.jp/i,r=>r.abort());
   await p.addInitScript(()=>{window.__rulesLCP=null;new PerformanceObserver(l=>{for(const e of l.getEntries())window.__rulesLCP=e.startTime;}).observe({type:'largest-contentful-paint',buffered:true});});
   const responses=[],bad=[];p.on('response',res=>{if(!res.url().startsWith('http://127.0.0.1:'))return;if(res.status()===200)responses.push(res);else if(res.status()>=400&&!res.url().endsWith('/favicon.ico'))bad.push(res.url());});
   const url='http://127.0.0.1:'+hosts[kind==='before'?0:1].address().port+'/kyo-bodo-jp/guides/rules/'+id+'/';
   await p.goto(url,{waitUntil:'load'});
   await p.waitForFunction(()=>performance.getEntriesByName('first-contentful-paint').length>0,null,{polling:25,timeout:5000});
   const row=await p.evaluate(()=>{const n=performance.getEntriesByType('navigation')[0],paint=performance.getEntriesByName('first-contentful-paint')[0];return {fcp:paint?Math.round(paint.startTime):null,load:Math.round(n.loadEventEnd),lcp:window.__rulesLCP?Math.round(window.__rulesLCP):null};});
   const total=(await Promise.all(responses.map(async res=>Number((await res.allHeaders())['content-length']||0)))).reduce((a,b)=>a+b,0);
   A.deepEqual(bad,[]);A.ok(responses.some(q=>q.url().includes('/assets/styles.css')));
   // Titles can keep scoped CSS inline in their standalone document.
   A.ok(responses.some(q=>/assets\/rules-[a-z-]+\.css/.test(q.url()))||
        (await p.locator('head style').count())>0);
   A.ok(total>0&&row.load>0,JSON.stringify({id,kind,row,total}));stats.push({id,kind,seq,bodyBytes:total,localResponses:responses.length,...row});await p.close();
 } }finally{await b.close();hosts.forEach(h=>h.close());}
 const mid=v=>{v=v.filter(Number.isFinite).sort((a,b)=>a-b);return v.length?v[Math.floor(v.length/2)]:null;};const summary={width:390,iterations:3,linkMbps:1.6,rttMs:120,absoluteTimeIsNotRealDevice:true,baselineComparable:!newTitles.length,result:{}};
 for(const id of ids){
   summary.result[id]={};
   for(const kind of kinds){
    const data=stats.filter(q=>q.id===id&&q.kind===kind);A.equal(data.length,3);
    summary.result[id][kind]=Object.fromEntries(['fcp','load','lcp','bodyBytes','localResponses'].map(k=>[k,mid(data.map(r=>r[k]))]));
   }
 }
 console.log(JSON.stringify({summary,stats},null,2));
})().catch(e=>{console.error(e);hosts.forEach(h=>h.close());process.exitCode=1;});
