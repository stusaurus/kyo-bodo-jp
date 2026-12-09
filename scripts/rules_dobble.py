"""Static, independently illustrated Japanese Dobble (2023) rules."""
PATH = "guides/rules/dobble/"
JP = "https://hobbyjapan.games/dobble/"
RULES = "https://images-fr-cdn.asmodee.com/eu-central-1/filer_public/d6/21/d6217fa7-0ee5-4f6e-8216-d42bdf6f3b13/dobb01es_rules_lr.pdf#page=6"


def render_dobble_rules(shell, u, asset):
    return shell(
        "ドブルの遊び方｜二枚に共通する、ただひとつ",
        "通常のドブル日本語版（2〜8人・約15分・6歳以上）の遊び方。大きさの違う絵も見比べ、共通の印を声に出して山から取る遊び方を図解。",
        f"""
<style>
.do-lab{{max-width:65rem;margin:auto;color:#142e3a;background:#fff9ee;border:1px solid #b0a17d}}
.do-poster{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.02fr);align-items:center;background:#142f41;color:#fff0d3}}
.do-title{{padding:clamp(1rem,4vw,3.15rem)}}
.do-title h1{{font-size:clamp(1.9rem,5.2vw,3.8rem);margin:.26rem 0 .42rem;color:#fff2d9;line-height:1.07;letter-spacing:.035em}}
.do-kicker{{margin:0;color:#ffcc7e;font-weight:750;font-size:.8rem;letter-spacing:.19em}}
.do-title p+strong{{display:block;margin-top:.75rem;color:#d2e8e4;font-size:.91rem}}
.do-poster img{{display:block;width:100%;height:auto}}
.do-tabs{{display:flex;flex-wrap:wrap;gap:0 .9rem;padding:.1rem clamp(.8rem,3vw,2rem);background:#e9d5a7;color:#153040}}
.do-lab a{{text-decoration:underline;text-underline-offset:.2em}}.do-lab a:focus-visible{{outline:3px solid #99402c;outline-offset:3px}}
.do-lab .do-tabs a:nth-child(n),.do-end a{{display:inline-flex;align-items:center;min-height:44px;color:#154253}}
.do-content{{max-width:53rem;margin:auto;padding:clamp(.85rem,3.8vw,2.8rem)}}.do-content section{{scroll-margin-top:7rem}}.do-content h2{{font-size:clamp(1.3rem,3vw,2.1rem);line-height:1.37}}.do-content p,.do-content li{{line-height:1.78}}
.do-match{{margin:1rem 0;padding:clamp(.65rem,2.6vw,1.45rem);background:#f3e9d1;border:1px solid #a99776}}
.do-match figcaption{{font-weight:750;margin-bottom:.6rem}}
.do-fields{{display:grid;grid-template-columns:1fr 1fr;gap:clamp(.35rem,2vw,.9rem);margin:.65rem 0}}
.do-frame{{padding:.56rem;min-width:0;background:#fffaf0;border:1px solid #a99776;border-top:4px solid #947447}}
.do-frame span{{display:block;font-size:.92rem}}.do-frame em{{font-style:normal;white-space:nowrap}}
.do-hit{{display:flex;gap:.35rem;align-items:center;min-height:2.4rem;margin:.32rem 0;color:#155472}}
.do-hit svg{{flex:0 0 auto;color:#175f7c}}.do-hit b{{font-size:.89rem;line-height:1.28}}
.do-answer{{border-top:1px dashed #a79169;padding-top:.45rem;margin:.45rem 0 .1rem}}
.do-deck{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.5rem;list-style:none;padding:0}}
.do-deck li{{background:#e7efea;border-top:3px solid #456f71;padding:.46rem .55rem;font-size:.93rem}}
.do-deck b{{display:block;color:#2a5f63;font-size:1.01rem}}
.do-end{{display:flex;flex-wrap:wrap;gap:0 1.0rem;border-top:1px solid #ad9e81}}
@media(max-width:650px){{.do-poster{{grid-template-columns:1fr}}.do-title{{padding:.94rem .8rem .4rem}}.do-title h1{{font-size:clamp(1.85rem,8vw,2.7rem)}}.do-tabs{{column-gap:.62rem}}.do-tabs a{{font-size:.88rem}}.do-deck{{grid-template-columns:1fr}}}}
</style>
<article class="do-lab">
<header class="do-poster"><div class="do-title"><p class="do-kicker">きょうボド　発見の観測室</p><h1>ドブルの遊び方</h1><p>二枚のあいだに、同じ印はたったひとつ。見つけた瞬間のひと言で、次の札に切り替わります。</p><strong>通常の日本語版 ｜ 2〜8人・約15分・6歳以上</strong></div><img class="do-observatory" src="{asset('rules/dobble-signal-observatory.svg')}" width="920" height="480" decoding="async" alt="夜の観測室。離れた二つの窓に、大小の同じ青い風車が見える独自のイメージ。実物のカードや商品画像ではありません。"></header>
<nav class="do-tabs" aria-label="遊び方の目次"><a href="#do-match">共通の印</a><a href="#do-start">置き方と進め方</a><a href="#do-win">勝ち方・よくある違い</a></nav>
<div class="do-content">
<section id="do-match"><h2>大きさは違っても、同じ印</h2>
<p>実際のカードには印が8つ。通常版では、どの二枚を見比べても同じ印は一つだけです。色と形が同じなら、描かれている大きさが違っても同じ印と数えます。</p>
<figure class="do-match"><figcaption>二枚を比べるイメージ。実物のカードや絵は使っていません。</figcaption>
<div class="do-fields">
 <div class="do-frame"><strong>手元の札の例</strong><div class="do-hit"><svg width="29" height="29" viewBox="0 0 48 48" aria-hidden="true"><path d="M24 24V5L41 9ZM24 24h19L39 41ZM24 24v19L7 39ZM24 24H5L9 7Z" fill="currentColor"/></svg><b>小さい青い風車</b></div><span>ほかに：<wbr><em>切符、</em><wbr><em>腕時計</em></span></div>
 <div class="do-frame"><strong>中央の山の例</strong><div class="do-hit"><svg width="38" height="38" viewBox="0 0 48 48" aria-hidden="true"><path d="M24 24V5L41 9ZM24 24h19L39 41ZM24 24v19L7 39ZM24 24H5L9 7Z" fill="currentColor"/></svg><b>大きい青い風車</b></div><span>ほかに：<wbr><em>やかん、</em><wbr><em>赤いボタン</em></span></div>
</div>
<p class="do-answer"><b>「風車！」と名前を声に出します。</b> 山から取る遊び方なら、取った札を手元のいちばん上へ。その一枚が、次に比べる自分の札です。</p></figure></section>
<section id="do-start"><h2>山から取る遊び方</h2>
<p>通常版に入っている5つのミニゲームのうち、中央の札を集める遊び方を紹介します。</p>
<ol class="do-deck"><li><b>1　配る</b>全カードを混ぜ、一人に1枚ずつ裏向きで配ります。残りは中央に表向きで重ねます。</li><li><b>2　同時にめくる</b>全員が手元の一枚を同時に表にします。自分のいちばん上と、中央の山のいちばん上を見比べます。順番はありません。</li><li><b>3　呼んで、取る</b>先に共通の印を正しく言った人が中央の一枚を取り、自分の山に表向きで重ねます。中央にも次の札が現れ、全員がすぐに探し直します。</li></ol></section>
<section id="do-win"><h2>中央の山がなくなったら、枚数で勝負</h2>
<p>中央の札を取り切ったら終了。いちばん多くカードを集めた人の勝ちです。宣言が先で、同時だったときは先に取った人。最後に同点なら、2人では1枚ずつ取って同時に表にし、共通の印を先に宣言した方が勝ち。3人以上の同点は、公式ルールの「ホットポテト」で決着します。</p>
<p><strong>「見つける」は共通でも、札の行き先は遊び方ごとに違います。</strong> 別のミニゲームでは先に自分の札を減らすことを目指したり、相手の札に重ねたりします。今回は中央から取る遊び方で進めます。</p>
<div class="do-end"><a href="{JP}">ホビージャパン：通常日本語版の仕様</a><a href="{RULES}">Asmodee：通常版の公式ルール（スペイン語PDF）</a><a href="{u('games/dobble/')}">作品情報に戻る</a></div></section>
</div></article>""", PATH)
