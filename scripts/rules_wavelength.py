"""Japanese edition rules with an original, non-playing editorial illustration."""
PATH = "guides/rules/wavelength/"
JP = "https://hobbyjapan.games/wavelength/"
RULES = "https://cdn.svc.asmodee.net/production-asmodeeit/uploads/2022/09/Wavelength_ITA.pdf"


def render_wavelength_rules(shell, u, asset):
    return shell(
        "ウェーブレングスの遊び方｜言葉で目盛りのどこかを伝える",
        "ウェーブレングス日本語版の準備、隠れた的とヒント、相手の左右予想、得点、少人数で遊ぶ場合をオリジナルの図解で紹介。",
        f"""
<style>
.wl-guide{{max-width:68rem;margin:auto;color:#202746;background:#f6f1e8;border:1px solid #746981;overflow:hidden}}
.wl-guide a{{color:#67315e;text-underline-offset:.21em}}
.wl-guide a:focus-visible{{outline:3px solid #814970;outline-offset:3px}}
.wl-frequency{{display:flex;align-items:center;gap:.65rem;color:#ffe2ad;font-size:.8rem;letter-spacing:.14em;font-weight:800}}
.wl-frequency::before{{content:"";width:1rem;height:1rem;border:2px solid #fac87e;border-radius:50%;box-shadow:0 0 0 .16rem #fac87e42;flex:none}}
.wl-open{{padding:clamp(.9rem,3.5vw,2.5rem);background:#202039;color:#fff8ed;border-bottom:1px solid #b68e71}}
.wl-open h1{{font:850 clamp(1.67rem,5.5vw,3.48rem)/1.14 "Hiragino Kaku Gothic ProN",Meiryo,system-ui,sans-serif;letter-spacing:.015em;margin:.3rem 0 .55rem;overflow-wrap:anywhere}}
.wl-open h1 small{{font-size:.45em;display:block;color:#f4cb91;margin:.52rem 0}}
.wl-open p{{margin:.5rem 0;line-height:1.73;max-width:36rem}}
.wl-facts{{display:flex;flex-wrap:wrap;gap:.18rem .82rem;color:#ffe6bb;font-size:.88rem}}
.wl-street{{margin:0;background:#2e2941;color:#fff3db}}
.wl-street img{{display:block;width:100%;aspect-ratio:2.55;object-fit:cover;object-position:50% 55%;height:auto;max-height:25rem}}
.wl-street figcaption{{padding:.42rem clamp(.75rem,3vw,1.5rem);font-size:.79rem;line-height:1.55}}
.wl-dials{{display:flex;flex-wrap:wrap;gap:0 .85rem;border-bottom:1px solid #c9b8b6;padding:.1rem clamp(.8rem,4vw,2rem);background:#eee2df;justify-content:flex-start}}
.wl-guide :is(.wl-dials,.wl-references) a{{display:inline-flex;min-height:44px;align-items:center;text-decoration:underline}}
.wl-studio{{max-width:54rem;margin:auto;padding:clamp(.85rem,4vw,2.6rem)}}
.wl-studio section{{padding:.52rem 0 1.2rem;margin:0 0 1.03rem;border-bottom:1px solid #c4afbf;scroll-margin-top:6.3rem}}
.wl-studio h2{{margin:.26rem 0 .64rem;color:#3b2453;font-size:clamp(1.22rem,3.3vw,1.97rem);line-height:1.42;letter-spacing:.016em}}
.wl-studio p,.wl-studio li{{line-height:1.78;margin:.36rem 0}}
.wl-studio ol{{padding-left:1.26rem}}
.wl-show{{margin:.82rem 0;background:#252241;color:#fff2d9;padding:clamp(.78rem,3vw,1.4rem);border-radius:.45rem;box-shadow:inset 0 0 0 1px #7d608a}}
.wl-show figcaption{{font-weight:850;font-size:1.05rem;color:#ffe2a9}}
.wl-banks{{display:flex;justify-content:space-between;gap:.5rem;margin:.65rem 0 .16rem;font-size:.88rem}}
.wl-wave{{margin:.32rem 0;background:#f6ebd7;color:#382749;border-radius:.32rem;padding:.65rem}}
.wl-wave svg{{width:100%;display:block;height:auto}}
.wl-key{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.1rem .6rem;font-size:.82rem}}
.wl-reveal{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.45rem .7rem;margin:.68rem 0}}
.wl-reveal div{{padding:.5rem .63rem;background:#383058;border-top:2px solid #e9af84;font-size:.88rem;line-height:1.5}}
.wl-reveal strong{{display:block;color:#ffd99f;font-size:1.13rem}}
.wl-small{{border-left:3px solid #966f9e;padding:.55rem .75rem;background:#eee3ec}}
.wl-references{{display:flex;flex-wrap:wrap;gap:0 .85rem}}
@media(max-width:620px){{.wl-street img{{aspect-ratio:1.7;object-position:49% 47%}}}}
@media(max-width:370px){{.wl-dials{{column-gap:.63rem}}.wl-dials a{{font-size:.84rem}}.wl-reveal div{{padding:.46rem}}}}
</style>
<article class="wl-guide">
<header class="wl-open"><div class="wl-frequency">夜の音を聴く / 声で渡す距離</div>
<h1>ウェーブレングス<small>遊び方ガイド</small></h1>
<p>「放課後の商店街」は、どれくらいにぎやか？ 同じ言葉から浮かんだ景色の違いを話し、見えない的へ目盛りを合わせます。</p>
<p class="wl-facts" aria-label="日本語版仕様"><b>2〜12人以上</b><span>約30〜45分</span><span>14歳以上</span></p></header>
<figure class="wl-street"><img class="wl-street-image" src="{asset('rules/wavelength-blue-hour-signal.webp')}" width="1080" height="720" decoding="async" alt="雨上がりの商店街を前に、二人が別々の音を想像する。静かな通りの奥に、灯りのともった店が並ぶ。製品・盤面・カードではありません。"><figcaption>想像した音の違いを描いたオリジナル挿絵。製品・盤面・カードではありません。</figcaption></figure>
<nav class="wl-dials" aria-label="遊び方の目次"><a href="#wl-start">準備と役割</a><a href="#wl-example">一手の図解</a><a href="#wl-finish">得点と勝敗</a><a href="#wl-small">2人で遊ぶ</a></nav>
<div class="wl-studio">
<section id="wl-start"><h2>的が見えるのは、手番チームの出題役だけ</h2>
<p>箱のトレイに装置を置き、得点トークンと推測トークンを用意。二つのチームに分かれ、最初の出題役を選びます。対戦では<strong>先攻0点、後攻1点</strong>から始めます。</p>
<ol><li>出題役はカードを1枚引き、使う面のお題を両チームに伝えます。</li><li>スクリーンを閉じたままホイールを回し、的の位置をランダムにします。出題役だけが全開にして確認。4点の部分が全部見えなければ、閉じて回し直します。</li><li>お題の両端の間で、狙った度合いを連想させる一つのヒントを伝えます。的がほかの人に見えないよう、自分の方に向けたままです。スクリーンを閉じて装置を味方に向けたら、その後は説明や表情を足せません。</li></ol>
<p class="wl-small">カードの言葉やその同義語、位置を直接伝える数字・割合はヒントにしません。数字が固有名詞の一部である場合は別です。</p>
</section>
<section id="wl-example"><h2>「商店街」を、チームでどこに置く？</h2>
<p>手番チームはヒントの意味を話し合い、針を合わせて確定。続いて相手チームは、<strong>確定した針より、的の中心が右か左か</strong>を決めます。答えを見るのは両方が決めてから。</p>
<figure class="wl-show"><figcaption>例：お題は「落ち着いた ↔ にぎやか」、ヒントは「放課後の商店街」</figcaption>
<div class="wl-banks" aria-hidden="true"><span>落ち着いた</span><span>にぎやか</span></div>
<div class="wl-wave">
<svg viewBox="0 0 360 78" role="img" aria-label="横一列の説明用の尺度。予想の針は3点の欄。的の中心の4点欄は針の右。">
<path d="M14 28h332" stroke="#9985a5" stroke-width="2"/><path d="M18 24v8m316-8v8" stroke="#4e3558" stroke-width="2"/>
<g fill="#714875"><rect x="172" y="18" width="22" height="20" rx="4"/><rect x="196" y="18" width="22" height="20" rx="4"/><rect x="220" y="15" width="22" height="26" rx="4" fill="#603a6c"/><rect x="244" y="18" width="22" height="20" rx="4"/><rect x="268" y="18" width="22" height="20" rx="4"/></g>
<g text-anchor="middle" fill="#fffcef" font-family="system-ui,sans-serif" font-size="14" font-weight="800"><text x="183" y="33">2</text><text x="207" y="33">3</text><text x="231" y="33">4</text><text x="255" y="33">3</text><text x="279" y="33">2</text></g>
<path d="m207 43 6 9h-12zM207 51v12" fill="#a54932" stroke="#a54932" stroke-width="2"/><path d="M231 5v7" stroke="#42305c" stroke-width="2"/><path d="M210 67h34m-7-4 7 4-7 4" stroke="#42305c" stroke-width="2" fill="none"/>
</svg>
<div class="wl-key" aria-hidden="true"><span>▲ 味方が置いた針</span><span>→ 的の中心は右だった</span></div></div>
<div class="wl-reveal"><div><span>手番チーム</span><strong>3点</strong><span>針が3点の範囲に入った。</span></div><div><span>相手チーム</span><strong>1点</strong><span>中心は右、と当てた。</span></div></div>
<p>見え方を説明するために作った静止図です。実際の装置・カードの再現ではありません。</p></figure>
</section>
<section id="wl-finish"><h2>4点は中心。相手に1点が入らない</h2>
<p>手番チームは針が入った位置で2〜4点、的の外なら0点。得点区画の境目は高い方です。相手は中心の左右を当てると1点。ただし<strong>手番側が4点なら相手は0点</strong>です。</p>
<p>ふつうは交互に手番を行い、毎回出題役を交代します。4点を取ったのに得点でまだ負けているなら、別の出題役で続けてもう一手番。どちらかが10点に達した手番で、高得点のチームが勝ち。同点なら両チームが一手番ずつ行い、その2手で差がつくまで繰り返します。</p>
</section>
<section id="wl-small"><h2>2人なら、協力ルールで同じ目盛りを読む</h2>
<p>公式ルールには2〜5人に向く協力ルールもあります。全員が同じチームなので、左右を予想する相手はいません。ふたりなら、的を見る役と目盛りを決める役を交代しながら、最初の7枚から始めます。中心は3点でさらにカードを1枚追加。山札が尽きたら合計点を公式表で確かめます。</p>
<div class="wl-references"><a href="{JP}">ホビージャパン：日本語版の仕様</a><a href="{RULES}">Asmodee：公式ルールPDF（イタリア語）</a><a href="{u('games/wavelength/')}">作品情報に戻る</a></div>
</section></div></article>""",
        PATH,
    )
