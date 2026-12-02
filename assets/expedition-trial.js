/* One illustrative route, not the original full game. No personal data or persistence. */
(function(){
'use strict';
var root=document.getElementById('expedition-trial');
if(!root)return;
var controls=root.querySelector('.expedition-controls'),routeEl=root.querySelector('#expedition-route'),scoreEl=root.querySelector('#expedition-score'),feedback=root.querySelector('#expedition-feedback'),finish=root.querySelector('#expedition-finish'),reset=root.querySelector('#expedition-reset'),buttons=Array.from(root.querySelectorAll('[data-expedition-step]'));
if(!controls||!routeEl||!scoreEl||!feedback||!finish||!reset||buttons.length!==2)return;
var route=[4],ended=false;
function render(message){
var score=route.reduce(function(sum,n){return sum+n},0)-20,last=route[route.length-1];
routeEl.textContent=route.join(' → ');
scoreEl.textContent=(score<0?'−'+Math.abs(score):String(score))+'点';
buttons.forEach(function(b){b.disabled=ended||Number(b.dataset.expeditionStep)<=last;});
finish.disabled=ended;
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