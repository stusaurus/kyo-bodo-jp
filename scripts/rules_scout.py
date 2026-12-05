"""Original static editorial guide for Oink Games' SCOUT."""
from html import escape

SCOUT_RULES_PATH = "guides/rules/scout/"
SCOUT_MANUAL = "https://www.spellenlab.be/media/files/1d561cfec1ecc15102c0ce63d653de7cf40f34cc.pdf"


def _line(nums, label, highlight=()):
    items = "".join(
        f'<li class="{"sc-next" if i in highlight else "sc-keep"}">{n}</li>'
        for i, n in enumerate(nums)
    )
    return f'<div class="sc-line" role="img" aria-label="{escape(label)}"><ol aria-hidden="true">{items}</ol></div>'


def render_scout_rules(shell, u, asset):
    # SVG is an original geometric stage sketch; the diagrams are plain numbered markers.
    stage = """<svg class="sc-stage-art" viewBox="0 0 512 240" aria-hidden="true" focusable="false">
<defs><linearGradient id="sc-light" x2="0" y2="1"><stop stop-color="#ffc879" stop-opacity=".83"/><stop offset="1" stop-color="#ffc879" stop-opacity="0"/></linearGradient>
<pattern id="sc-rope" width="17" height="15" patternUnits="userSpaceOnUse"><path d="M1 13L12 2" stroke="#d68973" stroke-opacity=".27" stroke-width="1.5"/></pattern></defs>
<path fill="#391829" d="M0 0h512v240H0z"/><path fill="#522139" d="M0 0h512v44Q257 131 0 44z"/>
<path fill="url(#sc-rope)" d="M0 0h512v44Q257 131 0 44z"/>
<path fill="#6d3046" d="M0 0q59 27 92 0c-9 95-21 151-58 192L0 218Zm512 0q-59 27-92 0c9 95 21 151 58 192l34 26Z"/>
<path fill="url(#sc-light)" d="M147 48 212 209H48Zm110 13 64 148H192Zm110-13 99 161H302Z"/>
<path fill="#f8b860" d="M146 27l17 0 3 14-12 8-13-8Zm104 18h15l6 13-13 8-13-8Zm109-18h17l5 14-14 8-11-8Z"/>
<ellipse cx="256" cy="204" rx="166" ry="27" fill="#c08666" opacity=".46"/><path d="M106 204h301m-265 12h234" fill="none" stroke="#f0bb8b" opacity=".68"/>
<g fill="#f4ddaa"><circle cx="101" cy="91" r="2"/><circle cx="209" cy="103" r="2"/><circle cx="397" cy="92" r="2"/><path d="M81 118h12m-6-6v12m252-25h13m-6-6v12"/></g>
<g fill="none" stroke="#f4d8a8" stroke-width="4" stroke-linecap="round"><path d="M142 174q8-26 22-21t6 20m-5-16 23-17m77 40 14-30m-11 15-22-10m24 9 21 7m42 1q6-26 23-25m-17 11 29 12"/><circle cx="162" cy="144" r="5"/><circle cx="279" cy="142" r="5"/><circle cx="356" cy="139" r="5"/></g></svg>"""
    active = _line((5, 6, 7), "場札は左から5、6、7。左端の5を取る", (0,))
    hand = _line((2, 4, 6, 9), "元の手札は左から2、4、6、9")
    ready = _line((2, 4, 5, 6, 9), "4と6の間に5を差し、連番4、5、6ができる", (1, 2, 3))
    remains = _line((6, 7), "場に残るのは6、7の2枚")
    html = f'''<article class="sc-guide">
<header class="sc-mast" aria-labelledby="sc-title"><div class="sc-mast-copy">
<a href="{u("games/scout/")}" class="sc-back">SCOUTの作品情報へ</a>
<p class="sc-eye">サーカス団の進行表</p><h1 id="sc-title">SCOUTの遊び方</h1>
<p class="sc-lead">この並びは変えられない。<br>だったら、間に1枚加えてみる。</p>
<p class="sc-scope">オインクゲームズ版／3〜5人の基本と2人用ルール</p>
</div>{stage}</header>
<nav class="sc-nav" aria-label="このページの目次"><a href="#sc-setup">準備</a><a href="#sc-turn">手番</a><a href="#sc-example">一手の例</a><a href="#sc-score">得点</a><a href="#sc-two">2人用</a></nav>
<section id="sc-setup"><p class="sc-eye">開演前</p><h2>配られた順に持つ。<br>向きの選択は最初だけ。</h2>
<p>カードには向きによって使う数字が二つあります。左右の順番と上下の向きを混ぜ、プレイヤー数に合う枚数を配ります。</p>
<ul class="sc-deal"><li><b>3人</b><span>10が書かれた9枚を抜く。1人12枚。</span></li><li><b>4人</b><span>9と10の1枚を抜く。1人11枚。</span></li><li><b>5人</b><span>全45枚を使う。1人9枚。</span></li></ul>
<p>手札を見たら、ラウンドの開始時に限り、<strong>全部まとめて180度回す</strong>か、そのままかを選べます。あとは順番も向きも固定。1枚だけを回したり、連番になるように並べ替えたりはできません。</p>
<p>スカウトチップを中央に置き、各自に「スカウト＆ショー」チップを1枚。最初の人を決め、時計回りに進めます。</p>
</section>
<section id="sc-turn"><p class="sc-eye">演目の選び方</p><h2>出すか、端から1枚取るか。</h2>
<dl class="sc-actions">
<dt>ショー</dt><dd>手札から1枚、または<strong>隣り合う</strong>同じ数字・連番（昇順でも降順でも可）を出します。場が空なら有効な組を自由に出せます。場札があるなら、それより強い組が必要です。前の場札は獲得して、裏向きに自分の前へ置きます。</dd>
<dt>スカウト</dt><dd>場札の<strong>左端か右端から1枚</strong>を取ります。場札が1枚だけならその1枚を取れます。取ったカードだけは向きを選び、手札の好きな場所に差し込めます。元の手札の並びはそのまま。場札の持ち主は中央からスカウトチップを1枚得ます。</dd>
<dt>スカウト＆ショー</dt><dd>チップを使い、先に1枚スカウトしてから、同じ手番で続けてショーします。<strong>各ラウンド1人1回</strong>。出す組は、スカウト後に残った場札と比べます。</dd>
</dl>
<figure class="sc-order" id="sc-order" aria-labelledby="sc-order-title">
<figcaption><p class="sc-eye">ショーの審査票</p><h3 id="sc-order-title">出せるか迷ったら、この順で。</h3><p>上から比べ、差がついたら決まりです。</p></figcaption>
<ol class="sc-judges">
<li><h4>枚数</h4><dl><div><dt>場</dt><dd>8・8</dd></div><div><dt>出せる</dt><dd>2・3・4</dd></div></dl><p>3枚は2枚より強い。数字の大きさも、組の種類もまだ見ません。</p></li>
<li><h4>組の種類</h4><dl><div><dt>場</dt><dd>8・9</dd></div><div><dt>出せる</dt><dd>2・2</dd></div></dl><p>どちらも2枚。連番より、同じ数字をそろえた組が強い。</p></li>
<li><h4>いちばん小さい数字</h4><dl><div><dt>場</dt><dd>4・5・6</dd></div><div><dt>出せる</dt><dd>5・6・7</dd></div></dl><p>3枚の連番同士。いちばん小さい数字の5が4より大きい。</p></li>
</ol><p class="sc-tie"><strong>同じ強さでは出せません。</strong> たとえば場が4・5・6なら、逆順の6・5・4も同じ強さです。</p>
</figure>
</section>
<section id="sc-example"><p class="sc-eye">ある一手</p><h2>端の「5」で、<br>4・5・6をそろえる。</h2>
<div class="sc-story">
<div><p><b>01</b> 場札は5・6・7。5と7は端、6は真ん中。</p>{active}</div>
<div><p><b>02</b> 元の手札。4の次は6なので、ここは連番ではありません。</p>{hand}</div>
<div><p><b>03</b> 端の5を選び、4と6の間へ。ほかのカードは動かしません。</p>{ready}</div>
<div><p><b>04</b> 残った場札は6・7の2枚。</p>{remains}</div>
</div>
<p>「スカウト＆ショー」なら、この手番で<strong>4・5・6の3枚</strong>を出せます。数字が低くても、枚数で勝つので6・7の2枚を獲得します。通常のスカウトだけなら、5を手札に入れたところで次の人の番です。</p>
<p class="sc-diagram-note">数字の丸は並びと枚数を見やすくするための模式図です。カードの絵・裏面の数字の組み合わせは再現していません。</p>
</section>
<section id="sc-score"><p class="sc-eye">終演と集計</p><h2>取った分は足す。<br>残した手札は引く。</h2>
<p>誰かがショーで手札を出し切るか、最後のショーの後でほかの全員がショーをせず、スカウトだけして一周すると、ラウンドは終わります。</p>
<div class="sc-tally" aria-label="得点例：獲得カード5枚とスカウトチップ2枚から残った手札3枚を引いて4点"><span>獲得<br><b>5枚</b></span><span>＋</span><span>チップ<br><b>2枚</b></span><span>−</span><span>手札<br><b>3枚</b></span><span>＝ <b>4点</b></span></div>
<p>獲得した裏向きのカードとスカウトチップは各1点。残った手札は1枚につき−1点です。ただし、<strong>最後のショーに誰も出し返せず終わった場合は、そのショーの持ち主から手札分を引きません</strong>。開始役を左へ渡し、人数と同じラウンド数を遊んで合計点を比べます。</p>
</section>
<section id="sc-two"><p class="sc-eye">2人だけの進行表</p><h2>スカウトしても、<br>まだ自分の番。</h2>
<ol><li>9と10の1枚を抜きます。1人に11枚を配り、残り22枚は第2ラウンド用に取り分けます。各ラウンド、各自にスカウトチップを3枚。スカウト＆ショーは使いません。</li>
<li>スカウトするたび、自分のチップを1枚中央へ支払います。相手には渡しません。スカウト後も同じ人の番で、ショーするか、もう一度スカウトします。</li>
<li>ショーで手札を出し切るか、ショーもスカウトもできなくなったら終了。残ったスカウトチップは1枚1点です。開始役を交代して第2ラウンドを遊び、2回の合計点を比べます。</li></ol>
</section>
<footer class="sc-sources"><p>出典はオインクゲームズ版です。旧版「SCOUT!」とは対象人数や用具が異なります。版ごとの細部は同梱の説明書をご確認ください。</p><a href="https://oinkgames.com/ja/games/analog/scout/">オインクゲームズ：日本語の公式作品情報</a><a href="{SCOUT_MANUAL}">オインクゲームズ発行の説明書 v1.1（英語PDF・SpellenLab所蔵）</a></footer>
</article>'''
    return shell(
        "SCOUTの遊び方を詳しく｜手札の順番・得点・2人用",
        "オインクゲームズ版SCOUTの準備、手札の向き、端からのスカウト、ショーの強さ、得点と2人用ルールを、実際に使える一手の模式図で解説。",
        html,
        SCOUT_RULES_PATH,
        extra=f"<style>{_STYLE}</style>",
    )


_STYLE = """
.sc-guide{--sc-dark:#311726;--sc-text:#372032;--sc-line:#a46664;--sc-paper:#fff3dd;max-width:950px;margin:0 auto;padding:clamp(13px,4vw,47px);color:var(--sc-text);line-height:1.78;}
.sc-guide,.sc-guide *{box-sizing:border-box}.sc-guide p,.sc-guide h1,.sc-guide h2,.sc-guide h3{margin:0}
.sc-mast{background:#311726;color:#fff1cb;border-radius:7px 7px 0 0;overflow:hidden;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);align-items:center;box-shadow:inset 0 -3px #e6a963}
.sc-mast-copy{padding:clamp(18px,4vw,44px);position:relative}.sc-guide .sc-back{display:inline-flex;align-items:center;min-height:44px;color:#ffd990;text-underline-offset:3px}
.sc-guide .sc-eye{font:700 .78rem/1.5 ui-monospace,monospace;letter-spacing:.09em;text-transform:uppercase;color:#774154;margin:0 0 10px}
.sc-mast .sc-eye{color:#f7bf89;margin:14px 0 10px}.sc-guide h1{font-size:clamp(2.1rem,5.4vw,4rem);line-height:1.12;color:#fff1cb}
.sc-guide .sc-lead{font-size:clamp(.98rem,2.1vw,1.24rem);line-height:1.65;margin:15px 0 8px}.sc-guide .sc-scope{font-size:.8rem;color:#f6d5ab}
.sc-stage-art{display:block;width:100%;height:auto}
.sc-nav{display:flex;align-items:stretch;gap:2px;flex-wrap:wrap;background:#ba7d6d;padding:2px}
.sc-guide .sc-nav a{flex:1 1 105px;display:flex;align-items:center;justify-content:center;min-height:44px;background:#f9e2bf;padding:5px;text-align:center;color:#542837;font-weight:700;text-decoration:none}
.sc-guide .sc-nav a:hover,.sc-guide .sc-nav a:focus-visible{text-decoration:underline;background:#f8d397}
.sc-guide section{padding:clamp(24px,4.5vw,48px) clamp(0px,4vw,28px);border-bottom:1px solid #c39381;scroll-margin-top:90px}
.sc-guide section h2{font-size:clamp(1.48rem,4.2vw,2.65rem);line-height:1.28;margin-bottom:14px}
.sc-guide section>p+p{margin-top:12px}.sc-guide section strong{color:#662448}
.sc-deal,.sc-story{list-style:none;padding:0;margin:12px 0}.sc-deal li{display:grid;grid-template-columns:3.5rem 1fr;gap:.4rem;border-top:1px solid #c48d7e;padding:7px 0}
.sc-deal li:last-child{border-bottom:1px solid #c48d7e}.sc-deal b{font-weight:800;color:#6e314b}
.sc-actions{margin:15px 0;display:grid;grid-template-columns:minmax(7.4rem,.32fr) minmax(0,1fr);gap:8px 0;border-left:3px solid #84546b}
.sc-actions dt,.sc-actions dd{padding:12px;margin:0;background:#f6e6df}.sc-actions dt{font-weight:800;color:#6c2349}
.sc-order{margin:24px 0 0;background:#fff1d7;border:1px solid #9d6868;border-radius:4px;overflow:hidden}
.sc-order figcaption{padding:clamp(15px,3vw,25px);background:#482538;color:#fff1d7}
.sc-order figcaption .sc-eye{color:#f6cb8a;margin-bottom:4px}
.sc-order figcaption h3{font-size:clamp(1.05rem,2.8vw,1.4rem);line-height:1.38;color:inherit}
.sc-order figcaption p:last-child{font-size:.89rem;margin-top:6px}
.sc-judges{counter-reset:scjudge;list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.sc-judges li{counter-increment:scjudge;padding:13px clamp(10px,2vw,18px);min-width:0;border-inline-end:1px dashed #a77b70}
.sc-judges li:last-child{border-inline-end:0}
.sc-judges h4{margin:0 0 7px;font-size:.96rem;line-height:1.45}
.sc-judges h4:before{content:"0" counter(scjudge);display:inline-block;margin-inline-end:.45em;font:700 .78rem/1 monospace;color:#794255}
.sc-judges dl{margin:0 0 7px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px}
.sc-judges dl>div{min-width:0;padding:4px;text-align:center;background:#ede0ce;border-bottom:2px solid #a68277}
.sc-judges dl>div:nth-child(2){background:#f8d992;border-color:#774154}
.sc-judges dt{font-size:.71rem;line-height:1.4}.sc-judges dd{margin:0;font:700 .85rem/1.65 ui-monospace,monospace;white-space:nowrap;color:#4d2138}
.sc-judges li p,.sc-order .sc-tie{font-size:.87rem;line-height:1.55}
.sc-order .sc-tie{padding:11px 14px;border-top:1px solid #b68979;background:#f4e2d5}
@media(max-width:640px){.sc-judges{grid-template-columns:1fr}.sc-judges li{border-inline-end:0;border-bottom:1px dashed #a77b70}.sc-judges li:last-child{border-bottom:0}.sc-judges dd{font-size:.93rem}}
.sc-story{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:#9d6868;box-shadow:0 0 0 1px #9d6868}
.sc-story>div{padding:13px;background:#3d2331;color:#fff1cb;min-width:0}.sc-story p{font-size:.89rem}
.sc-story p b{font:700 .8rem/1.4 monospace;color:#ffd78f;margin-right:.28em}
.sc-line ol{list-style:none;display:flex;align-items:center;justify-content:center;gap:clamp(4px,1.6vw,10px);padding:12px 0 5px;margin:0}
.sc-line li{display:grid;place-items:center;min-width:0;width:clamp(28px,9vw,45px);aspect-ratio:1;border-radius:50%;border:2px solid #f4cc94;color:#fff0cd;font:bold clamp(1rem,4vw,1.35rem)/1 ui-monospace,monospace;font-variant-numeric:tabular-nums}
.sc-line li.sc-next{border:2px dashed #a0435a;color:#432136;background:#ffe6ab}
.sc-guide .sc-diagram-note{font-size:.83rem;color:#664152;margin-top:10px}
.sc-tally{background:#513042;color:#ffefd5;display:flex;align-items:center;justify-content:space-around;text-align:center;gap:7px;line-height:1.2;padding:12px 8px;margin:12px 0;font-size:.85rem}
.sc-tally b{color:#ffd28a;font-size:1.22rem}.sc-guide .sc-sources{background:#f4e3d7;color:#44233a;margin:14px 0 0;padding:16px;font-size:.89rem;border:1px solid #bd8d85}
.sc-guide .sc-sources p{color:inherit;font-size:inherit;max-width:none}.sc-sources a{display:flex;align-items:center;min-height:44px;color:#5c2849;text-decoration:underline;text-underline-offset:3px;overflow-wrap:anywhere}
@media(max-width:620px){.sc-mast{grid-template-columns:1fr}.sc-stage-art{max-height:155px;object-fit:cover}.sc-story{grid-template-columns:1fr}.sc-actions{display:block}.sc-actions dt{padding:11px 12px 1px;margin-top:6px}.sc-actions dd{padding:1px 12px 11px}}
"""
