"""Original, noninteractive L.A.M.A. Japanese base-game reading guide."""
from pathlib import Path

ART = (Path(__file__).resolve().parent.parent / "assets" / "rules-lama-skytrail.svg").read_text().replace("<svg ", '<svg class="lama-scene" ', 1)

PATH = "guides/rules/lama/"
JP = "https://www.mobius-games.co.jp/Amigo/LAMA.html"
AMIGO = "https://blog.amigo-spiele.de/content/ap/rule/01907-DE-AmigoRule.pdf"
STYLE = """
.lama-guide{--ink:#30251c;--paper:#f7efdc;--clay:#8d462f;--fur:#d6b17d;--moss:#4c573d;max-width:1130px;margin:16px auto 58px;padding:0 clamp(10px,3.7vw,28px);font-size:1rem;line-height:1.68;color:var(--ink)}
.lama-guide *{box-sizing:border-box}.lama-guide :is(h1,h2,h3,figure,p,ol){margin:0}.lama-guide a{color:#783a29;text-underline-offset:.21em}.lama-guide a:focus-visible{outline:3px solid #7d462b;outline-offset:3px}
.lama-head{display:grid;grid-template-columns:minmax(0,.92fr) minmax(0,1.28fr);background:#f3e4ca;border:1px solid #d2b897;border-radius:6px 6px 32px 6px;overflow:hidden;align-items:center}
.lama-head section{padding:clamp(17px,4vw,40px)}.lama-head h1{font-size:clamp(31px,4.5vw,56px);line-height:1.05;margin:.22em 0 .35em}.lama-kicker{font-size:.78rem;font-weight:800;letter-spacing:.11em;color:#793d29}
.lama-scene{display:block;width:100%;height:auto;aspect-ratio:540/290;object-fit:contain}
.lama-nav{display:flex;flex-wrap:wrap;gap:0 19px;border-bottom:2px solid #b48c66}.lama-guide .lama-nav a{min-height:44px;display:inline-flex;align-items:center;font-size:.87rem;font-weight:790}
.lama-leg{margin-top:24px;scroll-margin-top:22px}.lama-guide h2{font-size:clamp(22px,3.4vw,37px);line-height:1.24;margin:6px 0 12px}.lama-leg>p+p{margin-top:8px}
.lama-fork{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:11px;list-style:none;padding:0;margin:14px 0!important}.lama-fork li{padding:12px;border-top:3px solid #936044;background:#f0e5d0}.lama-fork h3{font-size:1.05rem;margin:0 0 4px}
.lama-terrain{background:#e6e7d1;border:1px solid #a5ab85;border-radius:20px 6px 6px 6px;padding:clamp(10px,3vw,22px);margin-top:12px!important}
.lama-trail{display:flex;align-items:center;gap:10px;list-style:none;padding:0;margin:12px 0!important;flex-wrap:wrap}.lama-trail li{min-width:44px;min-height:44px;display:inline-grid;place-items:center;background:#fff6df;border:1px solid #605a42;border-radius:50%;font-weight:780;position:relative;padding:4px 7px}
.lama-trail li+li{margin-left:13px}.lama-trail li+li::before{content:'→';position:absolute;left:-23px;color:#4c573d}
.lama-trail li:nth-child(2){border-radius:10px;background:#5b6244;color:#fff7e9}
.lama-weight{margin-top:14px!important;border:1px solid #986e4a;background:#fbf1da;border-radius:6px 6px 17px 6px;overflow:hidden}
.lama-weight figcaption{display:grid;gap:3px;padding:clamp(13px,2.5vw,21px);background:#5a4635;color:#fff1d0}
.lama-weight figcaption span{font-size:.76rem;letter-spacing:.075em;color:#ffd79c;font-weight:750}
.lama-weight figcaption strong{font-size:clamp(1.04rem,2.6vw,1.36rem);line-height:1.43}
.lama-weight-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.lama-weight-grid>section{padding:clamp(10px,2.5vw,19px);min-width:0;border-inline-end:1px dashed #ad906b}
.lama-weight-grid>section:last-child{border-inline-end:none}
.lama-weight h3{font-size:1.05rem;line-height:1.42;margin:3px 0 7px}
.lama-stage{color:#744126;font-size:.77rem;font-weight:750}.lama-weight-grid p:not(.lama-stage,.lama-math){font-size:.9rem}
.lama-chip-cards,.lama-chips{display:flex;align-items:center;gap:5px;flex-wrap:wrap;margin:8px 0!important}
.lama-chip-cards span,.lama-token{display:inline-grid;place-items:center;min-width:38px;min-height:34px;padding:3px 7px;border:1px solid #87694e;background:#fff6df;color:#4c3930;font-weight:800;text-align:center}
.lama-chip-cards span{border-radius:5px 5px 10px 5px}.lama-chip-cards .lama-duplicate{text-decoration:line-through;border-style:dashed;background:#e8d8ba}
.lama-token{border-radius:48%;min-width:48px;border-bottom:3px solid #87694e}.lama-token.is-black{background:#3a332c;color:#fff1d0;border-color:#24211e}
.lama-token-count{font-weight:780;color:#663d29}.lama-weight-note{font-size:.84rem;border-top:1px solid #c3a382;background:#f0e1c7;padding:10px 13px}

.lama-math{font-size:clamp(18px,3.0vw,29px);font-weight:790;color:#6a3627;margin:7px 0!important;overflow-wrap:anywhere}
#lama-stop{scroll-margin-top:105px;margin:17px 0 0;border:1px solid #ae9570;border-radius:7px 7px 22px 7px;overflow:hidden;background:#fbf3df}
#lama-stop figcaption{padding:14px 16px;background:#4e583f;color:#fff6e2;display:grid;gap:5px}
#lama-stop figcaption>span{font-size:.79rem;font-weight:750;letter-spacing:.08em}
#lama-stop figcaption>strong{font-size:1.2rem;line-height:1.4}
.lama-stop-table{padding:10px 16px;background:#eee6cf;border-bottom:1px solid #ae9570}
.lama-stop-table b{padding:1px 6px;border:1px solid #99835b;border-radius:5px;background:#fff8e4;white-space:nowrap}
.lama-stop-forks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));list-style:none;padding:0}
.lama-stop-forks li{padding:11px 16px}.lama-stop-forks li+li{border-left:1px dashed #ae9570}
.lama-stop-forks strong{display:block;color:#6a3627}.lama-stop-forks p{font-size:.91rem}
@media(max-width:580px){.lama-stop-forks{grid-template-columns:1fr}.lama-stop-forks li+li{border-left:0;border-top:1px dashed #ae9570}}
.lama-foot{font-size:.87rem;margin-top:28px;padding-top:12px;border-top:1px solid #bb9c77}.lama-foot a{display:inline-flex;align-items:center;min-height:44px;margin-right:13px}
@media(max-width:640px){.lama-head,.lama-fork,.lama-weight-grid{grid-template-columns:minmax(0,1fr)}.lama-head section{padding-bottom:11px}.lama-scene{max-height:208px}.lama-fork{gap:7px}.lama-weight-grid>section{border-inline-end:none;border-bottom:1px dashed #ad906b}.lama-weight-grid>section:last-child{border-bottom:0}}
"""
def render_lama_rules(shell, u, asset):
    return shell("ラマの遊び方｜3つの手番と失点の数え方を図解",
        "ラマ（L.A.M.A.）日本語版の基本ルール。出す・引く・降りる、6と1の間のラマ、残った札の失点とチップの返し方を図解します。",
        f'''<article class="lama-guide">
<header class="lama-head"><section><p class="lama-kicker">山道で考える / 日本語版・基本</p><h1>ラマの遊び方</h1><p>先の道へ進むか、山札に望みを託すか、そこで降りるか。持ち続けた札が失点になる、引き際のカードゲームです。</p><p>2〜6人・20分・8歳以上</p></section>{ART}</header>
<nav class="lama-nav" aria-label="このページの目次"><a href="#lama-setup">準備</a><a href="#lama-turn">3つの選択</a><a href="#lama-loop">6とラマと1</a><a href="#lama-score">失点の例</a><a href="#lama-end">終了・勝敗</a></nav>
<section class="lama-leg" id="lama-setup"><span class="lama-kicker">01 / 準備</span><h2>1人6枚から始める</h2><p>1〜6とラマの札を全部混ぜて、伏せて1人6枚ずつ配ります。残りは裏向きの山札。上から1枚表にして、捨て札の山を作ります。失点を表す白と黒のチップを中央に置きます。</p></section>
<section class="lama-leg" id="lama-turn"><span class="lama-kicker">02 / 手番</span><h2>出す・引く・降りる。選ぶのは1つ</h2><p>最初は最年少の人から時計回り。手番では、次のどれか1つだけを行います。</p>
<ol class="lama-fork"><li><h3>1枚出す</h3><p>捨て札の一番上と同じか、ちょうど1つ大きい数字を出します。ラマの前後には特別なつながりがあります。</p></li><li><h3>1枚引く</h3><p>山札から1枚取って、そこで手番終了。引いた札は同じ手番には出せません。山札が空でも作り直しません。</p></li><li><h3>降りる</h3><p>残った札を伏せて、そのラウンドから抜けます。札は捨てた扱いにならず、最後に失点を数えます。</p></li></ol>
<p>ほかの全員が降りたら、残った一人は出し続けられますが、もう山札からは引けません。</p></section>
<section class="lama-leg" id="lama-loop"><span class="lama-kicker">03 / つながり</span><h2>6と1の間に、ラマが入る</h2>
<figure class="lama-terrain"><ol class="lama-trail" aria-label="別々の手番で6、ラマ、1の順に置く例"><li>6</li><li>ラマ</li><li>1</li></ol><figcaption>6の上は6かラマ。ラマの上はラマか1です。6の上に1を直接置いたり、一度に何枚も置いたりはできません。図は説明用で実物の札ではありません。</figcaption></figure>
<figure id="lama-stop" aria-labelledby="lama-stop-title">
<figcaption><span>出せないときの一手</span><strong id="lama-stop-title">いま降りる？ それとも1枚引く？</strong></figcaption>
<p class="lama-stop-table">場の一番上は <b>6</b>。手札は <b>1</b> <b>4</b> <b>4</b>。いま出せる札はありません。</p>
<ul class="lama-stop-forks">
<li><strong>降りる → 5失点</strong><p>手札を伏せて、このラウンドではもう手番が来ません。4は2枚でも一度だけ数えるので、1＋4＝5失点です。</p></li>
<li><strong>引く → 次の手番に賭ける</strong><p>引くだけで手番終了。ラマを引けてもすぐには出せず、その間に場が変わるかもしれません。ラマが残って終われば、さらに10失点です。</p></li>
</ul></figure></section>
<section class="lama-leg" id="lama-score"><span class="lama-kicker">04 / 失点の例</span><h2>同じ札は1種類につき1回だけ数える</h2>
<figure class="lama-weight" aria-labelledby="lama-weight-title">
<figcaption id="lama-weight-title"><span>ラウンドをまたぐ精算例</span><strong>15失点が、次のラウンドで5失点に</strong></figcaption>
<div class="lama-weight-grid">
<section aria-labelledby="lama-weight-count"><p class="lama-stage">あるラウンドの終わり</p><h3 id="lama-weight-count">残った札を数える</h3>
<p class="lama-chip-cards" role="img" aria-label="残りは5、5、ラマ。ふたつめの5は数えない"><span aria-hidden="true">5</span><span class="lama-duplicate" aria-hidden="true">5</span><span aria-hidden="true">ラマ</span></p><p>5は2枚でも5点。ラマは10点。</p><p class="lama-math">5 ＋ 10 ＝ 15失点</p></section>
<section aria-labelledby="lama-weight-stack"><p class="lama-stage">そのラウンドの精算</p><h3 id="lama-weight-stack">失点チップを受け取る</h3>
<p class="lama-chips" role="img" aria-label="黒1枚で10失点、白5枚で5失点"><span class="lama-token is-black" aria-hidden="true">黒 10</span><span class="lama-token is-white" aria-hidden="true">白 1</span><span class="lama-token-count" aria-hidden="true">×5</span></p><p>白10枚は黒1枚にまとめられます。失点の合計は変わりません。</p></section>
<section aria-labelledby="lama-weight-return"><p class="lama-stage">次のラウンドで出し切ったら</p><h3 id="lama-weight-return">前に受け取った黒を1枚返す</h3>
<p class="lama-chips" role="img" aria-label="返すのは黒の10失点チップ1枚"><span class="lama-token is-black" aria-hidden="true">黒 10</span><span class="lama-token-count" aria-hidden="true">↗ 返す</span></p><p>手札はゼロ。持っているチップのうち、返せるのは1枚だけ。白を5枚まとめて返すことはできません。</p><p class="lama-math">15 − 10 ＝ 5失点</p></section>
</div><p class="lama-weight-note">降りたときや、失点チップを持っていないときは返せません。</p></figure>
</section>
<section class="lama-leg" id="lama-end"><span class="lama-kicker">05 / 終了と勝敗</span><h2>誰かが40失点以上。少ない人が勝つ</h2><p>誰かが手札を出し切るか、全員が降りた時点でラウンド終了。手に持った札も、降りるときに伏せた札も数えます。</p><p>失点を精算し、誰かが40点以上になれば、失点が最も少ない人の勝ち。同点ならその人たちが勝利を分け合います。まだ到達していなければ、札を戻して混ぜ、また1人6枚を配ります。直前のラウンドを終わらせた人から再開します。</p></section>
<footer class="lama-foot"><p>メビウスゲームズの通常日本語版が対象。『ラマパーティ』や『ラマ・カダブラ』の追加ルールは含みません。</p><a href="{u('games/lama/')}">ラマの作品情報</a><a href="{JP}">メビウスゲームズの案内</a><a href="{AMIGO}">AMIGO公式ルール（ドイツ語PDF）</a></footer>
</article>''',
        PATH, extra=f"<style>{STYLE}</style>")
