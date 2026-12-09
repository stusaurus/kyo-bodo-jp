"""Original field-notebook guide for the Arclight Japanese base edition."""
PATH = "guides/rules/wingspan/"
JP = "https://arclightgames.jp/product/437byw/"
RULES = "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1217910/manuals/Core_Game_Rules.pdf?t=1578504733#page=4"


def render_wingspan_rules(shell, u, asset):
    return shell(
        "ウイングスパンの遊び方｜鳥が増えると、一手はどう変わる？",
        "ウイングスパン完全日本語版の基本セット。1〜5人・40〜70分・10歳以上。森林・草原・湿地の違い、右から左の連鎖、4ラウンドの得点を観察ノート風のオリジナル図で紹介。",
        f"""
<style>
.wn-notebook{{max-width:66rem;margin:auto;color:#242f2d;background:#f8f5e9;border:1px solid #d2ccb6}}
.wn-cover{{display:grid;grid-template-columns:1.07fr .93fr;align-items:stretch;background:#e9eddd}}
.wn-plate{{margin:0;background:#1f3d39;color:#ffefda;display:flex;flex-direction:column;justify-content:center}}
.wn-plate img{{width:100%;height:auto;display:block;aspect-ratio:4/3;object-fit:cover}}
.wn-plate figcaption{{padding:.44rem .85rem;font-size:.79rem;line-height:1.4}}
.wn-title{{padding:clamp(1.05rem,4vw,2.9rem);align-self:center;min-width:0}}
.wn-mark{{letter-spacing:.16em;text-transform:uppercase;color:#465b4b;font-size:.78rem;font-weight:800;line-height:1.5}}
.wn-title h1{{font:700 clamp(1.85rem,4.6vw,3.35rem)/1.17 Georgia,"Noto Serif CJK JP",serif;color:#233e35;margin:.3em 0;overflow-wrap:anywhere}}
.wn-title p{{margin:.6rem 0;line-height:1.65}}
.wn-spec{{display:flex;flex-wrap:wrap;gap:.3rem .78rem;font-weight:750;color:#344539}}.wn-spec span{{white-space:nowrap}}
.wn-jump{{display:flex;flex-wrap:wrap;gap:0 1.4rem;background:#233e35;color:#fff5dc;padding:0 clamp(.86rem,3.6vw,2.3rem)}}
.wn-notebook .wn-jump a,.wn-notebook .wn-refs a{{display:inline-flex;align-items:center;min-height:44px;text-underline-offset:.24em}}.wn-notebook .wn-jump a{{color:#ffefd4}}
.wn-notebook a:focus-visible{{outline:3px solid #b76e37;outline-offset:3px}}
.wn-body{{max-width:52rem;margin:auto;padding:clamp(.90rem,3vw,2.35rem)}}
.wn-body section{{scroll-margin-top:7rem;margin:0 0 1.52rem;border-bottom:1px solid #cec9b4;padding-bottom:1.1rem}}
.wn-body h2{{font-size:clamp(1.3rem,3.7vw,1.85rem);line-height:1.37;margin:.35em 0;color:#203a35}}
.wn-body p,.wn-body li{{line-height:1.68;margin:.43rem 0}}
.wn-field{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:1rem 0;border:1px solid #babca8}}
.wn-field div{{padding:.8rem .82rem;min-width:0}}.wn-field div:nth-child(1){{background:#d9e4d3}}.wn-field div:nth-child(2){{background:#eee5c5}}.wn-field div:nth-child(3){{background:#d5e3e1}}
.wn-field dt{{font-weight:800;color:#273e35}}.wn-field dd{{margin:.28rem 0;line-height:1.6}}
.wn-wetland{{margin:1rem 0;background:#e5eeea;border-top:4px solid #3d6962;padding:.85rem .91rem}}
.wn-wetland figcaption{{font-weight:800;color:#203e38;line-height:1.4}}
.wn-trail{{display:block;width:100%;max-width:29rem;margin:.48rem auto .12rem;height:auto}}
.wn-flight{{margin:.85rem 0 .5rem;padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.65rem}}
.wn-flight li{{margin:0;min-width:0;padding:.68rem;background:#fbf9ee;border-bottom:3px solid #6c8f78;border-radius:2px}}
.wn-flight b{{display:block;color:#35594e;font-size:.88rem}}
.wn-flight strong{{display:block;margin:.26em 0;color:#253d3a}}
.wn-caution{{background:#ece8d3;padding:.6rem .72rem;color:#493d30;border-left:3px solid #97663e}}
.wn-refs{{display:flex;flex-wrap:wrap;gap:0 1rem}}.wn-refs a{{color:#244e42}}
@media(max-width:650px){{.wn-cover{{grid-template-columns:1fr}}.wn-plate img{{height:clamp(162px,52vw,310px);object-position:52% 42%}}.wn-title h1{{font-size:clamp(1.65rem,6.6vw,2.55rem)}}.wn-flight{{grid-template-columns:1fr;gap:.38rem}}.wn-field{{grid-template-columns:1fr}}.wn-field div{{display:grid;grid-template-columns:4.25rem 1fr;gap:.6rem;align-items:baseline;padding:.47rem .63rem}}}}
</style>
<article class="wn-notebook">
<header class="wn-cover">
<div class="wn-title"><p class="wn-mark">Habitat notes / 生息地の観察帖</p><h1>ウイングスパンの遊び方</h1><p>鳥を呼ぶだけじゃない。湿地に迎えた鳥が、次にカードを引く一手を変えてくれます。</p><p class="wn-spec"><span>完全日本語版・基本セット</span><span>1〜5人</span><span>40〜70分</span><span>10歳以上</span></p></div>
<figure class="wn-plate"><img class="wn-marsh-art" src="{asset('rules/wingspan-reed-observatory.webp')}" width="1056" height="792" decoding="async" alt="朝もやの湿地で枝にとまる鳥を描いたオリジナル挿絵。商品画像や実際のカードではありません。"><figcaption>朝の水辺を描いたオリジナル挿絵。ゲームのカード・個人ボードとは別の絵です。</figcaption></figure>
</header>
<nav class="wn-jump" aria-label="遊び方の目次"><a href="#wn-habitat">準備と三つの生息地</a><a href="#wn-chain">湿地での一手</a><a href="#wn-rounds">4ラウンドと得点</a></nav>
<div class="wn-body">
<section id="wn-habitat"><h2>鳥と餌。最初にどちらを残す？</h2><p>対人戦では、鳥カード5枚、餌5種を1個ずつ、ボーナスカード2枚を受け取ります。残す鳥1枚につき餌を1個戻し、ボーナスカードは1枚を選びます。まずは、その鳥を呼ぶ餌が手元に残るかを見ます。</p><p>自分の番では<strong>四つの行動から一つ</strong>。鳥を出すか、次の三つの生息地から一つを選びます。</p>
<dl class="wn-field"><div><dt>森林</dt><dd>餌箱から餌を得る</dd></div><div><dt>草原</dt><dd>すでにいる鳥に産卵させる</dd></div><div><dt>湿地</dt><dd>鳥カードを引く</dd></div></dl>
<p>鳥を出すときは対応する生息地の左端の空き枠へ。必要な餌と、その列に指定された卵を払います。このとき、同じ列の鳥の能力を順に使うわけではありません。</p></section>
<section id="wn-chain"><h2>カードを引いたら、湿地の右の鳥から戻る</h2>
<figure class="wn-wetland"><figcaption>一手の図解：湿地に鳥が2羽いて、次の空き枠に「鳥カード2枚」の印がある場合</figcaption>
<svg class="wn-trail" viewBox="0 0 328 92" role="img" aria-label="右端の空き枠で2枚引き、すぐ左の鳥、さらに左の鳥へと進む">
<title>湿地の能力は右から左へ</title>
<path d="M51 61H274" fill="none" stroke="#91a59a" stroke-dasharray="3 5"/>
<path d="M230 44h-42m0 0 7-5m-7 5 7 5m-59-5H94m0 0 7-5m-7 5 7 5" fill="none" stroke="#40675e" stroke-width="2" stroke-linecap="round"/>
<g fill="#467064" stroke="#253f39" stroke-linecap="round" stroke-linejoin="round">
<path d="M37 54q5-14 22-15l8-9 8 1 6 5-9 3q-6 15-27 15l-8 4 2-4Z"/><path d="M45 47q6-3 12-4m2 11-3 6m-9-7-1 7" fill="none"/>
<path d="M141 52q4-12 19-13l8-10 9 1 7 6-9 3q-6 13-20 15l-16 3 4-4Z" fill="#6b805a"/><path d="M149 47q8-4 13-3m-1 10-2 6m-8-7-1 7" fill="none"/>
</g>
<g fill="#fbf6e4" stroke="#5c7d72" stroke-width="1.5"><path d="M250 42l7-13 18 2-7 13Z"/><path d="M260 49l7-13 18 2-7 13Z"/></g>
<g font-size="12" fill="#2a473e" text-anchor="middle" font-weight="700"><text x="58" y="82">③ 左の鳥</text><text x="164" y="82">② 右の鳥</text><text x="270" y="82">① 2枚引く</text></g>
</svg>
<ol class="wn-flight"><li><b>01｜今の行動</b><strong>左端の空き枠で、まず2枚引く</strong>表向きの候補か山札から選びます。</li><li><b>02｜空き枠のすぐ左</b><strong>右の鳥へ</strong>茶色の発動時能力があれば、その条件を確認。使わなくても構いません。</li><li><b>03｜さらに左</b><strong>左の鳥へ</strong>こちらも同じ。森林・草原の鳥はこの手番の連鎖に入りません。</li></ol>
<p class="wn-caution">図は手順の順番だけを描いたものです。鳥の種類や効果はカードごとに異なります。</p></figure>
<p>湿地を育てると、カードを引く一手の内容が変わります。ただし餌や卵が不足すると、手に入れた鳥を出せません。どの生息地を先に使うかが悩みどころです。</p></section>
<section id="wn-rounds"><h2>使える手番は、8回から5回へ</h2><p>全員が行動コマを使い切ると、ラウンドの目標を得点にします。その目標の記録にコマ1個を使うため、各人の手番数は4ラウンドで<strong>8 → 7 → 6 → 5</strong>。鳥が増えるほど、少ない一手で何ができるかが変わります。</p>
<p>最後に鳥カードの点、ボーナスカード、ラウンド目標、鳥に残った卵、鳥の上に蓄えた餌と鳥の下に差し込んだカードを集計し、合計が高い人が勝ちます。1人のときは同梱のオートマ説明書を参照してください。</p>
<p>この解説は基本セットの対人戦。『東洋の翼』のつがい・群鳥モードや『大洋の翼』の追加ルールは含めません。</p>
<div class="wn-refs"><a href="{JP}">アークライト：日本語基本セット</a><a href="{RULES}">基本ルール原典（英語PDF）</a><a href="{u('games/wingspan/')}">作品情報に戻る</a></div></section>
</div></article>""",
        PATH,
    )
