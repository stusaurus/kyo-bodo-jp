"""The 2024 Boost edition: editorial depth chart, no official assets or trial."""
PATH = "guides/rules/deep-sea-adventure-boost/"
JP = "https://oinkgames.com/ja/games/analog/deep-sea-adventure-boost/"
ORIGINAL = "https://oinkgames.com/ja/games/analog/deep-sea-adventure/"


def render_deep_sea_boost_rules(shell, u, asset):
    return shell("海底探険 深版の遊び方｜空気を使う一手を図解",
    "オインクゲームズの海底探険 深版。共有の空気、通常の2個選択とブーストの違い、財宝を持って引き返す判断を図解。", f"""
<style>
.db-dive{{margin:auto;max-width:66rem;color:#eaf9f6;background:#081e2e;border:1px solid #456575}}
.db-cover{{display:grid;grid-template-columns:4fr 5fr;min-height:20rem;align-items:center;background:#113648}}
.db-cover-text{{padding:clamp(1rem,4vw,3rem)}}.db-cover h1{{color:#f7fff7;font-size:clamp(1.5rem,4.6vw,3.2rem);line-height:1.22;margin:.5rem 0}}
.db-cover h1 span{{display:block;font-size:.62em;margin-top:.32rem}}.db-cover p{{line-height:1.55}}
.db-art{{display:block;width:100%;height:100%;object-fit:cover;min-height:0}}
.db-eyebrow{{font-size:.74rem;letter-spacing:.1em;color:#b5d1a7;font-weight:800}}
.db-nav,.db-ref{{display:flex;flex-wrap:wrap;column-gap:1.3rem;background:#0a2738;padding:0 clamp(.9rem,5vw,2.5rem)}}
.db-dive a{{color:#acf2de;text-decoration:underline;text-underline-offset:.2em}}.db-nav a,.db-ref a{{min-height:44px;display:inline-flex;align-items:center}}
.db-nav a:nth-child(3){{display:inline-flex}}.db-dive a:hover{{color:#ffdf9e}}
.db-dive a:focus-visible{{outline:3px solid #ffe6a1;outline-offset:2px}}
.db-log{{max-width:49rem;margin:auto;padding:clamp(.9rem,4vw,2.7rem)}}.db-log p,.db-log li{{line-height:1.72}}
.db-log h2{{font-size:clamp(1.16rem,3.8vw,2rem);line-height:1.34;color:#effff7;margin:1.4rem 0 .65rem}}.db-log section{{scroll-margin-top:7rem}}
.db-steps{{padding-left:1.4rem}}.db-steps li::marker{{color:#ffd991;font-weight:800}}
.db-steps li{{margin:.64rem 0}}
.db-board{{margin:1.1rem 0;background:#112f3d;border-top:2px solid #95d7cd}}
.db-math{{white-space:nowrap;font-variant-numeric:tabular-nums}}
.db-board figcaption{{padding:.85rem;font-size:.85rem;border-bottom:1px solid #44606d;color:#dbf6ec}}
.db-ledger{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.55rem;padding:0 .85rem;margin:1rem 0 .65rem}}
.db-ledger span{{background:#203e4e;border:1px solid #54747e;display:grid;place-items:center;padding:.45rem;font-size:.78rem}}
.db-ledger b{{font-size:1.35rem;color:#ffeec6}}
.db-compare{{display:grid;grid-template-columns:1fr 1fr;gap:.6rem;padding:.8rem}}
.db-compare div{{padding:.65rem;background:#183b4a;border-left:3px solid #82c9c0}}.db-compare div+div{{border-left-color:#ffcd7e}}
.db-compare strong{{display:block;color:#ffdf9e}}.db-compare p{{margin:.28rem 0 0}}
.db-ref{{padding:0;background:none;border-top:1px solid #41606c;margin-top:1.5rem}}
@media(max-width:660px){{.db-cover{{grid-template-columns:1fr;min-height:0}}.db-art{{height:auto;aspect-ratio:2/1}}.db-cover-text{{grid-row:2}}.db-compare{{grid-template-columns:1fr}}}}
</style>
<article class="db-dive">
<header class="db-cover"><div class="db-cover-text"><p class="db-eyebrow">潜水記録・2024年の深版</p><h1>海底探険 深版<span>の遊び方</span></h1><p>もう一つ拾うか、空気があるうちに引き返すか。</p><p>2〜6人・約30分・8歳以上</p></div>
<img class="db-art" src="{asset('rules/deep-sea-boost-dive-log.svg')}" width="960" height="480" decoding="async" alt="深い海へ続く潜航灯と海底の段差を描いた独自の観測図。実物のコンポーネントや商品画像ではありません。"></header>
<nav class="db-nav" aria-label="遊び方の目次"><a href="#db-turn">潜る前に</a><a href="#db-boost">同じ目を図で比較</a><a href="#db-return">持ち帰ると得点</a></nav>
<div class="db-log"><section id="db-turn"><h2>空気は全員で一つ、得点はそれぞれ</h2><p>潜水艦から財宝を深さの順に一列に並べ、探険家は同じ潜水艦から出発します。深いほど高い財宝を狙えますが、持ちすぎるほど帰りに使える空気が減ります。空気を共有しても、勝敗は個人で競います。</p>
<ol class="db-steps"><li><strong>残りの空気を確認：</strong>持っている財宝の分だけ共有の空気が減ります。</li><li><strong>深く進むか引き返すかを考える：</strong>先に帰る方向へ向き直れば、その後は潜水艦へ向かいます。</li><li><strong>深版のダイスを振る：</strong>通常は3個から2個を選び、ブーストするときは振る前に決めます。</li><li><strong>止まった場所を調べる：</strong>財宝を拾えば得点の候補になりますが、持ったままではまだ得点になりません。</li></ol></section>
<section id="db-boost"><p class="db-eyebrow">潜航メモ・実物のダイスではなく数字で比較</p><h2>同じ「3・3・2」でも、空気1つで合計を8にできる</h2>
<figure class="db-board"><figcaption>出た目の一例。ここではダイスの合計だけを比較します。財宝の重さなどを反映した移動マス数ではありません。</figcaption>
<div class="db-ledger"><span>0・3のみ<b>3</b></span><span>1・3のみ<b>3</b></span><span>1・2のみ<b>2</b></span></div>
<div class="db-compare"><div><strong>通常：合計5か6</strong><p>出た目から2個選ぶ。<span class="db-math">3＋2＝5</span>、または<span class="db-math">3＋3＝6</span>。</p></div><div><strong>ブースト：合計8</strong><p>振る前に宣言し、共有の空気を1つ使う。<span class="db-math">3＋3＋2＝8</span>。</p></div></div></figure>
<p>出た目を見てからブーストには切り替えられません。小さめの合計で手前に止まるか、空気を使って距離を伸ばすか。欲しい財宝の場所と、帰りに足りる空気の両方を見ます。</p></section>
<section id="db-return"><h2>財宝は、潜水艦に持ち帰って初めて得点</h2>
<p>潜ったまま空気が尽きると、その回に持ち帰れなかった財宝は得点にできません。無事に持ち帰った財宝の得点を合計し、最も多い人が勝ちます。「深く進める」と「安全に帰れる」は別の判断です。</p>
<p>この図は『海底探険 深版』の追加ルールです。通常版のダイスで遊ぶときは通常版のルールを使います。重さの処理、拾わない・置き直す場合や終了時の並べ直しなどは同梱説明書を確認してください。</p>
<div class="db-ref"><a href="{JP}">オインクゲームズ：深版の作品情報と追加ルール</a><a href="{ORIGINAL}">版元の通常版との違いを見る</a><a href="{u('games/deep-sea-adventure-boost/')}">作品情報に戻る</a></div></section></div></article>""", PATH)
