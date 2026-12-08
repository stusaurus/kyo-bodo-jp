"""An original static field guide to the Japanese edition of Dragomino."""
PATH = "guides/rules/dragomino/"
JP = "https://tendaysgames.shop-pro.jp/?pid=163285200"
RULES = "https://blueorangegames.eu/wp-content/uploads/2020/04/Dragomino-Rules-EN.pdf"


def render_dragomino_rules(shell, u, asset):
    return shell(
        "ドラゴミノの遊び方｜地形をつないで、たまごを見つける",
        "ドラゴミノ日本語版（2〜4人・15分・6歳以上）の基本ルール。地形の辺の数え方、たまごの表裏、次に先に選ぶ人、勝ち方を図解。",
        f"""
<style>
.dg-notes{{max-width:66rem;margin:auto;background:#f3e9d1;color:#233e36;border:1px solid #a5a37e}}
.dg-cover{{background:#dfe8d7;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.34fr);align-items:stretch}}
.dg-cover>div{{align-self:center;padding:clamp(.9rem,3.75vw,2.9rem);padding-inline-end:.8rem}}
.dg-kicker{{color:#285d51;letter-spacing:.14em;font-weight:700;font-size:.82rem;margin:0}}
.dg-cover h1{{color:#173b33;line-height:1.13;letter-spacing:.028em;font-size:clamp(1.75rem,4vw,3.55rem);margin:.35rem 0}}
.dg-cover p{{margin:.65rem 0;line-height:1.7}}.dg-cover strong{{font-size:.92rem;color:#28463a}}
.dg-landscape{{width:100%;height:auto;align-self:center;display:block}}
.dg-index{{display:flex;flex-wrap:wrap;gap:0 1.05rem;background:#25483e;color:#f9edce;padding:.2rem clamp(.8rem,4vw,2.8rem)}}
.dg-notes a{{text-decoration:underline;text-underline-offset:.22em}}.dg-notes a:focus-visible{{outline:3px solid #a34e32;outline-offset:2px}}
.dg-notes .dg-index a:nth-child(n),.dg-links a{{display:inline-flex;min-height:44px;align-items:center}}.dg-notes .dg-index a{{color:#f9edce;font-size:clamp(.82rem,2vw,1rem)}}.dg-links a{{color:#205c53}}
.dg-body{{padding:clamp(.75rem,4.4vw,2.7rem);max-width:54rem;margin:auto}}
.dg-body section{{scroll-margin-top:7rem}}.dg-body h2{{font-size:clamp(1.32rem,3.8vw,2.05rem);line-height:1.4;margin:1.56rem 0 .48rem;color:#244237}}
.dg-body p,.dg-body li{{line-height:1.78}}
.dg-map{{margin:.85rem 0 1.1rem;background:#fff8e7;border:1px solid #a6a178;padding:clamp(.65rem,2.8vw,1.36rem);box-shadow:.24rem .24rem 0 #c8bd93}}
.dg-map figcaption{{font-weight:700;margin-bottom:.45rem}}
.dg-border-example{{display:grid;grid-template-columns:minmax(3.8rem,.56fr) repeat(2,minmax(0,1fr));align-items:stretch;gap:.23rem .37rem}}
.dg-border-example>span{{padding:.35rem .12rem;min-width:0;display:grid;place-items:center;text-align:center;font-weight:650}}
.dg-forest{{background:#d5e1be;color:#244332;border:1px solid #8ea074}}.dg-snow{{background:#d8e9e7;color:#244c55;border:1px solid #8daea8}}
.dg-touch{{color:#7e3b2c;font-size:.81rem;min-height:2.2rem;border-block:2px dashed #b87e59}}
.dg-map p{{margin:.62rem 0 .1rem}}.dg-total{{white-space:nowrap}}.dg-outcomes{{padding-inline-start:1.16rem;margin:.52rem 0 1.05rem}}.dg-outcomes li+li{{margin-top:.55rem}}
.dg-links{{display:flex;flex-wrap:wrap;gap:0 1.06rem;border-top:1px solid #c2b48c}}
@media(max-width:660px){{.dg-cover{{grid-template-columns:1fr}}.dg-cover>div{{padding:1rem .8rem .55rem}}.dg-cover p{{margin:.42rem 0}}.dg-cover h1{{font-size:clamp(1.8rem,8vw,2.65rem)}}}}
</style>
<article class="dg-notes"><header class="dg-cover"><div>
<p class="dg-kicker">ドラゴン島の観察ノート</p><h1>ドラゴミノの遊び方</h1>
<p>森のとなりに森。雪のとなりに雪。二つの地形がぴたりと合えば、同じ一手でたまごを二つ見つけられます。</p>
<strong>日本語版 ｜ 2〜4人・15分・6歳以上</strong>
</div><img class="dg-landscape" src="{asset('rules/dragomino-moss-and-snow.svg')}" width="960" height="480" decoding="async" alt="雪山と針葉樹の森の間を川が流れ、岸辺の草むらにたまごが一つ。実物のタイルや商品画像ではありません。"></header>
<nav class="dg-index" aria-label="遊び方の目次"><a href="#dg-two-eggs">たまご二つの一手</a><a href="#dg-turn">準備と手番</a><a href="#dg-finish">最後の得点</a></nav>
<div class="dg-body">
<section id="dg-two-eggs"><h2>一枚置いて、たまごを二つ</h2>
<p>すでに置いた「森と雪」の下に、新しく取った「森と雪」を並べます。見るのは今回、新しく接した辺。二枚のタイルの境目を、左から一つずつ数えます。</p>
<figure class="dg-map"><figcaption>同じ地形が接した辺ごとに、たまごを一つ。</figcaption>
<div class="dg-border-example"><span>もとの島</span><span class="dg-forest">森</span><span class="dg-snow">雪</span>
<span>新しい辺</span><span class="dg-touch">森：1個</span><span class="dg-touch">雪：1個</span>
<span>今回</span><span class="dg-forest">森</span><span class="dg-snow">雪</span></div>
<p><strong>森のたまご1個 ＋ 雪のたまご1個 ＝ <wbr><span class="dg-total">合計2個</span>。</strong> めくるまでは2点ではありません。</p>
</figure>
<p>角で触れるだけでは置けません。辺でつながっていれば、違う地形も置けます。その辺のたまごはなし。もともと接していた辺や、1枚のタイルの内側の境目は数えません。</p></section>
<section id="dg-turn"><h2>島を広げる、めくる、次の人へ</h2>
<p>一人1枚のスタートタイルから自分の島を始め、探検タイルを混ぜて4枚を表に並べます。たまごは地形別に裏を伏せ、最初は最年少の人にママドラゴン駒を渡します。</p>
<p>ママドラゴンを持つ人から時計回りに一手ずつ。場の探検タイルを1枚取り、自分の島に辺でつなぎ、条件に合う新しい辺ごとに対応するたまごを取ってめくります。</p>
<ul class="dg-outcomes"><li><strong>キッズドラゴン：</strong>1点。めくった印は二つの地形の境目に置きます。</li><li><strong>殻だけ：</strong>そのたまごは0点。ママドラゴン駒を受け取ります。同じラウンドで次に殻をめくった人がいれば、その人に移ります。</li></ul>
<p>駒が移っても、その場の手番順は変えません。全員が1手を終えたら、残ったタイルを除いて新たに4枚を表にし、その時点のママドラゴンの持ち主から次のラウンドを始めます。</p></section>
<section id="dg-finish"><h2>最後にママドラゴンを持つ人に1点</h2>
<p>探検タイルが尽き、最後のラウンドを終えたら、キッズドラゴン1頭を1点と数えます。最後にママドラゴン駒を持つ人は1点追加。同点なら、同点の中で殻が多い人の勝ち。それも同じなら勝利を分け合います。</p>
<p>たまごを多くめくるか、キッズドラゴンが出やすい地形を狙うか。どちらに置くかで、同じ一枚でも楽しみが変わります。ここでは水飲み場を使う追加ルールは扱いません。</p>
<p>日本語版の年齢表記はテンデイズゲームズの6歳以上を採用しています。Blue Orangeの英語ルールは5歳以上表記です。購入する版の表示を確認してください。</p>
<div class="dg-links"><a href="{JP}">テンデイズゲームズ：日本語版の仕様</a><a href="{RULES}">Blue Orange：公式ルール（英語PDF）</a><a href="{u('games/dragomino/')}">作品情報に戻る</a></div></section>
</div></article>""", PATH)
