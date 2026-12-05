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
.lama-head section{padding:clamp(17px,4vw,40px)}.lama-head h1{font-size:clamp(31px,5vw,66px);line-height:1.05;margin:.22em 0 .35em}.lama-kicker{font-size:.78rem;font-weight:800;letter-spacing:.11em;color:#793d29}
.lama-scene{display:block;width:100%;height:auto;aspect-ratio:540/290;object-fit:contain}
.lama-nav{display:flex;flex-wrap:wrap;gap:0 19px;border-bottom:2px solid #b48c66}.lama-guide .lama-nav a{min-height:44px;display:inline-flex;align-items:center;font-size:.87rem;font-weight:790}
.lama-leg{margin-top:24px;scroll-margin-top:22px}.lama-guide h2{font-size:clamp(22px,3.4vw,37px);line-height:1.24;margin:6px 0 12px}.lama-leg>p+p{margin-top:8px}
.lama-fork{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:11px;list-style:none;padding:0;margin:14px 0!important}.lama-fork li{padding:12px;border-top:3px solid #936044;background:#f0e5d0}.lama-fork h3{font-size:1.05rem;margin:0 0 4px}
.lama-terrain{background:#e6e7d1;border:1px solid #a5ab85;border-radius:20px 6px 6px 6px;padding:clamp(10px,3vw,22px);margin-top:12px!important}
.lama-trail{display:flex;align-items:center;gap:10px;list-style:none;padding:0;margin:12px 0!important;flex-wrap:wrap}.lama-trail li{min-width:44px;min-height:44px;display:inline-grid;place-items:center;background:#fff6df;border:1px solid #605a42;border-radius:50%;font-weight:780;position:relative;padding:4px 7px}
.lama-trail li+li{margin-left:13px}.lama-trail li+li::before{content:'→';position:absolute;left:-23px;color:#4c573d}
.lama-trail li:nth-child(2){border-radius:10px;background:#5b6244;color:#fff7e9}
.lama-compare{margin-top:13px!important;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}.lama-compare>*{border:1px solid #b89a75;background:#fcf2db;padding:clamp(10px,2.5vw,20px)}.lama-compare h3{margin:0 0 6px}
.lama-math{font-size:clamp(18px,3.0vw,29px);font-weight:790;color:#6a3627;margin:7px 0!important;overflow-wrap:anywhere}
.lama-solo{margin-top:14px!important;padding:clamp(11px,3vw,24px);background:#e8e8d4;border:1px solid #a3a585;border-radius:5px 24px 5px 5px}.lama-solo h3{font-size:clamp(17px,3vw,23px)}
.lama-solo ol{list-style:none;padding:0;margin:12px 0!important;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.lama-solo li{padding:9px 11px 11px;border-left:3px solid #666c4b;background:#f8f1dc}.lama-solo li:last-child{border-color:#8d462f}.lama-solo b{display:block;color:#5a3928}.lama-solo-path{display:flex;gap:6px;align-items:center;margin:7px 0 5px}.lama-solo-path i{font-style:normal;display:grid;place-items:center;width:30px;height:27px;line-height:1;font-weight:800;font-size:.9rem;border:1px solid #777d55;border-radius:3px;background:#e6e8cb;color:#3a452f}.lama-solo-path i+i{transform:rotate(5deg)}.lama-solo li:last-child i{color:#783a29;background:#f2dfcc;border:1px dashed #8d462f}.lama-solo small{display:block;font-size:.875rem}.lama-solo figcaption{font-size:.91rem}.lama-foot{font-size:.87rem;margin-top:28px;padding-top:12px;border-top:1px solid #bb9c77}.lama-foot a{display:inline-flex;align-items:center;min-height:44px;margin-right:13px}
@media(max-width:640px){.lama-head,.lama-fork,.lama-compare,.lama-solo ol{grid-template-columns:minmax(0,1fr)}.lama-head section{padding-bottom:11px}.lama-scene{max-height:208px}.lama-fork{gap:7px}}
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
<figure class="lama-solo" aria-labelledby="lama-solo-title"><h3 id="lama-solo-title">最後の一人は、出すか降りるか</h3>
<ol><li><b>出発：場は3</b><span aria-hidden="true" class="lama-solo-path"><i>3</i></span><small>ほかの人は全員降りました。手札は4・5・2。</small></li><li><b>進む：4 → 5</b><span aria-hidden="true" class="lama-solo-path"><i>4</i><i>5</i></span><small>3の上に4、次の手番に5。出せる間は、一人で手番を続けます。</small></li><li><b>行き止まり：2</b><span aria-hidden="true" class="lama-solo-path"><i>2</i></span><small>5の上に2は出せません。山札が残っていても引けないため、降ります。</small></li></ol>
<figcaption>ほかの全員が降りても、まだラウンド終了ではありません。残った一人はもう山札からは引けません。この例では2を残して終了し、2失点です。</figcaption></figure></section>
<section class="lama-leg" id="lama-loop"><span class="lama-kicker">03 / つながり</span><h2>6と1の間に、ラマが入る</h2>
<figure class="lama-terrain"><ol class="lama-trail" aria-label="別々の手番で6、ラマ、1の順に置く例"><li>6</li><li>ラマ</li><li>1</li></ol><figcaption>6の上は6かラマ。ラマの上はラマか1です。6の上に1を直接置いたり、一度に何枚も置いたりはできません。図は説明用で実物の札ではありません。</figcaption></figure>
<p>たとえば場が6で手札に1しかないなら、その1はまだ出せません。引いて次の手番に備えるか、今の失点で降りるかを選びます。</p></section>
<section class="lama-leg" id="lama-score"><span class="lama-kicker">04 / 失点の例</span><h2>同じ札は1種類につき1回だけ数える</h2>
<div class="lama-compare"><section><h3>5、5、ラマを残した</h3><p>5は2枚でも5点。ラマは10点。</p><p class="lama-math">5 ＋ 10 ＝ 15失点</p></section><section><h3>最後の1枚まで出し切った</h3><p>持っている失点チップから1枚を返せます。白なら1点、黒なら10点。2枚以上は返せません。</p></section></div>
<p>白チップ1枚は1失点、黒1枚は10失点。白10枚と黒1枚を両替できます。</p></section>
<section class="lama-leg" id="lama-end"><span class="lama-kicker">05 / 終了と勝敗</span><h2>誰かが40失点以上。少ない人が勝つ</h2><p>誰かが手札を出し切るか、全員が降りた時点でラウンド終了。手に持った札も、降りるときに伏せた札も数えます。</p><p>失点を精算し、誰かが40点以上になれば、失点が最も少ない人の勝ち。同点ならその人たちが勝利を分け合います。まだ到達していなければ、札を戻して混ぜ、また1人6枚を配ります。直前のラウンドを終わらせた人から再開します。</p></section>
<footer class="lama-foot"><p>メビウスゲームズの通常日本語版が対象。『ラマパーティ』や『ラマ・カダブラ』の追加ルールは含みません。</p><a href="{u('games/lama/')}">ラマの作品情報</a><a href="{JP}">メビウスゲームズの案内</a><a href="{AMIGO}">AMIGO公式ルール（ドイツ語PDF）</a></footer>
</article>''',
        PATH, extra=f"<style>{STYLE}</style>")
