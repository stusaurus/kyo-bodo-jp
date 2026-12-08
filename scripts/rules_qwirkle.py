"""Standard Qwirkle rules, with original ceramic reliefs as an editorial analogy."""
PATH = "guides/rules/qwirkle/"
JP = "https://www.mobius-games.co.jp/others/Qwirkle.html"
RULES = "https://www.mindware.orientaltrading.com/pdf/instructions/32016.pdf#page=1"
PRODUCT = "https://www.mindware.orientaltrading.com/qwirkle-tile-matching-game-award-winning-strategy-game-for-family-game-night-a2-32016.fltr"
PALETTE = {"blue": "#213e64", "brick": "#9b3d37", "ochre": "#815506"}
MARKS = {
    "ring": '<circle cx="0" cy="0" r="11" fill="none" stroke="#fff7df" stroke-width="4"/>',
    "leaf": '<path d="M-13 10Q-14-12 13-13C11 4 4 12-13 10Z" fill="#fff7df"/><path d="M-10 7 7-7" stroke="#8b7761" stroke-width="1.5"/>',
    "arch": '<path d="M-13 11v-6a13 13 0 0 1 26 0v6h-5v-6a8 8 0 0 0-16 0v6z" fill="#fff7df"/>',
}
# The red leaf at (-1,-1) connects the existing rows before the move:
# by color to its right and by shape down. The new arch completes two lines.
EXAMPLE = (
    (-2, 0, "blue", "ring"), (-1, 0, "blue", "leaf"),
    (-1, -1, "brick", "leaf"), (0, -1, "brick", "arch"),
    (0, -2, "ochre", "arch"), (0, 0, "blue", "arch"),
)


def example_tiles():
    items = []
    for x, y, color, shape in EXAMPLE:
        new = x == y == 0
        rim = '#d58b4e' if new else '#e0c9a9'
        items.append(
            f'<g data-qw-shape="{shape}" data-qw-color="{color}" data-qw-new="{str(new).lower()}" transform="translate({112+56*x} {112+54*y})">'
            '<rect x="4" y="4" width="44" height="44" rx="7" fill="#251d26" opacity=".18"/>'
            f'<rect x="2" y="2" width="44" height="44" rx="7" fill="{PALETTE[color]}" stroke="{rim}" stroke-width="{4 if new else 2}"/>'
            f'<g transform="translate(24 24)">{MARKS[shape]}</g></g>'
        )
    return "".join(items)


def render_qwirkle_rules(shell, u, asset):
    return shell(
        "クワークルの遊び方｜青い一枚で、縦も横も得点",
        "クワークル通常版の準備、色・形をそろえる置き方、交差する一手の数え方、6枚のボーナス、終了を独自図解で紹介。",
        f"""
<style>
.qw-book{{max-width:71rem;margin:auto;color:#30251e;background:#faf5e9;border:1px solid #d6c3a5;overflow:hidden}}
.qw-book a{{color:#803729;text-decoration:underline;text-underline-offset:.24em}}
.qw-book a:focus-visible{{outline:3px solid #87502f;outline-offset:2px}}
.qw-cover{{display:grid;grid-template-columns:minmax(16rem,.89fr) minmax(0,1.11fr);background:#292128;color:#fff3df}}
.qw-intro{{padding:clamp(1.08rem,4vw,3rem);display:flex;flex-direction:column;justify-content:center;min-width:0}}
.qw-kicker{{display:flex;gap:.65rem;align-items:center;color:#edbc85;font-weight:750;font-size:.82rem;letter-spacing:.11em}}
.qw-kicker::before{{content:"";width:17px;height:17px;border:2px solid #d89e66;border-radius:4px;box-shadow:inset 0 0 0 3px #292128,inset 0 0 0 5px #b5744f;flex:none}}
.qw-intro h1{{margin:.44rem 0 .68rem;font:bold clamp(1.65rem,5vw,3.55rem)/1.08 "Hiragino Mincho ProN","Yu Mincho",serif;overflow-wrap:anywhere}}
.qw-intro h1 small{{display:block;font:750 clamp(.86rem,2vw,1.33rem)/1.34 system-ui,sans-serif;color:#ffd3a2;margin:.59rem 0 .19rem}}
.qw-intro p{{margin:.38rem 0;font-size:clamp(.88rem,1.6vw,1.08rem);line-height:1.74}}
.qw-facts{{display:flex;flex-wrap:wrap;gap:.25rem .9rem;color:#ffe2bd;padding:.5rem 0 .03rem;border-top:1px solid #795f69}}
.qw-hero{{margin:0;background:#3f2423;display:grid;align-content:end}}
.qw-hero img{{display:block;width:100%;aspect-ratio:1.5;object-fit:cover;object-position:55% 52%;height:auto}}
.qw-hero figcaption{{font-size:.78rem;line-height:1.52;padding:.55rem .78rem;color:#fff0da}}
.qw-nav{{padding:.15rem clamp(.8rem,4vw,2.2rem);display:flex;flex-wrap:wrap;gap:0 .9rem;background:#f1e1c9;border-bottom:1px solid #d9c19f}}
.qw-book .qw-nav a,.qw-links a{{display:inline-flex;min-height:44px;align-items:center}}
.qw-flow{{max-width:55rem;margin:auto;padding:clamp(.85rem,3.5vw,2.4rem)}}
.qw-flow section{{scroll-margin-top:6.1rem;border-bottom:1px solid #d9c4a7;padding:.34rem 0 1rem;margin:0 0 1rem}}
.qw-flow h2{{font-size:clamp(1.25rem,3.7vw,2.1rem);line-height:1.4;margin:.26rem 0 .63rem;color:#422d33}}
.qw-flow p,.qw-flow li{{line-height:1.78;margin:.36rem 0}}
.qw-flow ol{{padding-left:1.28rem}}
.qw-check{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.64rem;margin:.85rem 0}}
.qw-check div{{background:#fffaf1;border-top:3px solid #a46a4a;padding:.67rem;color:#422b27}}
.qw-check strong{{display:block;color:#66372e;line-height:1.47}}
.qw-example{{background:#e9d6b7;border:1px solid #c4a681;margin:.8rem 0 .9rem;padding:clamp(.72rem,2vw,1.22rem);border-radius:.43rem}}
.qw-example figcaption{{font-size:1.12rem;color:#422d33;font-weight:800;line-height:1.4;margin:0 0 .6rem}}
.qw-bench{{display:grid;grid-template-columns:minmax(160px,.9fr) minmax(0,1.1fr);align-items:center;gap:.65rem 1.3rem}}
.qw-bench svg{{width:100%;height:auto;display:block;max-width:28rem;margin:auto}}
.qw-sums{{margin:.0rem;display:grid;gap:.48rem}}
.qw-sums div{{display:flex;align-items:baseline;justify-content:space-between;gap:.3rem;background:#f9efd9;color:#30251e;border-left:3px solid #8d4e3c;padding:.48rem .58rem}}
.qw-sums div:first-child{{border-color:#35537e}}
.qw-sums dt,.qw-sums dd{{margin:0}}
.qw-sums dd{{font-weight:850;font-size:1.1rem;white-space:nowrap;color:#613626}}
.qw-sums div:last-child{{background:#39272a;color:#fff0dc}}
.qw-sums div:last-child dd{{color:#ffd6a1}}
.qw-hint{{border-left:3px solid #a87055;background:#f5e8d8;padding:.48rem .65rem}}
.qw-links{{display:flex;flex-wrap:wrap;column-gap:.85rem}}
.qw-flow strong,.qw-flow b{{overflow-wrap:anywhere}}
@media(max-width:690px){{.qw-cover,.qw-bench{{grid-template-columns:1fr}}.qw-hero img{{aspect-ratio:1.76}}.qw-bench svg{{max-width:20rem}}}}
@media(max-width:370px){{.qw-nav{{column-gap:.7rem}}.qw-book .qw-nav a{{font-size:.85rem}}.qw-bench svg{{max-width:15.4rem}}}}
</style>
<article class="qw-book">
<header class="qw-cover">
<div class="qw-intro"><div class="qw-kicker">色と形の工房 / 線をつなぐ</div>
<h1>クワークル<small>遊び方ガイド</small></h1>
<p>色をそろえるか、形をそろえるか。二つの列が交わるところで、たった一枚が縦と横の両方の点になります。</p>
<p class="qw-facts" aria-label="通常版の仕様"><b>2〜4人</b><span>30〜60分</span><span>6歳以上</span></p></div>
<figure class="qw-hero"><img class="qw-hero-art" src="{asset('rules/qwirkle-glaze-register.svg')}" width="1080" height="720" decoding="async" alt="木の作業台で、釉薬を塗った青い陶片が二本の溝の交点に収まる。実物のタイルや商品画像ではありません。"><figcaption>色と形の交差を描いたオリジナル挿絵。実物のタイルや商品画像ではありません。</figcaption></figure>
</header>
<nav class="qw-nav" aria-label="遊び方の目次"><a href="#qw-start">準備</a><a href="#qw-place">置き方</a><a href="#qw-junction">一手の図解</a><a href="#qw-end">得点と終了</a></nav>
<div class="qw-flow">
<section id="qw-start"><h2>6枚を手元へ。いちばん長い組から始める</h2>
<p>6色×6種類のタイルが各3枚、合計108枚です。タイルを伏せて混ぜ、各自6枚引き、絵柄は相手に見せずに置きます。得点を書く紙とペンを用意します。</p>
<p>同じ色か同じ形を、重複なしで何枚そろえられるかを宣言。いちばん多い人が、その組を最初の一列として置きます。同数なら該当者のうち年長の人から。以降は時計回りです。最初に一枚だけ置いた場合は1点です。</p>
</section>
<section id="qw-place"><h2>一列でそろえるのは、色か形の片方</h2>
<div class="qw-check"><div><strong>横でも縦でも、色をそろえる</strong>同じ色で、形がすべて違う列に。</div><div><strong>形をそろえてもいい</strong>同じ形で、色がすべて違う列に。</div></div>
<ol><li>場のタイルに辺でつながるよう、一つの行か列に1枚以上置きます。何枚か置くならすべて同じ色、または同じ形。間に既存のタイルを挟んでも、切れ目のない一列になれば置けます。</li><li>一列の中に色も形も同じタイルは置けません。列は最大6枚です。横だけでなく、<b>新たにつながる縦の列も</b>同じルールで確かめます。</li><li>置いた後は点を数え、山に残りがあれば手元が6枚になるまで引きます。置く代わりに交換も可能。山にある数までを脇に置き、同じ枚数を引いてから、脇のタイルを山に戻して混ぜます。交換の手番は0点です。置けず、山にタイルが残っていれば交換します。</li></ol>
</section>
<section id="qw-junction"><h2>青いアーチ一枚で、横と縦の6点</h2>
<figure class="qw-example"><figcaption>置くのは金の縁で示した一枚だけ</figcaption><div class="qw-bench">
<svg viewBox="-8 -9 189 186" role="img" aria-label="横は青の輪、葉、アーチで3点。縦は黄土、赤、青のアーチで3点。青いアーチの左上の赤い葉は置く前からあり、点には数えません。">
<defs><pattern id="qw-grain" width="14" height="14" patternUnits="userSpaceOnUse"><path d="M0 14 14 0" stroke="#b59d7d" opacity=".35"/></pattern></defs>
<rect x="-4" y="-5" width="179" height="178" rx="15" fill="#f2e5ca"/>
<rect x="-4" y="-5" width="179" height="178" rx="15" fill="url(#qw-grain)"/>
<path d="M8 136H167M136 7V166" stroke="#987759" stroke-width="3" stroke-dasharray="3 5" opacity=".58"/>
{example_tiles()}
</svg>
<dl class="qw-sums"><div><dt>横：青の輪・葉・アーチ</dt><dd>3点</dd></div><div><dt>縦：3色のアーチ</dt><dd>3点</dd></div><div><dt>この一手の合計</dt><dd>6点</dd></div></dl></div>
<p>新しく作ったり伸ばしたりした二枚以上の列は、<strong>すでに置かれていた分も含めて</strong>、一枚につき1点。まだ伸ばしていない左上の赤い葉の列は数えません。</p>
<p>図の形は説明のために描き起こした記号です。製品の絵柄やルールブックの図は再現していません。</p></figure>
<p class="qw-hint">横に合っても、縦に同じ青いアーチがすでにあればこの一手は置けません。逆に、縦も合法なら同じ一枚が横・縦の両方に含まれます。</p>
</section>
<section id="qw-end"><h2>6枚の列は12点。最後の一枚にも6点</h2>
<p>同じ色で6種類の形、または同じ形で6色がそろったらクワークル。列の6点にボーナス6点が加わり、その列は12点です。同じ手で別の列も伸ばしたなら、そちらの点も数えます。</p>
<p>山が空になっても、補充せずに手元のタイルで続けます。最初に自分のタイルを使い切った人が6点を加えてゲーム終了。最終得点がいちばん高い人の勝ちです。</p>
<div class="qw-links"><a href="{JP}">メビウスゲームズ：日本語の遊び方と仕様</a><a href="{RULES}">MindWare：通常版の公式ルール</a><a href="{PRODUCT}">MindWare：通常版の製品情報</a><a href="{u('games/qwirkle/')}">作品情報に戻る</a></div>
</section></div></article>""",
        PATH,
    )
