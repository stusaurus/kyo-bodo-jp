/* Exact minimum-age filtering for the existing static four-person comparison. */
(function(){
  'use strict';
  var root=document.getElementById('family-four-player');
  if(!root)return;
  var form=document.getElementById('family-age-form'), select=document.getElementById('family-age-select');
  var count=document.getElementById('family-age-count'), empty=document.getElementById('family-age-empty');
  var groups=Array.from(root.querySelectorAll('details'));
  if(!form||!select||!count||!empty||!groups.length)return;
  function render(){
    var all=select.value==='all', age=Number(select.value), total=0;
    groups.forEach(function(group,i){
      var rows=Array.from(group.querySelectorAll('li[data-family-game]')), matched=0;
      rows.forEach(function(row){
        row.hidden=!all&&Number(row.dataset.familyAge)>age;
        if(!row.hidden)matched++;
      });
      total+=matched;
      group.hidden=matched===0;
      group.open=all?i===0:matched>0;
      var summary=group.querySelector('summary');
      if(summary){
        if(!summary.dataset.original)summary.dataset.original=summary.textContent;
        summary.textContent=all?summary.dataset.original:summary.dataset.original.replace(/（\d+本）$/, '（'+matched+'本）');
      }
    });
    count.textContent='条件に合う掲載作品 '+total+'本';
    count.hidden=false;
    empty.hidden=total!==0;
    return total;
  }
  form.hidden=false;
  form.addEventListener('submit',function(e){e.preventDefault()});
  select.addEventListener('change',function(){
    var total=render();
    if(typeof window.kyoTrack==='function')window.kyoTrack('children_filter_change',{
      filter_dimension:'family_minimum_age',result_count:total,conversion_source:'family_four_player'
    });
  });
  render();
})();
