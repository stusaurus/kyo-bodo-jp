"""Original editorial city-grid diagrams for the standard Japanese Mattel BJV44."""
PATH = "guides/rules/blokus/"
JP = "https://mattel.co.jp/toys/mattel_games/mattel_games-11132/"
PDF = "https://mattel.co.jp/wp-content/uploads/2022/07/Blokus.pdf"

ART = """<svg viewBox="0 0 460 300" width="460" height="300" class="bk-night-grid" aria-hidden="true" focusable="false">
<defs><pattern id="bk-grid" width="27" height="27" patternUnits="userSpaceOnUse"><path d="M27 0H0V27" fill="none" stroke="#547067" stroke-opacity=".58"/></pattern><linearGradient id="bk-brass" x2="1" y2="1"><stop stop-color="#ffd79c"/><stop offset="1" stop-color="#ba7451"/></linearGradient></defs>
<path d="M54 49h328v189H54z" fill="#153e36" stroke="#88aa8f" stroke-width="1"/><path d="M54 49h328v189H54z" fill="url(#bk-grid)"/>
<path d="M55 76h326m-299-27v189m81-189v189m81-189v189m81-189v189m-271-81h328" fill="none" stroke="#6f927e" opacity=".68"/>
<path d="M55 184h54v27h27v27H55z" fill="#9eac8d" stroke="#e4d198" stroke-width="2"/>
<path d="M135 156h27v-27h54v27h-27v28h-54z" fill="url(#bk-brass)" stroke="#ffd59b" stroke-width="2"/>
<path d="M190 103h26V76h54V50h27v53h-54v25h-53z" fill="#7aa3a0" stroke="#d1ddc8" stroke-width="2"/>
<path d="M135 185 162 157 190 130" stroke="#ffdfac" stroke-width="1.5" fill="none" stroke-dasharray="3 4"/>
<circle cx="135" cy="184" r="6" fill="#fff0b8"/><circle cx="190" cy="129" r="5" fill="#fff0b8"/>
<path d="M378 70v-23h25m-50 211h30v-24M37 84V53h16m9 199H36v-22" stroke="#b78d65" fill="none"/>
<path d="M107 264h190" stroke="#709685"/><text x="115" y="282" fill="#d6af7c" font-family="monospace" font-size="13" letter-spacing="2">CORNER STUDY / BJV44</text>
</svg>"""


def diagram(mode):
    """Two editable-looking grids are deliberately static explanatory illustrations."""
    places = {
        "corner": ((54, 52), (84, 82), "同じ色の二片が、右下の一点でだけ接している。"),
        "side": ((54, 52), (84, 52), "同じ色の二片が、縦の辺で接している。"),
        "other": ((54, 52), (84, 52), "色と斜線の異なる二片が、縦の辺で接している。"),
    }
    (x1, y1), (x2, y2), desc = places[mode]
    mark = '<circle cx="84" cy="82" r="6" fill="#ffeba9" stroke="#1b342b" stroke-width="2"/>' if mode == "corner" else '<path d="M84 54v26" stroke="#f8df96" stroke-width="4" stroke-dasharray="3 3"/>'
    stripe = '<path d="M91 72l16-16m-11 22 14-14" stroke="#173429" stroke-width="2"/>' if mode == "other" else ""
    return f"""<svg viewBox="0 0 144 122" width="144" height="122" role="img" aria-label="{desc}" class="bk-paper-grid">
<path d="M24 22h90v90H24z" fill="#fff9e7" stroke="#826747"/>
<path d="M54 22v90m30-90v90M24 52h90M24 82h90" fill="none" stroke="#b6a484"/>
<rect x="{x1}" y="{y1}" width="30" height="30" fill="#ae6046" stroke="#743c2c"/>
<rect x="{x2}" y="{y2}" width="30" height="30" fill="{'#80a993' if mode == 'other' else '#ae6046'}" stroke="#60463a"/>{stripe}{mark}</svg>"""


CSS = """
.bk-guide{--ink:#253b32;--night:#173a32;--brass:#c49460;max-width:1040px;margin:14px auto 56px;padding:0 clamp(11px,3vw,26px);color:var(--ink);line-height:1.68}
.bk-guide *{box-sizing:border-box}.bk-guide :is(h1,h2,h3,p,figure,dl,dd){margin:0}.bk-guide a{color:#345d47;text-underline-offset:.19em}.bk-guide a:focus-visible{outline:3px solid #994f37;outline-offset:3px}
.bk-cover{background:var(--night);color:#fff1cf;border:1px solid #527565;display:grid;grid-template-columns:1fr 1fr;align-items:center;border-bottom:6px solid #b48463}
.bk-mast{padding:clamp(16px,4vw,41px)}.bk-kicker{font-size:.8rem;letter-spacing:.11em;font-weight:790;color:#694630}.bk-cover .bk-kicker{color:#e8c18e}
.bk-cover h1{font-size:clamp(30px,6vw,58px);line-height:1.12;margin:5px 0 10px}.bk-facts{font-weight:740;margin-top:9px!important;color:#f4d59d;display:flex;gap:3px 12px;flex-wrap:wrap}.bk-facts span{white-space:nowrap}.bk-night-grid{width:100%;height:auto;display:block}
.bk-index{display:flex;gap:0 17px;flex-wrap:wrap;border-bottom:1px solid #ad8f6a}.bk-guide :is(.bk-index a,.bk-return){display:inline-flex;align-items:center;min-height:44px;font-weight:750}
.bk-guide section{margin-top:23px;scroll-margin-top:96px}.bk-guide h2{font-size:clamp(22px,4vw,34px);line-height:1.25;margin:5px 0 9px}
.bk-guide li+li{margin-top:6px}.bk-lab{background:#f8eed8;border:1px solid #b99d75;border-top:4px solid #557c68;padding:clamp(12px,3vw,22px)}
.bk-studies{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:11px;margin-top:12px!important}.bk-figure{min-width:0;background:#fff8ea;border-left:3px solid #7b8c6c;padding:7px 8px 10px}
.bk-figure:nth-child(2){border-left-color:#945540}.bk-paper-grid{display:block;width:100%;max-height:130px}.bk-figure p{font-size:.9rem}.bk-figure h3{font-size:1rem}.bk-notice{font-size:.87rem;margin-top:8px!important;color:#574a3b}
.bk-variants{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:9px!important}.bk-variants div{background:#f5efdc;border-top:3px solid #a57b58;padding:9px}.bk-variants dt{font-weight:800}.bk-footer{border-top:1px solid #a68863;margin-top:24px}
@media(max-width:640px){.bk-cover,.bk-variants{grid-template-columns:minmax(0,1fr)}.bk-mast{padding-bottom:0}.bk-night-grid{height:156px}.bk-studies{grid-template-columns:1fr}.bk-figure{display:grid;grid-template-columns:94px minmax(0,1fr);align-items:center;gap:5px}.bk-paper-grid{height:92px;width:94px}}
"""


def render_blokus_rules(shell, u, asset):
    fig = "".join(f'<div class="bk-figure">{diagram(mode)}<div><h3>{title}</h3><p>{detail}</p></div></div>' for mode, title, detail in [
        ("corner", "A｜同色・角だけ：置ける", "接しているのは一点だけ。次に広げる足がかりになります。"),
        ("side", "B｜同色・辺：置けない", "別の角でつながっていても、同じ色と辺を共有する場所には置けません。"),
        ("other", "C｜別色・辺：接してよい", "別の色の辺は障害ではありません。ただし、置くには自分の同色の角との接続が別途必要です。"),
    ])
    text = f"""
<article class="bk-guide" aria-labelledby="bk-title">
<header class="bk-cover"><div class="bk-mast"><span class="bk-kicker">角の地図帳 ／ マテル通常版 BJV44</span><h1 id="bk-title">ブロックスの遊び方</h1>
<p>辺ではふさがって見える場所にも、角をつなぐと新しい道が伸びる。</p><p class="bk-facts"><span>2〜4人</span><span>15〜20分程度</span><span>7歳以上</span></p></div>{ART}</header>
<nav class="bk-index" aria-label="このガイドの目次"><a href="#bk-setup">最初の一手</a><a href="#bk-corners">角と辺の図解</a><a href="#bk-score">勝敗</a><a href="#bk-counts">2・3人用</a></nav>
<section id="bk-setup"><span class="bk-kicker">01 ／ 四隅から始める</span><h2>まず、自分の隅の1マスをうめる</h2>
<p>4人なら1人1色。20×20の空の盤と、各色21個のピースを用意します。先手を決めて右回りに進めます。各自の最初の1個は、自分の隅のマスを覆うように置きます。隅のすぐ横に置くだけでは始められません。</p></section>
<section id="bk-corners" class="bk-lab"><span class="bk-kicker">02 ／ 都市図面を拡大</span><h2>同じ色は、角をつなぎ、辺を離す</h2>
<p>次からは手番に1個ずつ。すでにある同じ色のピースの角に接し、同じ色のどのピースとも辺で接しない場所に置きます。すでにあるマスには重ねられず、置いたピースは動かしません。</p>
<figure class="bk-studies">{fig}</figure><p class="bk-notice">説明用に縮めたオリジナルの図です。別色は斜線でも示しています。製品の盤面・ピースの写真ではありません。</p>
<a class="bk-return" href="{u('scenes/two-player/')}#experience-blokus">2人で遊ぶときの候補を見る</a></section>
<section id="bk-score"><span class="bk-kicker">03 ／ 数えるのは残ったマス</span><h2>置けない色が増えると、終盤が近い</h2>
<p>その色が置ける場所をなくしたら、その色は終了。全員が置けなくなったら、残ったピースの個数ではなく<strong>マスの合計</strong>を比べます。5マスと4マスの2個が残れば9マス。最も少ない人が勝ちです。</p>
<p style="margin-top:8px">複数回の発展採点では、残り1マスにつき−1点、全部出し切れば＋15点。全部出し切り、最後の1個が1マスならさらに＋5点です。通常の数え方と混ぜず、始める前にそろえます。</p></section>
<section id="bk-counts"><span class="bk-kicker">04 ／ 人数で変わる四色の担当</span><h2>2人でも、使う色は4色</h2>
<dl class="bk-variants"><div><dt>4人｜1人1色</dt><dd>右回りに色ごとの1手を進める基本形です。</dd></div>
<div><dt>2人｜1人2色</dt><dd>対角の2隅を担当し、4色の順番で交互に置きます。終了時に自分の2色を合計。自分が担当する2色でも、角・辺の判定は色ごとです。</dd></div>
<div><dt>3人｜余った色は共有</dt><dd>4番目の色も盤に出し、1周ごとに担当者を交替します。共有色は誰の得点にも加えません。</dd></div></dl></section>
<footer class="bk-footer"><a class="bk-return" href="{u('games/blokus/')}">ブロックスの商品情報に戻る</a><p>対象はBJV44。デュオ、トライゴン、シャッフルではありません。出典：<a href="{JP}">マテル日本の製品ページ</a>、<a href="{PDF}">BJV44 日本語公式説明書</a></p></footer>
</article>
"""
    return shell("ブロックスの遊び方｜角と辺・人数別ルールを図解", "マテルのブロックス通常版BJV44。四隅からの初手、角・辺の置き方、残りマスの勝敗と2〜4人での色の担当を静的図解で紹介。", text, PATH, extra=f"<style>{CSS}</style>")
