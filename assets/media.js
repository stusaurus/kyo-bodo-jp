(function () {
  window.kyoProductImage=function(url) {
    return url.startsWith('https://thumbnail.image.rakuten.co.jp/') ? url.replace('_ex=128x128','_ex=320x320') : url;
  };
  var missing=document.getElementById('missing-package');
  function fallback(img) {
    if (!(img instanceof HTMLImageElement) || !img.alt.endsWith('の商品画像')) return;
    if (img.src.startsWith('https://thumbnail.image.rakuten.co.jp/') && img.src.includes('_ex=320x320')) {
      img.src=img.src.replace('_ex=320x320','_ex=128x128');
      return;
    }
    var stage=missing.content.firstElementChild.cloneNode(true);
    stage.setAttribute('aria-label',img.alt.replace('の商品画像','：商品画像を表示できませんでした'));
    stage.firstElementChild.textContent='写真を表示できません';
    img.replaceWith(stage);
  }
  document.addEventListener('error',function(event){ fallback(event.target); },true);
  document.querySelectorAll('img').forEach(function(img){ if(img.complete && !img.naturalWidth) fallback(img); });
})();
