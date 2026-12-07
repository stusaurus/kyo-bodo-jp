"""Static editorial guide, checked against Möbius and the publisher's leaflet."""
from pathlib import Path
PATH = "guides/rules/geister/"
MOBIUS = "https://mobiusgames.shop-pro.jp/?pid=144929015"
LEAFLET = "https://www.goblins.net/files/downloads/Geister_Multilingual_Rules.pdf"
ART = (Path(__file__).resolve().parents[1] / "assets/rules/geister-lantern-passage.svg").read_text(encoding="utf-8")
CSS = """
.gs-guide{--gs-ink:#292642;--gs-mute:#504966;max-width:970px;margin:auto;color:var(--gs-ink);line-height:1.68}
.gs-guide :is(h1,h2,p,figure){margin:0}.gs-guide a{color:#493a69;text-underline-offset:.2em}
.gs-cover{background:#202238;color:#f6eddb;border-radius:16px;overflow:hidden}
.gs-cover svg{display:block;width:100%;height:auto}.gs-cover figure{position:relative}
.gs-cover figcaption{position:absolute;bottom:0;right:0;background:#272b42;color:#f6eddb;padding:2px 6px;font-size:.7rem}
.gs-intro{padding:16px clamp(14px,4vw,35px) 15px}.gs-intro h1{font-size:clamp(25px,4.5vw,43px);line-height:1.21;color:#ffedcf;margin:5px 0 8px}
.gs-intro h1 span{display:inline-block}.gs-intro p{color:#f2dfc6}.gs-small{font-size:.84rem;font-weight:700}
.gs-nav{display:flex;flex-wrap:wrap;gap:0 15px;border-bottom:1px solid #b3a8bc;padding:0 7px}
.gs-nav a,.gs-return{display:inline-flex;min-height:44px;align-items:center;font-weight:700}
.gs-guide section{margin:26px 0 0;scroll-margin-top:100px}.gs-guide h2{font-size:clamp(22px,3.8vw,32px);line-height:1.32;margin:4px 0 10px}
.gs-guide section p+p{margin-top:7px}
.gs-cases{display:grid;grid-template-columns:1fr 1fr;background:#eeeaf4;border-block:2px solid #b1a5c9}
.gs-cases header{grid-column:1/-1;padding:14px clamp(13px,3vw,24px)}
.gs-case{background:#f5eff9;padding:13px clamp(14px,3vw,22px);border-top:1px solid #bcb0cc}
.gs-case:nth-of-type(2){border-left:1px solid #bcb0cc;background:#faefe5}
.gs-move{min-height:49px;display:flex;align-items:center;gap:4px;margin:8px 0}.gs-move i{display:grid;place-content:center;min-width:2.45rem;min-height:2.1rem;border:1px solid #9e92ab;background:#f8f5ff;color:#322d50;font-style:normal;font-size:.81rem;font-weight:750}.gs-move i:nth-child(2){border-left:0;margin-left:-4px}.gs-move .gs-caught{background:#d9e4ef;color:#294a65;border-color:#7590a5}.gs-case:nth-of-type(2) .gs-caught{background:#f3d4c5;color:#673326;border-color:#995f55}.gs-move em{font-style:normal;padding:0 5px;color:#685074}.gs-case b{font-size:.84rem;color:#675269}.gs-case h3{margin:5px 0;font-size:1.03rem}.gs-case p{font-size:.92rem}
.gs-case .gs-effect{display:inline-flex;padding:2px 8px;margin-top:10px;border:1px solid #62566e;border-radius:4px;color:#2b2f47;background:#eeedf7;font-weight:780}
.gs-case:nth-of-type(2) .gs-effect{background:#f4d9ca;border-color:#805a55;color:#632d2a}
.gs-guide footer p{color:var(--gs-ink);font-size:.9rem}.gs-guide footer{background:none;color:var(--gs-ink);font-size:.9rem}.gs-cases footer{grid-column:1/-1;padding:10px 13px 4px;background:#f0ecf6}
.gs-escape{background:#f5eee2;border-left:4px solid #a38068;padding:12px 14px}
.gs-source{border-top:1px solid #c4b9cb;margin-top:22px;padding-top:6px}
@media(max-width:600px){.gs-cases{grid-template-columns:1fr}.gs-case:nth-of-type(2){border-left:none}.gs-cover figcaption{position:static;text-align:right}}
"""
def render_geister_rules(shell,u,asset):
    return shell("ガイスターの遊び方｜取った駒で勝ち負けが逆転する", "ガイスターの準備、1マスの動かし方、3通りの勝ち方を静かな夜のイラストと実例で紹介します。", f"""
<article class="gs-guide" aria-labelledby="gs-title">
<header class="gs-cover"><div class="gs-intro"><span class="gs-small">月夜の路地で、正体を読もう</span><h1 id="gs-title"><span>ガイスター</span><span>の遊び方</span></h1>
<p>逃げるおばけを取る。それが相手の狙いかもしれません。</p><p class="gs-small">2人専用・20分・10歳以上<br>メビウスゲームズの案内に準拠</p></div>
<figure>{ART}<figcaption>当サイト独自のイメージイラスト</figcaption></figure></header>
<nav class="gs-nav" aria-label="ガイスター目次"><a href="#gs-turn">準備・手番</a><a href="#gs-capture">取り合いの例</a><a href="#gs-exit">出口と勝敗</a></nav>
<section id="gs-turn"><span class="gs-small">01 ／ 自分にだけ見える印</span><h2>良い4体、悪い4体。並べ方は秘密</h2>
<p>それぞれ良いおばけ4体（青い印）と悪いおばけ4体（赤い印）を、自分側の指定された8マスに並べます。印は自分側に向け、相手からは見えないようにします。</p>
<p>交互に、自分のおばけを1体だけ前後左右のいずれかへ1マス動かします。斜めには動けません。移動先に相手のおばけがいたら取り、相手の手番になります。</p></section>
<section id="gs-capture" class="gs-cases"><header><span class="gs-small">02 ／ 見えている位置は同じ</span><h2>最後の1体を取る。勝つのはどっち？</h2>
<p>その種類をすでに3体取っていて、次の1体が4体目だった場合を比べます。</p></header>
<figure class="gs-case"><b>取ったあとに印がわかる</b><h3>相手の良いおばけ、4体目</h3><div class="gs-move" role="img" aria-label="自分の駒を隣の相手の駒へ。取って良いおばけと判明"><i aria-hidden="true">自分</i><i aria-hidden="true">？</i><em aria-hidden="true">→</em><i class="gs-caught" aria-hidden="true">良い4体目</i></div><p>相手の良いおばけを取り切りました。</p><span class="gs-effect">取ったあなたの勝ち</span></figure>
<figure class="gs-case"><b>同じ1マスでも、逆の結果</b><h3>相手の悪いおばけ、4体目</h3><div class="gs-move" role="img" aria-label="自分の駒を隣の相手の駒へ。取って悪いおばけと判明"><i aria-hidden="true">自分</i><i aria-hidden="true">？</i><em aria-hidden="true">→</em><i class="gs-caught" aria-hidden="true">悪い4体目</i></div><p>相手は悪いおばけを全部取らせました。</p><span class="gs-effect">取らせた相手の勝ち</span></figure>
<footer><p>取る方は「なぜそこにいる？」と考える。取らせたい方は「どう動けば大事な駒に見える？」と考える。正体が伏せられているからこその読み合いです。</p><a class="gs-return" href="{u('scenes/two-player/')}#experience-geister">2人で遊ぶ候補に戻る</a></footer></section>
<section id="gs-exit" class="gs-escape"><span class="gs-small">03 ／ 取らずに終える道</span><h2>良いおばけを、相手側の角から外へ</h2>
<p>相手側の角にある出口を使い、自分の良いおばけ1体を盤の外へ出せば勝ちです。角に着いただけでは勝ちではありません。悪いおばけではこの勝ち方はできません。</p>
<p>相手の良い4体を取る、自分の悪い4体を取らせる、相手側の出口から自分の良い1体を出す。どれかを満たした時点で決着します。</p></section>
<footer class="gs-source"><a class="gs-return" href="{u('games/geister/')}">ガイスターの商品情報に戻る</a><p>出典：<a href="{MOBIUS}">メビウスゲームズの商品情報・遊び方</a>／<a href="{LEAFLET}">Schmidt Spieleの多言語ルール（版元資料）</a>。挿絵は当サイト制作のイメージで、公式の盤や駒ではありません。</p></footer></article>""", PATH, extra=f"<style>{CSS}</style>")
