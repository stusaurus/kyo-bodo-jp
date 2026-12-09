"""Illustrated, non-interactive guide to the New Games Order Japanese edition."""
from pathlib import Path

PATH = "guides/rules/penguin-party/"
OFFICIAL = "https://www.newgamesorder.jp/games/penguinparty"
MANUAL = "https://drive.google.com/file/d/1ijf5geS5PjISf0wAa_-2gx0w08pbGKeq/view"
ART = (Path(__file__).resolve().parents[1] / "assets/rules/penguin-ice-shelf.svg").read_text(encoding="utf-8")
CSS = """
.pp-guide{--ink:#233445;--rule:#aec6ce;max-width:960px;margin:auto;color:var(--ink);line-height:1.72}
.pp-guide :is(p,h1,h2,h3,figure){margin:0}.pp-guide a{color:#244f65;text-underline-offset:.2em}
.pp-banner{position:relative;overflow:hidden;border-radius:14px;background:#192a40;color:#f4edf0}
.pp-banner svg{display:block;width:100%;height:auto}
.pp-head{position:absolute;top:0;left:0;max-width:59%;padding:clamp(14px,3.2vw,35px);text-shadow:0 1px 5px #17283c}
.pp-head h1{font-size:clamp(25px,4vw,43px);line-height:1.25;color:#fff4e7;margin:3px 0 8px}
.pp-head h1 span{display:inline-block}.pp-head .pp-meta{font-size:.86rem;color:#fce2d4}.pp-art-note{position:absolute;right:0;bottom:0;padding:2px 7px;background:#203951;color:white;font-size:.7rem}
.pp-guide section{margin-top:27px;scroll-margin-top:105px}.pp-guide h2{font-size:clamp(21px,3.2vw,32px);line-height:1.31;margin:4px 0 9px}
.pp-guide section p+p{margin-top:7px}.pp-kicker{font-size:.76rem;font-weight:800;letter-spacing:.045em}
.pp-topnav{display:flex;flex-wrap:wrap;gap:0 19px;border-bottom:1px solid var(--rule);padding:0 8px}
.pp-topnav a,.pp-return{display:inline-flex;align-items:center;min-height:44px;font-weight:700}
.pp-demo{padding:clamp(12px,3vw,27px);background:#edf5f7;border-block:1px solid var(--rule)}
.pp-choices{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:12px 0}.pp-case{padding:clamp(10px,2vw,18px);min-width:0;background:#fff;border-left:4px solid #487488}
.pp-case:last-child{border-color:#985848}.pp-case h3{font-size:1rem}.pp-board{margin:6px 0!important;display:grid;justify-items:center;gap:1px;max-width:280px}
.pp-board b{display:inline-grid;place-items:center;min-width:3rem;min-height:2rem;border-radius:4px;font-size:.9rem;border:1px solid currentColor;background:#e4eef6;color:#1d4560}
.pp-board b.pp-yellow{color:#624800;background:#ffebad}.pp-board b.pp-red{color:#782e27;background:#ffe7df;border-style:dashed}
.pp-board span{display:flex;gap:3px}.pp-board i{font-style:normal;line-height:1;color:#526b79;font-weight:800}
.pp-finish{border-left:4px solid #8196ab;padding-left:12px}.pp-foot{margin-top:22px;border-top:1px solid var(--rule);padding-top:8px}
@media(max-width:650px){.pp-head{position:static;max-width:none;padding:16px 14px;background:#1b2e44}.pp-banner svg{margin-top:-1px}.pp-choices{grid-template-columns:1fr}}
"""
def board(bad=False):
    top = '<b class="pp-red">赤 ×</b>' if bad else '<b>青 ○</b>'
    label = "下段は青と黄。上に赤は置けない" if bad else "下段は青と黄。上に青を置ける"
    return f'<div class="pp-board" role="img" aria-label="{label}"><span aria-hidden="true">{top}</span><i aria-hidden="true">╱ ╲</i><span aria-hidden="true"><b>青</b><b class="pp-yellow">黄</b></span></div>'


def render_penguin_party_rules(shell, u, asset):
    return shell("ペンギンパーティの遊び方｜積める色は下の2枚で決まる",
        "ペンギンパーティの準備、同じ色の上に置く実例、失点と勝敗、2人用の違いをニューゲームズオーダー版に沿って解説。", f"""
<article class="pp-guide" aria-labelledby="pp-title">
<header class="pp-banner"><div class="pp-head"><span class="pp-kicker">氷の棚に、色の足場をつくる</span><h1 id="pp-title"><span>ペンギンパーティ</span><span>の遊び方</span></h1><p class="pp-meta">2〜6人・15分・6歳以上<br>ニューゲームズオーダー版</p></div>
<figure>{ART}<figcaption class="pp-art-note">当サイト独自のイメージイラスト</figcaption></figure></header>
<nav class="pp-topnav" aria-label="ペンギンパーティ目次"><a href="#pp-build">準備・手番</a><a href="#pp-stack">置ける色の図</a><a href="#pp-points">勝敗</a><a href="#pp-two">2人の場合</a></nav>
<section id="pp-build"><span class="pp-kicker">01 ／ 3〜6人の準備</span><h2>36枚を配り、手番に1枚ずつ置く</h2>
<p>カードを裏向きで同じ枚数ずつ配り、シャチチップを共通の場所に置きます。5人なら余った1枚を表向きにして最下段の1枚目に。ほかの人数では、最初の人が手札から最下段の1枚目を置きます。</p>
<p>時計回りに、手札から1枚。最下段を延ばすなら、今ある列の左端か右端に好きな色を置けます。最下段は最大8枚です。</p></section>
<section id="pp-stack" class="pp-demo"><span class="pp-kicker">02 ／ 上の段の一手</span><h2>「青・黄」の上には、青か黄</h2>
<p>上の段は、下に隣り合う2枚がある場所だけ。出せるのは、その2枚のどちらかと同じ色です。最下段がまだ8枚なくても、足場があれば上に置けます。</p>
<div class="pp-choices">
<figure class="pp-case"><h3>○　青は置ける</h3>{board()}<figcaption>左下の青が足場になります。右下は違う色でも大丈夫です。</figcaption></figure>
<figure class="pp-case"><h3>×　赤は置けない</h3>{board(True)}<figcaption>下の2枚に赤がありません。最下段に空きがあれば、端に赤を置く手は残っています。</figcaption></figure>
</div><p><strong>置きたい色を先に残す。</strong> 下段に色を足すと、その色を持つ相手にも次の置き場所が生まれます。</p>
<a class="pp-return" href="{u('scenes/family/')}#experience-penguin-party">家族で遊ぶ候補へ戻る</a></section>
<section id="pp-points" class="pp-finish"><span class="pp-kicker">03 ／ 置けなくなったら</span><h2>手札が残った分だけ失点</h2>
<p>出せる札が1枚もない人は、そのラウンドから抜け、手札1枚につき1点分のシャチチップを受け取ります。出し切った人は、持っているチップを2点分まで返せます。</p>
<p>全員が出し切るか脱落したらその回は終了。最初の人を替え、人数と同じ回数だけ遊びます。最後に失点が最も少ない人の勝ち。同点は引き分けです。</p></section>
<section id="pp-two"><span class="pp-kicker">04 ／ 2人用</span><h2>手札は14枚、最下段は7枚まで</h2>
<p>各自に14枚ずつ配り、残り8枚は裏向きで使いません。最下段が7枚に縮まるほかは置き方も得点も同じ。最初に置く人を替えて2回遊びます。</p></section>
<footer class="pp-foot"><a class="pp-return" href="{u('games/penguin-party/')}">ペンギンパーティの商品情報に戻る</a><p>出典：<a href="{OFFICIAL}">ニューゲームズオーダーの商品情報</a>／<a href="{MANUAL}">日本語版公式ルール</a>。挿絵と図は当サイト独自制作で、製品写真や公式カード絵ではありません。</p></footer></article>""", PATH, extra=f"<style>{CSS}</style>")
