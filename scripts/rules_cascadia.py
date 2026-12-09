"""A field notebook for drafting, wildlife, and continuous habitats."""
PATH = "guides/rules/cascadia/"
JP = "https://cmonjapan.shop/products/cascadia"
RULES = "https://www.alderac.com/wp-content/uploads/2025/04/Cascadia_BaseGame_Rulebook_Optimized.pdf"


def watershed():
    forest = ((48,66),(102,66),(156,66),(252,66))
    plots = []
    for i,(x,y) in enumerate(forest):
        plots.append(f'<g transform="translate({x} {y})"><path d="M-27 -15 0 -30l27 15v30L0 30l-27-15Z" fill="{"#2e6456" if i<3 else "#658365"}" stroke="#173b35" stroke-width="1.5"/><path d="m-13 8 7-13 7 13H-13m15 0 8-16 8 16Z" fill="#ecd99c"/></g>')
    return f'''<svg viewBox="0 0 303 124" class="cas-map" role="img" aria-label="辺でつながる森3枚と、離れた森1枚。最長の森は3枚。">
    <rect width="303" height="124" rx="8" fill="#e7ebdb"/>
    <rect x="12" y="29" width="182" height="74" rx="19" fill="#d1dfcd" stroke="#446453" stroke-dasharray="4 3"/>
    {"".join(plots)}
    <path d="M200 66h13m10 0h4" stroke="#78593c" stroke-width="2" stroke-linecap="round"/>
    </svg>'''


def render_cascadia_rules(shell, u, asset):
    return shell("カスカディアの遊び方｜水辺と森をつなぐ2層のパズル",
        "カスカディア基本セットの遊び方。地形と動物を選ぶ手番、自然トークン、つながった地形の得点を図で紹介。", f'''
<style>
.cas{{--ink:#233d37;--muted:#496559;--paper:#f7f4e8;--rule:#b8c3ad;color:var(--ink);background:var(--paper);max-width:69rem;margin:auto;border-radius:1.2rem;overflow:hidden;border:1px solid #b2bea8}}
.cas a{{color:#145949;text-underline-offset:.17em}}.cas a:focus-visible{{outline:3px solid #9f5530;outline-offset:3px}}
.cas-hero{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);background:#1d3d37;color:#fff4d4;align-items:stretch}}
.cas-mast{{padding:clamp(1rem,4.2vw,3rem);align-content:center}}.cas-mast a{{color:#f5e4b6}}.cas-mast h1{{color:#fff3d1;font-size:clamp(2rem,4vw,3.6rem);line-height:1.1;letter-spacing:-.065em;margin:.3rem 0 .65rem}}
.cas-trail{{font-size:.83rem;margin:0 0 1rem}}.cas-field{{font-size:.73rem;letter-spacing:.13em;font-weight:800;color:#f0d496;margin:0}}
.cas-blurb{{line-height:1.6;margin:.45rem 0}}.cas-meta{{font-size:.84rem;color:#f4dda7;font-weight:800;margin:.5rem 0 0}}
.cas-panorama{{display:block;width:100%;height:100%;min-height:15rem;object-fit:cover;object-position:57% 52%}}
.cas-nav{{display:flex;flex-wrap:wrap;gap:0 1.15rem;background:#e4eadb;padding:.3rem clamp(1rem,4.1vw,3rem)}}.cas-nav a,.cas footer a{{display:inline-flex;align-items:center;min-height:44px;font-weight:750}}
.cas-body{{padding:clamp(.9rem,4vw,3.15rem);display:grid;gap:1.35rem}}
.cas-body section,.cas footer{{min-width:0;border-top:1px solid var(--rule);padding-top:.82rem;scroll-margin-top:108px}}.cas h2{{margin:.2rem 0 .55rem;color:#244d40;line-height:1.24}}.cas-body p,.cas-body li{{line-height:1.65}}
.cas-tag{{font-weight:850;font-size:.73rem;color:var(--muted);letter-spacing:.095em;margin:0}}
.cas-routes{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.65rem;margin:.8rem 0}}.cas-routes div{{background:#e6ebdf;border-top:4px solid #3b6a5b;padding:.65rem .8rem}}.cas-routes div+div{{background:#f1e7ce;border-color:#926137}}.cas-routes p{{margin:.22rem 0;font-size:.92rem}}
.cas-score{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1.1rem;align-items:center;border:1px solid var(--rule);border-radius:.65rem;padding:.8rem;background:#eef0e1}}.cas-score p{{margin:0}}.cas-map{{width:100%;height:auto;display:block}}.cas-note{{font-size:.83rem;color:#4b6155}}.cas-source{{display:flex;flex-wrap:wrap;gap:0 1rem}}
@media(max-width:670px){{.cas-hero,.cas-score{{grid-template-columns:1fr}}.cas-panorama{{height:auto;min-height:0;aspect-ratio:2.4/1}}.cas-routes div{{padding:.55rem}}}}
</style>
<article class="cas" aria-labelledby="cas-title">
<header class="cas-hero"><div class="cas-mast">
<p class="cas-trail"><a href="{u('games/cascadia/')}">カスカディアの作品情報</a> ／ 遊び方</p>
<p class="cas-field">太平洋岸北西部 / フィールドノート</p>
<h1 id="cas-title">カスカディア<br>の遊び方</h1>
<p class="cas-blurb">川をつなげたい。でも、この一手はクマを置くほうがいい？</p>
<p class="cas-meta">基本セット / 1〜4人 / 30〜45分目安</p>
</div><img class="cas-panorama" src="{asset('rules/cascadia-watershed.webp')}" width="1140" height="475" decoding="async" alt="北西部をイメージした手描き調のオリジナル風景。川と針葉樹の森が続き、山の手前を鳥が飛ぶ。製品・タイルとは異なるオリジナル挿絵。"></header>
<nav class="cas-nav" aria-label="遊び方の目次"><a href="#cas-setup">準備</a><a href="#cas-turn">一手の流れ</a><a href="#cas-nature">自然トークン</a><a href="#cas-corridor">地形の得点</a><a href="#cas-end">勝敗</a></nav>
<div class="cas-body">
<section id="cas-setup"><p class="cas-tag">01 / 調査を始める</p><h2>テーブル中央に4組、それぞれの前に最初の地形</h2>
<p>各自に初期地形タイルを1枚。動物ごとの得点カードを1枚ずつ、計5枚公開します。地形タイルは人数に応じて2人43枚、3人63枚、4人83枚を使います。</p>
<p>場に地形タイル4枚を表にして並べ、袋から動物トークンを1個ずつ合わせます。最近このゲームに登場する動物を見た人から始め、時計回りに進めます。各手番で地形と動物を1組選びます。</p></section>
<section id="cas-turn"><p class="cas-tag">02 / 二つの行き先</p><h2>セットで取って、別々に置く</h2>
<div class="cas-routes"><div><strong>地形：空いている外周へ</strong><p>いまの地形のどれかと一辺を接して置きます。向きを変えても、辺の地形が一致しなくても構いません。</p></div><div><strong>動物：同じ印のある空き地へ</strong><p>今回のタイルでなくても、同じ動物の印があり、まだ動物がいない自分のタイルなら置けます。</p></div></div>
<p>たとえば、川を伸ばせるタイルとクマの組を取ります。川は地図の端へ。クマは前からある森のクマ印へ。この一手で、川のつながりとクマの得点条件を同時に狙えます。</p>
<p>動物を置かないときは袋に戻します。次の地形を出せる間は、手番の終わりに空いた枠だけを補充します。場に同種の動物が4個なら選ぶ前に交換が必須。3個ならその手番に一度だけ、その3個を交換できます。</p></section>
<section id="cas-nature"><p class="cas-tag">03 / 別々の組から取る</p><h2>自然トークン1個で、欲しかった組み合わせに</h2>
<p>自然トークンの印がある地形に、対応する動物を置くともらえます。使うと場の好きな地形と好きな動物を組み合わせるか、場の動物を好きな数だけ交換できます。</p>
<p>地形を置いただけではもらえません。使わずに残した自然トークンは最後に1個1点です。</p></section>
<section id="cas-corridor"><p class="cas-tag">04 / 地図を読む</p><h2>森が4枚あっても、つながりが3枚なら森は3点</h2>
<div class="cas-score">{watershed()}<div><p><strong>つながった森3枚 ＋ 離れた森1枚 → 最長の森は3点。</strong> 各地形で、同じ地形の辺がつながる最大のまとまりだけを数えます。</p><p class="cas-note">森の基本点だけの例。最長地形のボーナスや動物の点は別に数えます。実物とは異なる模式図です。</p></div></div></section>
<section id="cas-end"><p class="cas-tag">05 / 調査のまとめ</p><h2>20手ずつで終わり、動物と地形の両方を採点</h2>
<p>動物カード5枚の得点、各地形の最大のまとまり、人数別の地形ボーナス、残った自然トークンを合計します。2人なら地形ごとに、最長が大きい人に2点、同じ長さなら両者に1点。動物の得点条件は使うカードで変わります。最大得点の人が勝者。同点なら残した自然トークンが多い人、それも同じなら同点勝利です。</p>
<p>基本セットには1人ルールもあります。ここでは2〜4人の対戦を説明しており、ソロの場の更新や拡張ルールは含めていません。</p></section>
<footer><p class="cas-tag">版と出典</p><p>ケンビル日本語版の基本セットを対象に、ルール本体は原版出版社の基本セット説明書で確認しました。</p>
<div class="cas-source"><a href="{RULES}">AEGの基本セット説明書（PDF）</a><a href="{JP}">ケンビル日本語版の製品情報（CMON Japan）</a><a href="{u('games/cascadia/')}">作品情報へ戻る</a></div>
</footer></div></article>''', PATH)
