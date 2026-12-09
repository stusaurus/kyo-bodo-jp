"""Static editorial guide to the core rules of Hanabi."""
PATH = "guides/rules/hanabi/"
JP = "https://hobbyjapan.games/hanabi/"
JP_SPEC = "https://hobbyjapan.co.jp/game_retailer/pop/pops_s_hanabi_2nd.pdf"
RULES = "https://www.cocktailgames.com/wp-content/uploads/2016/03/Hanabi_regles_0519_BD.pdf"


def render_hanabi_rules(shell, u, asset):
    return shell("花火（HANABI）の遊び方｜見えない手札をヒントで読む",
        "花火（HANABI）第二版 日本語版の基本ルール。自分に見えない手札、色か数字のヒント、5色の花火、最後の1巡を図解。2〜5人・約30分。", f"""
<style>
.hn-night{{max-width:60rem;margin:auto;background:#171e32;color:#fff4e2;border:1px solid #60637a;border-radius:4px;overflow:hidden}}
.hn-mast{{text-align:center;padding:clamp(1.25rem,4vw,3rem) .9rem 1rem;background:#131d32}}
.hn-mast h1{{color:#fff5e1;font-size:clamp(2.05rem,5.8vw,4.45rem);line-height:1.12;margin:.15rem 0 .65rem;letter-spacing:.055em}}
.hn-mast h1 span{{display:block;font-size:.47em;margin-top:.44rem;letter-spacing:.17em}}
.hn-mast .hn-label{{color:#ecbb9f;letter-spacing:.22em;font-size:.84rem;font-weight:700;margin:0}}
.hn-mast p{{max-width:31em;margin:.7rem auto .4rem}}.hn-art{{width:100%;height:auto;display:block}}
.hn-night a{{color:#ffe4ba;text-underline-offset:.24em}}.hn-night a:focus-visible{{outline:3px solid #ffde85;outline-offset:3px}}
.hn-nav{{display:flex;justify-content:center;flex-wrap:wrap;gap:0 1.2rem;padding:.2rem .85rem;background:#232d43;border-block:1px solid #8c7f86}}
.hn-nav a:nth-child(n),.hn-links a{{display:inline-flex;min-height:44px;align-items:center}}
.hn-copy{{max-width:47rem;margin:auto;padding:clamp(.85rem,4vw,2.5rem)}}
.hn-copy section{{scroll-margin-top:7rem}}.hn-copy h2{{font-size:clamp(1.29rem,3.6vw,1.9rem);line-height:1.42;color:#fff0d7;margin-top:1.75rem}}
.hn-copy p{{line-height:1.8}}.hn-glyph{{background:#f9efdf;color:#292941;border:1px solid #e0b3aa;margin:1rem 0;padding:clamp(.62rem,3vw,1.4rem);box-shadow:0 .13rem 0 #b18583}}
.hn-glyph figcaption{{font-weight:700}}.hn-hand{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));padding:0;gap:.28rem;list-style:none;margin:.35rem 0 .8rem}}
.hn-hand li{{min-width:0;display:grid;justify-items:center;align-content:start;text-align:center;padding:.38rem .08rem;border-top:2px solid #796e7d;background:#e7e1db}}
.hn-hand li.hn-hit{{background:#f0d2c6;border-top:3px solid #963e46}}.hn-hand small{{font-size:.73rem}}.hn-hand b{{font-size:clamp(.83rem,2vw,1.12rem)}}
.hn-field{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding:0;gap:.65rem;list-style:none}}
.hn-field li{{border-inline-start:2px solid #d49b83;padding:.28rem .65rem;background:#242e46}}
.hn-field strong{{display:block;color:#ffe2ba}}.hn-links{{border-top:1px solid #827083;display:flex;flex-wrap:wrap;gap:0 1rem}}
@media(max-width:540px){{.hn-field{{grid-template-columns:1fr}}.hn-nav{{justify-content:flex-start}}.hn-copy h2{{margin-top:1.38rem}}}}
</style>
<article class="hn-night"><header class="hn-mast">
<p class="hn-label">火花をつなぐ、五つの色</p><h1>花火<span>HANABI の遊び方</span></h1>
<p>仲間の手札は見える。見えないのは、自分の手札だけ。伝えられる色か数字を一つ選び、5色の列をつなぎます。</p><p>第二版 日本語版の基本ゲーム ｜ 2〜5人・約30分</p></header>
<img class="hn-art" src="{asset('rules/hanabi-midnight-river.svg')}" width="1000" height="520" decoding="async" alt="夜の川に灯りが映り、珊瑚色、金色、青緑色の花火が上がるオリジナルの挿絵。実物のカード・商品画像ではありません。">
<nav class="hn-nav" aria-label="遊び方の目次"><a href="#hn-signal">ヒントの一手</a><a href="#hn-setup">準備と手番</a><a href="#hn-final">最後の1巡</a></nav>
<div class="hn-copy">
<section id="hn-signal"><h2>「赤」は2枚とも。1枚だけにはしない</h2>
<p>4人で遊び、あなた以外には次の4枚が見えている例です。仲間がヒントを一つ使って赤を伝えるなら、該当する1番と3番を両方指します。</p>
<figure class="hn-glyph"><figcaption>同じ手札を、伝える側と受け取る側から。</figcaption>
<strong>仲間には見える</strong>
<ol class="hn-hand"><li class="hn-hit"><small>1番</small><b>赤 1</b></li><li><small>2番</small><b>青 3</b></li><li class="hn-hit"><small>3番</small><b>赤 4</b></li><li><small>4番</small><b>黄 2</b></li></ol>
<strong>あなたが「赤」と言われて分かること</strong>
<ol class="hn-hand"><li class="hn-hit"><small>1番</small><b>赤</b></li><li><small>2番</small><b>赤ではない</b></li><li class="hn-hit"><small>3番</small><b>赤</b></li><li><small>4番</small><b>赤ではない</b></li></ol>
</figure>
<p>言われなかった札は赤ではない。でも、指された2枚にも数字は書き足せません。赤の列がまだ空なら必要なのは赤の1。色のヒントだけでは、2枚のどちらが1かはまだ分かりません。</p></section>
<section id="hn-setup"><h2>手番ごとに、一つだけ選ぶ</h2><p>基本ゲームは5色の花火カードを混ぜて山札に。2〜3人なら一人5枚、4〜5人なら一人4枚を、自分だけ表を見ない向きで持ちます。青いヒント8個と、ミスを数える赤い印を準備します。</p>
<ul class="hn-field"><li><strong>伝える</strong>青を1個使い、仲間一人に一色または一つの数字を伝えます。当てはまる札は全部示します。</li><li><strong>捨てる</strong>1枚を表にして捨てると青が1個戻ります。青が8個全部残っているときは選べません。</li><li><strong>出す</strong>空の色に1、作りかけの色には直前の数字の次を置きます。合わなければ札を捨て、ミスを1つ記録。</li></ul>
<p>出すか捨てるかを選んだら、山札があれば1枚補充します。各色の列は一つだけ。5を正しく置いて完成させると、青が使用済みなら1個戻ります。基本ルールでは手番外の助言はしません。</p></section>
<section id="hn-final"><h2>最後の札を引いた人にも、もう一手</h2>
<p>ミスが3回になるとその場で失敗。5色すべてを完成させると満点の25点です。山札が尽きたら、最後の札を引いた人も含め全員が追加で1手ずつ。補充はせず、各色で出せた一番大きい数字を合計します。未着手の色は0点です。</p>
<p>第二版はミスを示す赤い印がカードです。元版の説明書とは部品の形が違います。対象年齢は国内公式の製品ページと第二版資料で異なるため、この案内では断定していません。</p>
<div class="hn-links"><a href="{JP}">ホビージャパン：製品と版の違い</a><a href="{JP_SPEC}">ホビージャパン：第二版資料（PDF）</a><a href="{RULES}">Cocktail Games：公式基本ルール（仏語PDF）</a><a href="{u('games/hanabi/')}">作品情報に戻る</a></div></section>
</div></article>""", PATH)
