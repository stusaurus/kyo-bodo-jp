"""Original cutaway lesson; Japanese 2019 Gobblet Gobblers, not 4x4 Gobblet."""
PATH = "guides/rules/gobblet-gobblers/"
JP = "https://sugorokuya.jp/p/gobblet-gobblers"
RULE = "https://blueorangegames.eu/wp-content/uploads/2017/04/GOBBLET-GOBBLERS_rules_ML.pdf#page=2"


def board(lifted):
    center = '<span class="gg-token gg-blue gg-small">青<span class="gg-vis">の小</span></span>' if lifted else '<span class="gg-token gg-orange gg-big">橙<span class="gg-vis">の大</span></span><span class="gg-hidden">下に青小</span>'
    b = '<span class="gg-token gg-blue gg-big">青<span class="gg-vis">の大</span></span>'
    cells = ['', '', '', b, center, b, '', '', '']
    return '<ol class="gg-board" aria-label="3×3の盤">' + ''.join(
        f'<li class="{"gg-row" if lifted and 3 <= i <= 5 else ""}">{s or "<span class=gg-vis>空き</span>"}</li>' for i, s in enumerate(cells)
    ) + '</ol>'


def render_gobblet_rules(shell, u, asset):
    return shell("ゴブレットゴブラーズの遊び方｜持ち上げる前に、下を思い出す",
                 "2人用の被せ三目並べ。置く・動かす、大小で被せる、盤から駒を持ち上げて起きる逆転を、2枚の静止図で解説。", f'''
<style>
.gg-sheet{{--paper:#f8efde;--ink:#2b332b;--orange:#8b3b29;--blue:#2d5664;max-width:67rem;margin:auto;background:var(--paper);color:var(--ink);border:1px solid #d0bc9f}}
.gg-sheet a{{color:#34535b;text-underline-offset:.19em}}
.gg-sheet a:focus-visible{{outline:3px solid #8b3b29;outline-offset:2px}}
.gg-cover{{background:#ead7ac;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.18fr);align-items:center;border-bottom:4px double #8c6a56}}
.gg-cover div{{padding:clamp(1rem,4vw,2.7rem)}}
.gg-kicker{{font-weight:780;letter-spacing:.14em;color:#773d2c;font-size:.76rem;margin:0}}
.gg-sheet h1{{font-size:clamp(1.48rem,3.6vw,2.55rem);line-height:1.18;letter-spacing:-.035em;margin:.45rem 0 .7rem}}
.gg-sheet h1 span{{display:block;font-size:.76em;margin-top:.25em}}
.gg-cover p:not(.gg-kicker){{line-height:1.54;margin:.45rem 0}}
.gg-cover img{{width:100%;height:auto;display:block;margin:0;aspect-ratio:7/4}}
.gg-nav{{display:flex;flex-wrap:wrap;padding:0 clamp(.85rem,4vw,2.6rem);gap:0 1.1rem;border-bottom:1px solid #d0bc9f}}
.gg-nav a,.gg-sources a{{min-height:44px;display:inline-flex;align-items:center;font-weight:730}}
.gg-nav a:nth-child(3){{display:inline-flex}}
.gg-inside{{padding:clamp(.95rem,4vw,2.6rem)}}
.gg-inside p{{line-height:1.68;margin:.45rem 0 .7rem}}
.gg-inside h2{{font-size:clamp(1.16rem,3.3vw,1.8rem);line-height:1.34;margin:.22rem 0 .6rem}}
.gg-inside h3{{font-size:1rem;margin:0 0 .4rem}}
.gg-inside section{{scroll-margin-top:6.25rem}}
.gg-steps{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem;margin-bottom:1.25rem}}
.gg-move{{padding:.75rem .85rem;border-top:3px solid #aa7450;background:#efe2c9}}
.gg-case{{background:#e1e9e2;padding:clamp(.78rem,3.5vw,1.4rem);border-left:4px solid #46707a;margin:1rem 0}}
.gg-figs{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.65rem}}
.gg-figs figure{{margin:0;padding:.65rem;border:1px solid #b4bfb0;background:#f5f4e8}}
.gg-figs figcaption{{font-weight:750;line-height:1.38;font-size:.92rem}}
.gg-figs p{{font-size:.84rem}}
.gg-board{{max-width:13rem;margin:.65rem auto;display:grid;grid-template-columns:repeat(3,1fr);list-style:none;padding:0;gap:3px}}
.gg-board li{{display:grid;place-items:center;position:relative;aspect-ratio:1;background:#e9d8b5;border:1px solid #bfa986;min-width:0}}
.gg-board .gg-row{{background:#c6d9d9;border-color:#47636b}}
.gg-token{{border-radius:47% 47% 23% 23%;font-size:.82rem;font-weight:780;color:white;display:grid;place-items:center;aspect-ratio:1}}
.gg-token.gg-big{{width:77%;height:auto}}.gg-token.gg-small{{width:57%;height:auto}}
.gg-blue{{background:#2c5666}}.gg-orange{{background:#913e2c}}
.gg-hidden{{position:absolute;bottom:-.34rem;left:50%;transform:translateX(-50%);z-index:1;white-space:nowrap;font-size:.6rem;color:#233f4e;background:#f7f2de;border:1px solid #a38664;padding:0 .13rem}}
.gg-vis{{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}
.gg-sources{{display:flex;flex-wrap:wrap;gap:0 1.05rem;border-top:1px solid #bfa986;padding-top:.35rem}}
@media(max-width:620px){{.gg-cover,.gg-steps{{grid-template-columns:1fr}}.gg-cover img{{max-height:13rem;object-fit:cover;object-position:50% 50%}}}}
@media(max-width:360px){{.gg-figs figure{{padding:.36rem}}.gg-figs figcaption{{font-size:.82rem}}.gg-token{{font-size:.72rem}}}}
</style>
<article class="gg-sheet" aria-labelledby="gg-title"><header class="gg-cover"><div>
<p class="gg-kicker">重なりを読む / 三目のからくり</p><h1 id="gg-title">ゴブレットゴブラーズ<span>の遊び方</span></h1>
<p>目の前では列を止めた。でも、駒の下にはまだ相手がいる。</p><p>2019年日本語版、2人・約5分・5歳以上</p>
</div><img class="gg-cutaway" src="{asset('rules/gobblet-cutaway.svg')}" width="840" height="480" decoding="async" alt="紙絵で描いた三目盤。橙の大きな駒が浮き、隠れていた青い駒が見える。実物の商品画像ではありません。"></header>
<nav class="gg-nav" aria-label="遊び方の目次"><a href="#gg-start">準備と手番</a><a href="#gg-lift">重なりの図解</a><a href="#gg-win">勝敗と出典</a></nav>
<div class="gg-inside">
<section id="gg-start"><p class="gg-kicker">01 / 一本の列を作る</p><h2>盤のいちばん上に、自分の色を三つ並べる</h2><p>柵4本で3×3を作り、橙か青を選びます。自分の色は大・中・小を2個ずつ、計6個。先手から交互に1手ずつ進めます。手番では、次のどちらか一つです。</p>
<div class="gg-steps"><div class="gg-move"><h3>手元から一つ置く</h3><p>空きマスか、盤の上にある自分より小さい駒の上へ。同じ大きさには被せられません。大小なら、中を飛ばして直接被せられます。</p></div>
<div class="gg-move"><h3>盤の上の自分の駒を一つ動かす</h3><p>見えている自分の駒を、別の空きマスか小さい駒の上へ。被せられている駒は動かせず、持ち上げた駒を元のマスに置き直すことはできません。</p></div></div></section>
<section id="gg-lift" class="gg-case"><p class="gg-kicker">02 / 持ち上げる前と後</p><h2>橙を動かしたら、まん中に青が出た</h2><p>どの大きさが何色の上に乗っているかを示す、説明用の盤です。橙の番。まん中の橙の大の下には、前の手で隠れた青の小があります。</p>
<div class="gg-figs"><figure><figcaption>持ち上げる前<br>青・橙・青</figcaption>{board(False)}<p>上から見えるまん中は橙。青の列はまだありません。</p></figure>
<figure><figcaption>持ち上げた直後<br>青・青・青</figcaption>{board(True)}<p>両端は青の大。橙の大でも両端に被せられず、青の列を止められません。</p></figure></div>
<p><strong>この一手は青の勝ち。</strong> 橙はまん中を動かす前に、下に隠れている駒を思い出したいところです。</p></section>
<section id="gg-win"><p class="gg-kicker">03 / 決着</p><h2>横・縦・斜め。見えている色だけで判定する</h2><p>自分の色が先に一直線に並べば勝ち。自分の小さい駒にも被せられるので、まん中を守るだけでなく、動かしたときに何が現れるかも読みどころです。4×4で遊ぶ別作品『ゴブレット』のルールとは区別しています。</p>
<div class="gg-sources"><a href="{JP}">すごろくやの日本語版情報</a><a href="{RULE}">Blue Orangeのルール（PDF）</a><a href="{u('games/gobblet-gobblers/')}">作品情報に戻る</a></div></section>
</div></article>''', PATH)
