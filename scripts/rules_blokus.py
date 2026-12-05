"""Original static placement figures for the Japanese BJV44 Blokus."""
PATH = "guides/rules/blokus/"
PRODUCT = "https://mattel.co.jp/toys/mattel_games/mattel_games-11132/"
RULES = "https://mattel.co.jp/wp-content/uploads/2022/07/Blokus.pdf"
OWN = ((0, 2), (1, 2), (1, 3))
CORNER = ((2, 1), (3, 1), (3, 0))
EDGE = ((2, 2), (3, 2), (3, 1))
OTHER = ((2, 2), (3, 2), (3, 1))
START = ((0, 0), (1, 0), (1, 1))


def contacts(piece, field):
    """Count edge and corner contacts in a diagram, excluding overlap."""
    assert not set(piece) & set(field)
    ds = [(abs(x - u), abs(y - v)) for x, y in piece for u, v in field]
    return sum(dx + dy == 1 for dx, dy in ds), ds.count((1, 1))


def plate():
    """Illustrative mosaic, not a depiction of retail components."""
    fragments = [
        ("#d8845c", ((1, 3), (2, 3), (3, 3), (3, 2), (3, 4))),
        ("#84b7a9", ((4, 1), (5, 1), (5, 2), (6, 2), (6, 3))),
        ("#dcc377", ((7, 3), (8, 3), (8, 4), (8, 5))),
        ("#698cbb", ((4, 5), (5, 5), (5, 4), (6, 4))),
    ]
    blocks = []
    for color, cells in fragments:
        for x, y in cells:
            blocks.append(f'<rect x="{x*35}" y="{y*35}" width="34" height="34" rx="3" fill="{color}" stroke="#1f2f35" stroke-width="1.4"/><path d="M{x*35+3} {y*35+5}v-2h26" stroke="#fff2ce" stroke-opacity=".56" stroke-width="1.8" fill="none"/>')
    return f'''<svg class="bk-mosaic" viewBox="0 0 450 254" role="img" aria-labelledby="bk-poster-title bk-poster-desc" xmlns="http://www.w3.org/2000/svg">
<title id="bk-poster-title">光が当たる石の区画</title><desc id="bk-poster-desc">色と形が隣り合う探索の面白さを描いた挿絵。実物の盤やピースの絵ではありません。</desc>
<defs><linearGradient id="bk-ink" x2="1" y2="1"><stop stop-color="#204754"/><stop offset="1" stop-color="#10262e"/></linearGradient>
<pattern id="bk-engrave" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M0 9L9 0" stroke="#f8cb8b" stroke-opacity=".07" stroke-width=".7"/></pattern>
<pattern id="bk-draft" width="35" height="35" patternUnits="userSpaceOnUse"><path d="M35 0H0V35" stroke="#abc1b4" stroke-opacity=".42" stroke-width="1.3" fill="none"/></pattern></defs>
<path d="M0 0h450v254H0z" fill="url(#bk-ink)"/><path d="M0 0h450v254H0z" fill="url(#bk-engrave)"/>
<g transform="translate(69 10) skewX(-9) rotate(4 173 110)"><path d="M0 0h350v231H0z" fill="#0c2026" stroke="#a2a181" stroke-width="1.4"/><path d="M0 0h350v231H0z" fill="url(#bk-draft)"/>{''.join(blocks)}
<circle cx="140" cy="70" r="7" fill="none" stroke="#e9d393" stroke-width="2"/><path d="M140 70l-27-38H69" stroke="#e9d393" stroke-width="1.2" fill="none"/></g>
<path d="M25 198h79m-66 10h42M373 26h51M382 33h33" stroke="#e6cc88" stroke-opacity=".54"/>
<text x="24" y="237" fill="#f3ddac" font-size="10" font-family="system-ui" letter-spacing="2">CORNER STUDY / 01</text></svg>'''


def diagram(i, placed, candidate, caption, detail, mark, other=False):
    x, y = mark
    tiles = "".join(f'<rect x="{6+c*36}" y="{6+r*36}" width="35" height="35" rx="4" fill="{tone}" stroke="{border}" stroke-width="1.4"/>' for cells,tone,border in [(placed,"#3b7d83","#28575c"),(candidate,"#d59b68" if other else "#70aaa8","#6d3d21" if other else "#275c62")] for c,r in cells)
    grid = " ".join(f'M6 {6+n*36}h144 M{6+n*36} 6v144' for n in range(5))
    mark_svg = f'<circle cx="{6+x*36}" cy="{6+y*36}" r="6" fill="#fbfbf1" stroke="#8b421d" stroke-width="3"/>' if i not in ("edge", "other") else f'<path d="M{6+x*36} {8+y*36}v32" stroke="{'#21644e' if other else '#843117'}" stroke-width="5" stroke-linecap="round"/>'
    return f'''<figure class="bk-diagram" data-placement="{i}"><svg viewBox="0 0 156 156" role="img" aria-label="{detail}" xmlns="http://www.w3.org/2000/svg"><path d="M6 6h144v144H6z" fill="#f6f3e7"/><path d="{grid}" fill="none" stroke="#b9b6a5" stroke-width="1"/>{tiles}{mark_svg}</svg><figcaption><strong>{caption}</strong><span>{detail}</span></figcaption></figure>'''


CSS = """
.bk{max-width:1080px;margin:18px auto 56px;padding:0 clamp(10px,3vw,30px);line-height:1.72;color:#19313a}.bk *{box-sizing:border-box}.bk :is(h1,h2,p,figure,ol){margin:0}.bk a{color:#255f66;text-underline-offset:.24em}.bk a:focus-visible{outline:3px solid #7c4528;outline-offset:3px}
.bk-cover{display:grid;grid-template-columns:minmax(0,1.03fr) minmax(0,.97fr);align-items:center;background:#142e38;color:#fff6e7;border:1px solid #345962;border-radius:8px 8px 2px 2px;overflow:hidden}.bk-cover>div{padding:clamp(16px,3.9vw,45px)}.bk h1{font-size:clamp(25px,5.1vw,44px);line-height:1.16;margin:7px 0 10px;letter-spacing:-.034em}.bk h1 span{white-space:nowrap}.bk-cover small{color:#efd3a1}.bk-cover p.bk-meta{margin-top:9px;color:#f1dbc1;font-size:.87rem}.bk-mosaic{display:block;width:100%;height:auto;min-width:0}
.bk nav{display:flex;gap:2px 18px;flex-wrap:wrap;border-bottom:1px solid #afafa2}.bk nav a,.bk footer a{display:inline-flex;min-height:44px;align-items:center;font-weight:720}.bk section{padding:16px 0 6px;margin:9px 0;scroll-margin-top:16px}.bk small{font-weight:700;letter-spacing:.07em}.bk h2{margin:1px 0 8px;font-size:clamp(20px,4vw,35px);line-height:1.32}.bk section small{color:#396164}
.bk-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:13px 0}.bk-diagram{display:grid;align-items:center;grid-template-columns:minmax(0,1fr);padding:10px 10px 8px;background:#ebe8da;border-top:3px solid #6c817a;min-width:0}.bk-diagram svg{display:block;width:100%;max-width:156px;margin:auto}.bk-diagram figcaption strong,.bk-diagram figcaption span{display:block}.bk-diagram figcaption span{font-size:.84rem}.bk-diagram[data-placement="edge"]{border-color:#995838}.bk-setup{display:grid;grid-template-columns:1fr minmax(130px,190px);align-items:center;gap:13px}.bk-setup .bk-diagram{padding:8px;max-width:190px}
.bk-scores{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0;padding:0;list-style:none}.bk-scores li{padding:9px 13px;background:#ecede2;border-left:3px solid #557c71}.bk-scores li:last-child{background:#dceae3;font-weight:750}.bk footer{border-top:1px solid #acb4ad;padding-top:12px;margin-top:16px;font-size:.88rem}.bk footer a{margin-right:14px}
@media(max-width:650px){.bk-cover{grid-template-columns:1fr}.bk-cover>div{padding-bottom:11px}.bk-mosaic{max-height:169px}.bk nav{gap:0 11px}.bk-grid{grid-template-columns:1fr;gap:7px}.bk-grid .bk-diagram{grid-template-columns:74px 1fr;gap:10px}.bk-setup{grid-template-columns:1fr}.bk-setup .bk-diagram{grid-template-columns:66px 1fr;max-width:none;gap:8px}}
"""


def render_blokus_rules(shell, u, asset):
    return shell("ブロックスの遊び方｜角・辺の違いと残りマスの数え方",
        "日本向け通常版BJV44のブロックス。最初の角、同じ色と別の色の置き方、2人・3人の違いと得点を図解。",
        f'''<article class="bk"><header class="bk-cover"><div><small>角をつなぐ陣取り / 通常版 BJV44</small>
<h1>ブロックスの<span>遊び方</span></h1><p>自分の色は<strong>角だけ</strong>をつなぐ。辺がふさがっても、斜めの一マスから先へ広がれます。</p><p class="bk-meta">2〜4人・約15〜20分・7歳以上</p></div>{plate()}</header>
<nav aria-label="このページの目次"><a href="#bk-start">準備</a><a href="#bk-example">角と辺</a><a href="#bk-score">終了と得点</a><a href="#bk-players">2人・3人</a></nav>
<section id="bk-start"><div class="bk-setup"><div><small>01 / 準備と最初の一手</small><h2>四隅から広げる</h2><p>4人なら一人一色。各色の21ピースを手元に置きます。先手を決めて時計回りに進み、自分の最初のピースは、20×20の盤の自分側の隅のマスを必ず覆います。</p></div>{diagram("start", (), START, "隅のマスを覆う", "図の左上が自分の開始マス。", (0,0))}</div></section>
<section id="bk-example"><small>02 / 一手の見分け方</small><h2>同じ色は角だけつなぐ</h2><p>手番ではピースを一つ置きます。2手目からは、置いてある自分の色のどれかと角で接し、同じ色の辺には接しない場所を探します。どの色のピースにも重ねられません。一度置いたピースは動かせません。</p>
<div class="bk-grid">{diagram("corner",OWN,CORNER,"置ける：同じ色の角","一点だけ斜めに触れています。",(2,2))}{diagram("edge",OWN,EDGE,"置けない：同じ色の辺","青緑同士が一辺を共有します。",(2,2))}{diagram("other",OWN,OTHER,"置ける：別の色の辺","別の色と辺で接してもOK。",(2,2),other=True)}</div>
<p>図は盤の一部を切り出した説明用です。最後の図では、茶色が自分の別のピースと角でつながっていることが前提です（接続先は図の外）。</p>
<p>大きなピースで外へ伸ばすと先に場所を取りやすく、小さいピースを残すと狭い隙間に対応できます。</p></section>
<section id="bk-score"><small>03 / 終了と得点</small><h2>数えるのは、残ったマス</h2><p>置ける場所がなくなった人はその時点で終了。全員が置けなくなったら、手元に残ったピースのマス数を合計します。少ない人が勝ちです。</p>
<ul class="bk-scores" aria-label="残りマスの数え方"><li>青緑：3 ＋ 4 ＝ 7マス</li><li>茶：2 ＋ 3 ＝ 5マス → 勝ち</li></ul>
<p>応用の得点では残り1マスにつき−1点。すべて置いた色は＋15点で、最後が1マスのピースならさらに＋5点です。</p></section>
<section id="bk-players"><small>04 / 人数別</small><h2>2人なら一人で対角の2色</h2><p><strong>2人：</strong>一人2色で、向かい合う二つの角から開始します。4色を時計回りに進め、最後に担当2色の得点を合計します。同じ人が持つ2色も別の色として置きます。</p>
<p><strong>3人：</strong>一人一色。4色目は3人が順番に担当し、その色は最終得点に入れません。</p></section>
<footer><p>マテルの日本向け通常版BJV44を対象とした解説です。別製品の『ブロックス デュオ』ではありません。イラストと局面図は編集部による説明用の図です。</p><a href="{u('games/blokus/')}">ブロックスの作品情報</a><a href="{PRODUCT}">マテルの製品情報</a><a href="{RULES}">日本語の公式説明書</a></footer></article>''', PATH, extra=f"<style>{CSS}</style>")
