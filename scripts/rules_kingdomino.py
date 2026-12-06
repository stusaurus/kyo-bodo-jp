"""Static topographic atlas and original rule diagrams; normal Japanese base game."""
PATH = "guides/rules/kingdomino/"
JP = "https://tendaysgames.shop-pro.jp/?pid=128960191"
RULES = "https://blueorangegames.eu/wp-content/uploads/2023/04/Kingdomino-Rules-EN.pdf"

MAP = """<svg viewBox="0 0 560 370" role="img" aria-labelledby="kd-map-title"><title id="kd-map-title">森と湖と麦畑を見下ろす、架空の王国の地形図</title>
<defs><pattern id="kd-grain" width="11" height="9" patternUnits="userSpaceOnUse"><path d="M2 2h2m3 5h1" stroke="#f7f2c9" stroke-opacity=".23"/></pattern>
<pattern id="kd-fields" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(24)"><path d="M0 0v12m5-12v12" stroke="#b87b44" stroke-opacity=".52"/></pattern>
<radialGradient id="kd-lake"><stop stop-color="#82aba9"/><stop offset="1" stop-color="#466d77"/></radialGradient>
<g id="kd-pine"><path d="M0-8l-5 8h2l-4 5H7L3 0h2z" fill="#284c3b"/><path d="M0 3v5" stroke="#644b35"/></g></defs>
<path d="M0 0h560v370H0z" fill="#e4d5a9"/>
<path d="M0 0h245l14 43-16 40-37 9-27 48-57 32-68-21L0 164zM0 247l118-58 67 11 26 43-22 79-35 48H0z" fill="#729075"/>
<path d="M270 0h290v131l-83 31-65-18-60-56-49-22z" fill="#b6ab98"/>
<path d="M148 205l63-32 82-27 73 10 70 52 32 56-43 54-57-11-46-61-48-5-58 40-51-6z" fill="url(#kd-lake)" stroke="#f0e5b6" stroke-width="8"/>
<path d="M379 158l49-39 81 26 51 57v168H400l49-49 26-54-38-59z" fill="#c89e66"/>
<path d="M388 159l40-35 82 26 50 56v164H407l48-47 25-54-39-62z" fill="url(#kd-fields)"/>
<g fill="none" stroke="#666b53" stroke-opacity=".48"><path d="M270 12q57 26 79 65t96 46 115-21M282 12q44 14 64 46t75 54 139-25M300 8q34 14 56 45t87 48 117-27M328 7q15 16 34 34t82 44 116-23M355 6q21 32 69 46t136-7M0 310q55-39 111-37t95 38M0 329q58-30 106-37t76 35M0 345q65-34 103-33t63 21"/><path d="M0 28q67 25 122 8t100 2M0 44q76 29 137 7t74 0M5 59q73 29 142 5t55-1M0 79q87 21 148-6t46 4"/></g>
<path d="M155 224q34-20 86-34t97-13q31 4 51 26m-205 35q35-10 64-28t75-18m17 41q29 3 50 28t24 23m-29-74q39 24 50 64" fill="none" stroke="#c3d8cb" stroke-opacity=".65" stroke-width="1.8"/>
<path d="M17 169q117 10 176-43t129-19l111 14M323 106q-23 24-46 27t-69 10" fill="none" stroke="#fbefc9" stroke-width="8" stroke-linecap="round"/>
<path d="M17 169q117 10 176-43t129-19l111 14M323 106q-23 24-46 27t-69 10" fill="none" stroke="#a77a4a" stroke-width="2.4" stroke-dasharray="5 5"/>
<g>{TREES}</g>
<path d="M206 163v-31h12v7h8v-17h16v17h8v-7h12v31z" fill="#f9e9bb" stroke="#553e32" stroke-width="2.6"/><path d="M229 163v-13q5-6 11 0v13" fill="#795545"/>
<path d="M0 0h560v370H0z" fill="url(#kd-grain)"/>
<g transform="translate(519 321)" fill="none" stroke="#695741"><circle r="22"/><path d="M0-26l6 26-6 26-6-26zM-26 0l26-6 26 6-26 6z"/><path fill="#735243" d="M0-26l6 26H0z"/></g>
</svg>""".replace("{TREES}", "".join(f'<use href="#kd-pine" x="{x}" y="{y}"/>' for x,y in ((28,70),(47,82),(64,71),(86,94),(108,89),(130,107),(153,94),(174,107),(185,83),(166,60),(108,119),(57,116),(24,112),(39,257),(66,245),(74,260),(90,250),(111,231),(125,247),(144,236),(160,253))))
STYLE = """
.kd{max-width:1120px;padding:0 clamp(12px,3vw,28px) 40px;margin:auto;color:#263e34;line-height:1.72;color-scheme:light}.kd *{box-sizing:border-box}.kd :is(h1,h2,h3,p,figure){margin:0}.kd a{color:#244d3d;text-underline-offset:.2em}.kd a:focus-visible{outline:3px solid #a95733;outline-offset:2px}
.kd-hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.24fr);background:#e9dfc2;border:1px solid #857d5f;border-radius:5px;overflow:hidden;align-items:center}.kd h1{font-family:Georgia,"Yu Mincho",serif;font-size:clamp(29px,4.2vw,57px);line-height:1.2;letter-spacing:-.035em;margin:7px 0 12px}.kd h1 span{display:inline-block}.kd h2{font-family:Georgia,"Yu Mincho",serif;font-size:clamp(22px,3vw,35px);line-height:1.3;margin:4px 0 10px}.kd-hero div{padding:clamp(15px,3vw,32px)}.kd-hero svg{display:block;width:100%;height:auto}.kd-hero figcaption{background:#2d493d;color:#f5eed9;padding:7px 12px;font-size:.85rem}.kd-kicker,.kd-q{font-size:.8rem;letter-spacing:.11em;font-weight:785;color:#695039}.kd nav{display:flex;flex-wrap:wrap;gap:0 14px;border-bottom:2px solid #9b8866}.kd nav a,.kd footer a{display:inline-flex;align-items:center;min-height:44px;font-weight:750}.kd section{padding:22px 2px;border-bottom:1px solid #b7a98a;scroll-margin-top:88px}.kd p+p{margin-top:8px}.kd .split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:12px}.kd .tile{background:#efe8d5;border:1px solid #b5a484;border-radius:5px;padding:12px;min-width:0}.kd .tile svg{width:100%;height:auto;max-height:135px;display:block}.kd .tile figcaption{font-size:.89rem}.kd .kd-border{max-width:490px;margin-top:11px}.kd .kd-border svg{max-height:190px}.kd .line{display:flex;gap:6px;flex-wrap:wrap;align-items:center;padding:9px 0}.kd .line span{display:inline-flex;min-height:33px;align-items:center;padding:0 9px;border:1px solid #96876e;border-radius:3px;background:#f6ebcf;font-weight:700}.kd .line span:nth-child(2){background:#e4e6ce}.kd .ledger{font-variant-numeric:tabular-nums;width:100%;max-width:525px;border-collapse:collapse;margin:13px 0}.kd .ledger :is(th,td){text-align:left;border-bottom:1px solid #b5a484;padding:6px 12px}.kd .ledger tfoot{font-weight:800;background:#dfe6cb}.kd footer{padding-top:14px}.kd footer a{margin-right:13px}
.kd .kd-score-map{display:grid;grid-template-columns:minmax(0,260px) minmax(0,245px);align-items:center;gap:14px;margin:14px 0}.kd-score-map svg{display:block;width:100%;height:auto}.kd-score-map figcaption{font-size:.92rem}.kd .ledger caption{text-align:left;font-weight:700}
@media(max-width:480px){.kd .kd-score-map{grid-template-columns:minmax(0,1fr);gap:6px}.kd-score-map svg{max-width:260px}}
@media(max-width:650px){.kd-hero{grid-template-columns:1fr}.kd .tile{padding:8px}.kd .tile figcaption{font-size:.82rem}}
"""

def pair(ok):
    ink, mark = ("#31543a","○ 置ける") if ok else ("#773d30","× 置けない")
    touch = "森" if ok else "湖"
    hue = "#b9cdae" if ok else "#a9cdd0"
    return f"""<figure class="tile"><svg viewBox="0 0 208 104" role="img" aria-label="既存の森に{touch}が接する。{mark}"><path d="M8 17h85v57H8z" fill="#c7d5b5" stroke="#36534d" stroke-width="3"/><path d="M94 17h106v57H94z" fill="{hue}" stroke="{ink}" stroke-width="3"/><path d="M146 18v55" stroke="#55644c" stroke-dasharray="3 3"/><path d="M147 20h50v51h-50z" fill="#e9cf96"/><g fill="#202e27" text-anchor="middle" dominant-baseline="central" font-size="19" font-weight="700"><text x="53" y="46">森</text><text x="121" y="46">{touch}</text><text x="171" y="46">畑</text></g><path d="M88 81h11" stroke="{ink}" stroke-width="4"/></svg><figcaption><strong>{mark}</strong>：{touch}が既存の森の辺に接する。</figcaption></figure>"""

def border_map():
    cells = "".join(f'<rect x="{25+x*26}" y="{15+y*26}" width="26" height="26"/>' for y in range(5) for x in range(5))
    return f"""<figure class="tile kd-border"><svg viewBox="0 0 315 165" role="img" aria-label="5×5の枠ですでに左端を使っていると、右側にはみ出るタイルは置けない">
    <g fill="#e7e0c9" stroke="#718177">{cells}</g>
    <rect x="26" y="68" width="24" height="24" fill="#8ca77e"/><rect x="52" y="68" width="24" height="24" fill="#8ca77e"/>
    <rect x="78" y="68" width="24" height="24" fill="#eee2ae"/><rect x="104" y="68" width="24" height="24" fill="#b2c9c0"/><rect x="130" y="68" width="24" height="24" fill="#b2c9c0"/>
    <path d="M25 15h130v130H25z" fill="none" stroke="#365745" stroke-width="2"/><rect x="156" y="68" width="52" height="24" fill="#e1b1a0" stroke="#9b492e" stroke-dasharray="4 3"/>
    <path d="M224 72l14 15m0-15-14 15" stroke="#9b492e" stroke-width="3" stroke-linecap="round"/><text x="247" y="87" fill="#713a2e" font-size="16" font-weight="700">はみ出す</text></svg><figcaption>すでに幅が5マスある場合。右に足すと、枠を動かしても5マスに収まりません。</figcaption></figure>"""

SCORE_MAP = """<figure class="kd-score-map">
<svg viewBox="0 0 244 187" role="img" aria-labelledby="kd-score-map-title kd-score-map-desc">
<title id="kd-score-map-title">城の周りの、つながっていない二つの森</title><desc id="kd-score-map-desc">北の森は3マスと王冠1、南の森は2マスで王冠なし。湖は2マスと王冠1。草原にも王冠はない。</desc>
<defs>
<pattern id="kd-score-wood" width="16" height="18" patternUnits="userSpaceOnUse"><path d="M0 0h16v18H0z" fill="#a6be9d"/><path d="M2 12l4-7 4 7m1 3 2-4 2 4" fill="none" stroke="#497355" stroke-width="1.1"/></pattern>
<pattern id="kd-score-water" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M0 0h18v18H0z" fill="#b1cacc"/><path d="M1 6q4-3 8 0t8 0M1 13q4-3 8 0t8 0" fill="none" stroke="#537f88" stroke-width="1.1"/></pattern>
<pattern id="kd-score-grass" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M0 0h12v12H0z" fill="#e1ca8a"/><path d="M3 9l3-5m2 6 2-3" stroke="#886635"/></pattern>
<g id="kd-score-crown"><circle r="14" fill="#fff2c8" stroke="#714b26" stroke-width="1.5"/><path d="M-9-5l5 4 4-6 4 6 5-4-2 11H-7z" fill="#ba7536" stroke="#714b26"/><path d="M-7 8H7" stroke="#714b26" stroke-width="1.5"/></g></defs>
<path d="M7 7h230v173H7z" fill="#ede5ce" stroke="#9c8b6d"/>
<g stroke-width="2.8" stroke-linejoin="round">
<path data-region="north" d="M14 14h108v54H68v54H14z" fill="url(#kd-score-wood)" stroke="#355b42"/>
<path data-region="south" d="M68 122h108v54H68z" fill="url(#kd-score-wood)" stroke="#355b42"/>
<path data-region="lake" d="M122 68h108v54H122z" fill="url(#kd-score-water)" stroke="#3c6673"/>
<path data-region="meadow" d="M14 122h54v54H14z" fill="url(#kd-score-grass)" stroke="#816432"/></g>
<path d="M68 15v52M15 68h52m55 56v51m54-105v50" fill="none" stroke="#35514a" stroke-opacity=".62"/>
<rect x="69.5" y="69.5" width="51" height="51" fill="#f7e5b9"/><path d="M81 109V89h7v5h4V84h7v10h4v-5h7v20zm12 0v-8h5v8" fill="#8a593b" fill-rule="evenodd"/>
<use href="#kd-score-crown" x="95" y="41"/><use href="#kd-score-crown" x="203" y="95"/>
<g text-anchor="middle" font-weight="800" font-size="13" fill="#203e2d" stroke="#f8f4e4" stroke-width="3" paint-order="stroke fill">
<text x="41" y="47">北の森</text><text x="122" y="154">南の森</text><text x="149" y="101" fill="#274a56">湖</text><text x="41" y="154" fill="#614727">草原</text></g></svg>
<figcaption>北と南の森は同じ地形でも、城を挟んでいるので別々に数えます。王冠のない南の森と草原は0点。下の表で見比べてみましょう。</figcaption></figure>"""

def render_kingdomino_rules(shell,u,asset):
    return shell("キングドミノの遊び方｜5×5の王国・置き方と得点",
        "キングドミノの基本ルール。取る順番、5×5に地形タイルを置く条件、王冠とマスの数え方をオリジナルの地形図で解説。",
        f"""<article class="kd"><header class="kd-hero"><div><p class="kd-kicker">王国づくりの地形帳 ｜ 基本版</p>
<h1><span>キングドミノ</span><span>の遊び方</span></h1><p>王冠の多いタイルを今取るか、次の手で先に選べる場所を取るか。<strong>5×5に収まる王国</strong>を作り、合計点を競います。</p></div><figure>{MAP}<figcaption>このページの地形画は架空の王国。実物タイルや箱の絵ではありません。</figcaption></figure></header>
<nav aria-label="ページ内目次"><a href="#kd-set">準備</a><a href="#kd-turn">手番と置き方</a><a href="#kd-score">得点と勝敗</a></nav>
<section id="kd-set"><p class="kd-q">01 / 選ぶ前に</p><h2>城を置き、数字の小さい順に一列</h2><p>各自、開始タイルの上に城を置きます。4人の基本なら各自の王コマを1個ずつ使い、地形タイル48枚を混ぜます。</p><p>最初の4枚は裏の数字が小さい順に並べてから表へ。最初だけ王コマを無作為に引き、引いたコマを空いているタイルへ。全員分を置いたら、隣に同じ手順で次の列を作ります。</p><p>2人戦の基本は24枚と各自2コマ。原版の3人戦は36枚・各列3枚。日本語版の発売元は米国版の3人戦とは異なると案内しています。</p></section>
<section id="kd-turn"><p class="kd-q">02 / 1手の順番</p><h2>前に取ったものを置いてから、次を選ぶ</h2><p>前の列の数字が小さいタイルに王コマを置いた人から進みます。自分のタイルを王国に加え、そのコマを次の列で空いているタイルへ移します。</p><div class="line" aria-label="手番の順序"><span>1 前の列から取る</span><span>2 王国に置く</span><span>3 次の列にコマ</span></div>
<p>城の上下左右にはどの地形でも置けます。ほかの場所では、<strong>少なくとも1辺</strong>で既存の同じ地形につなぎます。斜めだけはつながりません。タイルは2マス一組で、両方が既存マスと重ならず、城を含む王国全体が5×5の範囲に収まる必要があります。どこにも合法に置けなければ、そのタイルだけを捨てます。</p><div class="split">{pair(True)}{pair(False)}</div>{border_map()}<p>図は右のタイルをこの向きで置いたときの例です。次に欲しい地形があっても、大きい数字を選ぶと次の手番は後ろになります。</p></section>
<section id="kd-score"><p class="kd-q">03 / 得点帳</p><h2>つながる地形ごとに、広さ × 王冠</h2><p>最後の列を置き終えたら、上下左右でつながる同じ地形を一つの領地として数えます。同じ森でも離れていれば別々で、城をまたいでつながりません。</p>
{SCORE_MAP}<table class="ledger"><caption>上の地形図の得点</caption><thead><tr><th scope="col">領地</th><th scope="col">マス</th><th scope="col">王冠</th><th scope="col">点</th></tr></thead><tbody><tr><th scope="row">北の森</th><td>3</td><td>1</td><td>3</td></tr><tr><th scope="row">南の森</th><td>2</td><td>0</td><td>0</td></tr><tr><th scope="row">湖</th><td>2</td><td>1</td><td>2</td></tr><tr><th scope="row">草原</th><td>1</td><td>0</td><td>0</td></tr></tbody><tfoot><tr><th scope="row" colspan="3">合計</th><td>5</td></tr></tfoot></table>
<p>合計点の最も高い人が勝ち。同点なら一つの領地が最も広い人、まだ同点なら王冠の総数が最も多い人。同じなら勝利を分けます。</p></section>
<footer><p>通常のキングドミノが対象。オリジンズや拡張、7×7の追加ルールは含めていません。</p><a href="{u('games/kingdomino/')}">作品ページへ戻る</a><a href="{JP}">日本語版の案内</a><a href="{RULES}">原版の基本ルール（英語）</a></footer></article>""",PATH,extra=f"<style>{STYLE}</style>")
