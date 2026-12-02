/* One illustrative route, not the original full game. No personal data or persistence. */
(function(){
'use strict';
var root=document.getElementById('expedition-trial');
if(!root)return;
var controls=root.querySelector('.expedition-controls'),routeEl=root.querySelector('#expedition-route'),scoreEl=root.querySelector('#expedition-score'),feedback=root.querySelector('#expedition-feedback'),finish=root.querySelector('#expedition-finish'),reset=root.querySelector('#expedition-reset'),buttons=Array.from(root.querySelectorAll('[data-expedition-step]'));
var explanation=root.querySelector('#expedition-explanation'),nodes=Array.from(root.querySelectorAll('[data-expedition-node]')),edges=Array.from(root.querySelectorAll('[data-expedition-edge]'));
if(!controls||!routeEl||!scoreEl||!feedback||!finish||!reset||!explanation||buttons.length!==2||nodes.length!==3||edges.length!==3)return;
var formula=root.querySelector('#expedition-formula'),mapLabel=root.querySelector('#expedition-map-label');
if(!formula||!mapLabel)return;
var route=[4],ended=false;
function render(message){
var score=route.reduce(function(sum,n){return sum+n},0)-20,last=route[route.length-1];
routeEl.textContent=route.join(' → ');
scoreEl.textContent=(score<0?'−'+Math.abs(score):String(score))+'点';
formula.textContent=route.join(' + ')+' − 20';
mapLabel.textContent=ended?'遠征記録 / 探索終了':last===4?'遠征記録 / 出発地点':'遠征記録 / 途中の遺跡';
root.classList.toggle('is-profitable',score>=0);
root.classList.toggle('is-negative',score<0);
buttons.forEach(function(b){b.disabled=ended||Number(b.dataset.expeditionStep)<=last;});
finish.disabled=ended;
root.classList.toggle('is-ended',ended);
explanation.hidden=!ended;
nodes.forEach(function(node){
var n=Number(node.dataset.expeditionNode);
node.classList.toggle('is-visited',route.indexOf(n)!==-1);
node.classList.toggle('is-current',n===last);
node.classList.toggle('is-skipped',n<last&&route.indexOf(n)===-1);
});
edges.forEach(function(edge){
var active=route.some(function(n,i){return i>0&&route[i-1]+'-'+n===edge.dataset.expeditionEdge;});
edge.classList.toggle('is-active',active);
});
feedback.textContent=message;
}
buttons.forEach(function(b){b.addEventListener('click',function(){
var n=Number(b.dataset.expeditionStep);
if(ended||[7,10].indexOf(n)<0||n<=route[route.length-1])return;
route.push(n);
if(n===10){ended=true;render(route.length===3?'途中の遺跡も探索できました。遠征終了。':'10に先に進んだので7には戻れません。遠征終了。');reset.focus();}
else{render('7に到達。次は10へ進むことも、ここで終了することもできます。');buttons[1].focus();}
});});
finish.addEventListener('click',function(){if(ended)return;ended=true;render('ここで遠征終了。数字の合計から20点を引いた結果です。');reset.focus();});
reset.addEventListener('click',function(){route=[4];ended=false;render('どちらから探索する？');buttons[0].focus();});
controls.hidden=false;
render('どちらから探索する？');
})();