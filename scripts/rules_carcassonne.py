"""Original field-guide composition and static examples for Carcassonne 21."""
PATH = "guides/rules/carcassonne/"
MOEBIUS = "https://www.mobius-games.co.jp/HansimGluck/Carcassonne21.html"
RULEBOOK = "https://cdn.svc.asmodee.net/production-unboxnowcom/uploads/2022/02/Carcassonne-EN.pdf"
FIELDS = "https://cdn.svc.asmodee.net/production-zman/uploads/2024/09/carcassonne_v3_supplement_en.pdf#page=1"


def road_map(complete):
    """Abstract road graph, not physical tile art or a playable game."""
    tile = '#b0bca0' if complete else 'none'
    last = '<path d="M181 56h53" stroke="#f9e6ab" stroke-width="8"/><circle cx="234" cy="56" r="9" fill="#97542e"/>' if complete else '<path d="M183 56h55" stroke="#75684f" stroke-dasharray="5 6" stroke-width="3"/>'
    label = "3枚の連続した道。両端を茶色の丸で示す" if complete else "道は2枚までつながり、3枚目の位置は空いている"
    return f'''<svg class="cc-mini-map" viewBox="0 0 278 110" role="img" aria-label="{label}">
<path fill="#aebca0" d="M3 10h180v90H3z"/><rect x="183" y="10" width="90" height="90" rx="5" fill="{tile}" stroke="#617859" stroke-width="2" stroke-dasharray="{0 if complete else '4 5'}"/>
<path d="M93 11v88" stroke="#42674b" opacity=".55" stroke-width="1.5"/>
<path d="M24 56h159" stroke="#f9e6ab" stroke-width="8"/><circle cx="24" cy="56" r="9" fill="#97542e"/>
<path d="M101 41l9 15-9 15-9-15z" fill="#244b58" stroke="#eef5e9" stroke-width="2"/>{last}
</svg>'''


def render_carcassonne_rules(shell, u, asset):
    return shell("カルカソンヌの遊び方｜道をつなぎ、完成で得点",
        "カルカソンヌ21日本語版の基本。タイルのつなぎ方、ミープルを置く条件と回収、完成と終了時の得点をオリジナル図で紹介。",
        f'''<style>
.cc-guide{{--ink:#1d3d37;--paper:#f7f1dc;--green:#375747;--line:#c6caaa;--blue:#234c5c;color:var(--ink);background:var(--paper);margin:auto;max-width:68rem;border:1px solid var(--line);border-radius:1.4rem;overflow:hidden}}
.cc-mast{{margin:0;background:#253c36;color:#fff4d8;display:grid;grid-template-columns:minmax(0,4fr) minmax(0,5fr);align-items:center}}
.cc-mast-text{{padding:clamp(1.05rem,3.8vw,3rem)}}.cc-mast h1{{color:#fff4d8;line-height:1.08;font-size:clamp(1.85rem,5vw,3.9rem);margin:.3rem 0 .7rem;letter-spacing:-.04em}}
.cc-kicker{{font-size:.77rem;letter-spacing:.12em;font-weight:800;margin:0 0 .35rem;color:#597047}}.cc-mast .cc-kicker{{color:#ead8a2}}
.cc-trail{{margin:0 0 .7rem;font-size:.84rem}}.cc-trail a,.cc-mast a{{color:#f9eecf;text-decoration:underline;text-underline-offset:.21em}}
.cc-lead{{font-weight:740;line-height:1.52;margin:.5rem 0}}.cc-meta{{font-size:.84rem;color:#faeccb}}
.cc-cover{{width:100%;height:auto;display:block;align-self:stretch;object-fit:cover;object-position:center}}
.cc-toc{{display:flex;flex-wrap:wrap;gap:.1rem .95rem;background:#e4e6c8;border-bottom:1px solid var(--line);padding:.3rem clamp(.9rem,3vw,2.6rem)}}
.cc-guide .cc-toc a,.cc-guide footer a,.cc-return{{display:inline-flex;align-items:center;min-height:44px;color:#204c54;font-weight:700;text-underline-offset:.2em}}
.cc-ledger{{padding:clamp(.8rem,3.8vw,2.7rem);display:grid;gap:1.05rem}}.cc-ledger section,.cc-ledger footer{{scroll-margin-top:110px;min-width:0;border-top:2px solid #77916e;padding-top:.85rem}}
.cc-ledger h2,.cc-ledger h3{{color:#244239;line-height:1.24;margin:.35rem 0 .65rem}}.cc-ledger p,.cc-ledger li{{line-height:1.62}}
.cc-checks{{padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.7rem;counter-reset:cc-step}}
.cc-checks li{{padding:.75rem;background:#e4e8cf;border-left:3px solid #678e77;border-radius:.4rem;counter-increment:cc-step}}.cc-checks li::before{{content:"0" counter(cc-step);display:block;color:#325b45;font-weight:800}}
.cc-route{{display:grid;grid-template-columns:1fr 1fr;gap:.65rem}}.cc-route figure{{margin:0;min-width:0;padding:.75rem;border-radius:.55rem;background:#fdf9e9;border:1px solid var(--line)}}
.cc-mini-map{{display:block;width:100%;height:auto}}.cc-route figcaption{{margin-top:.3rem;line-height:1.55}}
.cc-points{{display:grid;gap:.4rem;padding:0;margin:.5rem 0}}.cc-points div{{display:grid;grid-template-columns:minmax(4rem,1fr) minmax(0,3fr);gap:.4rem;padding:.6rem;background:#e9ead3;border-left:3px solid #79916e;line-height:1.5}}.cc-points dt{{font-weight:800}}.cc-points dd{{margin:0}}
.cc-source{{display:flex;gap:.2rem 1.25rem;flex-wrap:wrap}}.cc-note{{font-size:.9rem;color:#4c624f}}.cc-callout{{background:#dfe7d4;color:#253f3a;padding:.9rem 1rem;border-radius:.6rem;border-left:4px solid #3a6454}}
.cc-ledger footer{{background:#e9ebd7;color:var(--ink);margin:0;padding:.85rem 1rem}}.cc-ledger footer p{{color:inherit;font-size:.94rem;line-height:1.6}}
.cc-guide a:focus-visible{{outline:3px solid #946a32;outline-offset:3px}}
@media(max-width:730px){{.cc-mast,.cc-checks{{grid-template-columns:1fr}}.cc-mast-text{{padding:1rem}}.cc-cover{{aspect-ratio:2.58;object-fit:cover}}}}
@media(max-width:460px){{.cc-route{{grid-template-columns:1fr}}}}
</style>
<article class="cc-guide" aria-labelledby="cc-title">
<header class="cc-mast"><div class="cc-mast-text">
<p class="cc-trail"><a href="{u('games/carcassonne/')}">カルカソンヌの作品情報</a> ／ 遊び方</p>
<p class="cc-kicker">石の街と野道 / カルカソンヌ21 日本語版</p><h1 id="cc-title">カルカソンヌの遊び方</h1>
<p class="cc-lead">たった一枚の地図が、だれかの道を完成させる。</p>
<p class="cc-meta">2〜5人 ・ 約35分 ・ 7歳以上</p></div>
<img class="cc-cover" src="{asset('rules/carcassonne-walled-hills.webp')}" width="1120" height="488" decoding="async" alt="森を抜けた道が丘の上の石造りの街へ伸びる。製品・タイルとは異なるオリジナル挿絵。"></header>
<nav class="cc-toc" aria-label="このページの目次"><a href="#cc-setup">準備</a><a href="#cc-turn">手番</a><a href="#cc-join">道の実例</a><a href="#cc-score">得点</a><a href="#cc-end">最後の得点</a></nav>
<div class="cc-ledger">
<section id="cc-setup"><p class="cc-kicker">01 / 地図の出発点</p><h2>中央に、最初のタイルを一枚</h2>
<p>ここではカルカソンヌ21の基本を扱います。川と修道院長の追加ルールは使いません。スタートタイルを表向きに置き、残りの基本タイルを混ぜて伏せます。自分の色のコマ（ミープル）は、1個を得点板の0に、7個を手元に。</p></section>
<section id="cc-turn"><p class="cc-kicker">02 / ひと手番</p><h2>つなぐ。置くなら一つ。完成を数える。</h2>
<ol class="cc-checks"><li><strong>タイルを1枚引く。</strong><br>回転しても構いません。すでにあるタイルと辺で接し、接する辺すべてで道・街・草原がつながる向きに置きます。</li>
<li><strong>今置いたタイルに、コマを最大1個。</strong><br>置かなくても構いません。つながっている同じ地形に自分か相手のコマがあれば、そこには置けません。</li>
<li><strong>完成した地形を得点に。</strong><br>今の手番の人に限らず、そこにコマがある人が対象です。得点に使ったコマは手元へ戻します。</li></ol>
<p class="cc-note">引いたタイルをどこにも置けない場合は箱に戻し、別の1枚を引きます。</p></section>
<section id="cc-join"><p class="cc-kicker">03 / 一本道の実例</p><h2>相手の一枚で、自分の道が完成する</h2>
<div class="cc-route"><figure>{road_map(False)}<figcaption><strong>置く前。</strong> ひし形は自分のコマ。右端が開いているので、まだ得点はありません。</figcaption></figure>
<figure>{road_map(True)}<figcaption><strong>置いたあと。</strong> 右の終点までつながり、道が完成。自分は3点を得て、ひし形のコマを回収します。</figcaption></figure></div>
<p class="cc-callout"><strong>相手の道に直接割り込むのは不可。</strong> ただし別々の道にそれぞれコマがいたあとで、両方の道がつながるのは合法です。完成時には最多の人が全点。同数で最多なら、並んだ人がそれぞれ全点を取ります。</p>
<p class="cc-note">図は道とコマの関係を示した模式図です。公式のタイルや盤面ではありません。</p></section>
<section id="cc-score"><p class="cc-kicker">04 / 出口のない形を見つける</p><h2>完成する条件と、その場で入る点</h2>
<dl class="cc-points"><div><dt>道</dt><dd>両端が街・村・修道院などの終点に届くか、輪になれば完成。道を含むタイル1枚につき1点。</dd></div>
<div><dt>街</dt><dd>城壁に囲まれ、内側に穴がなければ完成。街のタイル1枚につき2点、紋章1個につきさらに2点。</dd></div>
<div><dt>修道院</dt><dd>周囲8マスすべてにタイルが置かれたら完成。修道院自身も含めて9点。</dd></div></dl>
<p>街が3枚で紋章が1つなら、完成すると <strong>8点</strong>。早く完成する道でコマを戻すか、長い街にコマを預けるかで、次の手番の選択が変わります。</p></section>
<section id="cc-end"><p class="cc-kicker">05 / 地図ができあがったら</p><h2>最後の1枚の手番まで。残ったコマも数える。</h2>
<p>最後のタイルを置いた人の手番が終わったら、最終得点を計算します。未完成の道はタイル1枚1点。未完成の街は1枚1点、紋章1個につき1点なので、先の3枚＋紋章1つの街なら <strong>4点</strong>。修道院は自身と周囲の置かれたタイルを1枚1点で数えます。合計点が最も高い人の勝ちです。</p>
<p class="cc-note">草原に置く遊び方を採用する場合、草原のコマは途中で戻りません。終了時に同じ草原が接する完成した街1つにつき3点。道や街で分かれた草原は別々に数え、同じ草原で同じ街を重ねて数えません。複数人のコマがいる草原では、最多の人が得点し、最多同数なら各自に全点が入ります。最初は草原を使わず、慣れてから足しても楽しめます。</p></section>
<footer><p class="cc-kicker">版と一次資料</p>
<p>国内版の人数・年齢・時間はメビウスゲームズ、手番と得点は原版の説明書で確認。J版の日本の名所タイルなどは、このページの例には含めていません。</p>
<div class="cc-source"><a href="{MOEBIUS}">メビウスゲームズの製品情報</a><a href="{RULEBOOK}">原版ルールPDF（英語）</a><a href="{FIELDS}">草原の補足ルール（英語）</a><a href="{u('games/carcassonne/')}">作品情報へ戻る</a></div></footer>
</div></article>''', PATH)
