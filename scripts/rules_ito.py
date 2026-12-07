"""An original static reading guide to the 2019 Japanese edition of ito."""
PATH = "guides/rules/ito/"
OFFICIAL = "https://arclightgames.jp/product/ito/"
EXAMPLE = ((18, "木の葉"), (47, "文庫本"), (83, "スーツケース"))
ART = """<svg class="ito-collage" viewBox="0 0 480 250" aria-hidden="true" focusable="false">
<defs>
 <pattern id="ito-grid" width="13" height="13" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#f0d18f" opacity=".22"/></pattern>
 <pattern id="ito-ribs" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M-2 8 8-2m-2 12 4-4" stroke="#572525" stroke-width=".7" opacity=".32"/></pattern>
</defs>
<path fill="url(#ito-grid)" d="M0 0h480v250H0z"/><circle cx="400" cy="70" r="55" fill="#e7a561" opacity=".20"/>
<path d="M16 211C86 210 28 78 82 76c45-2 24 64 84 66 47 1 33-93 92-103 42-7 55 108 133 95 36-6 25-27 79-33" fill="none" stroke="#d14b50" stroke-width="4.5" stroke-linecap="round"/>
<circle cx="82" cy="76" r="5" fill="#ffc781"/><circle cx="258" cy="39" r="5" fill="#ffc781"/><circle cx="391" cy="134" r="5" fill="#ffc781"/>
<g transform="translate(26 58) rotate(-10 72 57)">
 <path d="M10 10q0-8 8-8h106q11 0 12 10v57q0 9-10 10h-17l-16 16 2-16H21Q9 78 9 66Z" fill="#f1ca84" stroke="#252940" stroke-width="3"/>
 <path d="M40 55q5-24 59-29-3 42-35 39-13-2-24-10Z" fill="#7e905e" stroke="#263748" stroke-width="2"/>
 <path d="M36 69q19-23 51-33M66 48l4-12m-7 16 14-3" fill="none" stroke="#f5ddad" stroke-width="1.8"/>
</g>
<g transform="translate(167 96) rotate(8 68 56)">
 <path d="M6 4h124q10 0 10 9v62q0 9-11 9H63l-12 14-1-14H14Q4 82 4 72V14Q4 4 6 4Z" fill="#eee3c0" stroke="#282b44" stroke-width="3"/>
 <path d="M23 27q24-7 40 5v36q-20-9-40-1Zm40 5q23-10 45-2v38q-23-9-45 0Z" fill="#fff1be" stroke="#414254" stroke-width="2"/>
 <path d="M28 36q12-4 26 2m-26 7q15-3 25 1m17-9q13-6 31-3m-31 13q17-5 31-1" fill="none" stroke="#ac7258" stroke-width="2"/>
 <path d="M26 64q16-9 36 2 14-8 40-3" fill="none" stroke="#8a514a" stroke-width="2"/>
</g>
<g transform="translate(318 29) rotate(-6 65 69)">
 <path d="M12 10h103q10 0 10 10v61q0 9-9 9H39L19 109l4-19h-8Q6 88 6 79V21q0-11 6-11Z" fill="#e28f75" stroke="#29253b" stroke-width="3"/>
 <path d="M51 40v-8q0-4 5-4h21q5 0 5 4v8" fill="none" stroke="#523140" stroke-width="3"/>
 <rect x="34" y="39" width="67" height="37" rx="6" fill="#92504b" stroke="#442d41" stroke-width="3"/>
 <rect x="38" y="42" width="59" height="30" rx="3" fill="url(#ito-ribs)"/>
 <path d="M47 40v35m42-35v35m-37-20h8m15 0h8" stroke="#f8d593" stroke-width="2.8"/>
</g>
<g fill="none" stroke="#f2d291" opacity=".79" stroke-linecap="round"><path d="M96 22v17m-8-8h16M293 198v16m-8-8h16M445 194v19m-9-10h18M129 197l18-8m-30-7 14-6M383 174l14 3m-31 5 17 3"/></g>
</svg>"""
CSS = """
.ito-guide{--ink:#222b41;--soft:#f6ecda;--red:#96384b;max-width:1080px;margin:14px auto 60px;padding:0 clamp(10px,3.5vw,28px);color:var(--ink);line-height:1.72}
.ito-guide *{box-sizing:border-box}.ito-guide :is(h1,h2,h3,p,figure,ol){margin:0}.ito-guide a{color:#8c3142;text-underline-offset:.21em}.ito-guide a:focus-visible{outline:3px solid #a7414a;outline-offset:3px}
.ito-mast{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;background:#2a2e43;color:#fff0c9;border-radius:15px 15px 3px 3px;overflow:hidden;border-bottom:6px solid #ae4e59}
.ito-mast-copy{padding:clamp(17px,4.4vw,47px)}.ito-mast h1{font-size:clamp(27px,5vw,61px);line-height:1.15;letter-spacing:.008em;margin:.22em 0 .34em}.ito-mast p{font-size:clamp(.9rem,1.8vw,1.12rem);max-width:26em;color:#f6d8a3;font-weight:670}
.ito-kicker{display:block;font-weight:830;font-size:.77rem;letter-spacing:.1em;color:#983b4e}.ito-mast .ito-kicker{color:#f8b98b}.ito-collage{width:100%;height:auto;display:block}
.ito-jump{display:flex;gap:0 19px;flex-wrap:wrap;border-bottom:1px dashed #b98b83}.ito-guide .ito-jump a{min-height:44px;display:inline-flex;align-items:center;font-weight:760;font-size:.88rem}
.ito-section{margin-top:24px;scroll-margin-top:20px}.ito-guide h2{font-size:clamp(21px,3.4vw,38px);line-height:1.27;margin:5px 0 12px}
.ito-rail{display:grid;grid-template-columns:minmax(0,.87fr) minmax(0,1.13fr);gap:16px}.ito-rail section{padding:clamp(11px,2.2vw,20px);border-left:3px solid #a74f5f;background:#f9f0de}
.ito-ex{background:#f4e7cf;border-radius:15px;padding:clamp(12px,3vw,26px);border:1px solid #bd917c}.ito-guide .ito-footnote{font-size:.81rem;color:#584638;margin-top:9px}
.ito-thread{list-style:none;padding:0;display:grid;gap:6px;position:relative;margin:12px 0!important}.ito-thread:before{position:absolute;content:"";border-radius:1px;width:2px;background:#aa4d60;top:14px;bottom:14px;left:18px}
.ito-thread li{display:grid;grid-template-columns:35px minmax(0,1fr) auto;gap:9px;align-items:center;position:relative;padding:.4em .55em .4em 0;background:#fff8e7;border:1px solid #d4ae98;border-left:0;min-width:0;border-radius:0 9px 9px 0}
.ito-thread li:before{border:2px solid #924151;margin-left:14px;width:10px;height:10px;border-radius:50%;background:#fff4d7;content:""}
.ito-thread b{font-weight:800}.ito-number{font-size:.77rem;color:#694839;font-weight:750;white-space:nowrap}
.ito-consequence{border-left:3px solid #9d4554;padding:8px 10px;background:#fcefe4;margin:12px 0 0}.ito-consequence h3{font-size:1rem}
.ito-stage{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:10px 0!important;padding:0;list-style:none}.ito-stage li{padding:8px;color:#fff0c9;background:#363751;border-radius:5px;font-size:.84rem}.ito-stage b{display:block;color:#f7c08f}
.ito-momo{margin-top:22px;padding:clamp(12px,3vw,24px);background:#efe2bf;border:1px solid #b9946c;border-radius:3px 22px 3px 22px}.ito-momo h2{text-wrap:balance}.ito-momo figcaption{margin-top:11px;font-size:.88rem}.ito-momo ol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:14px;padding:0;list-style:none}.ito-momo li{display:grid;grid-template-rows:auto 30px auto;gap:3px;align-content:start;border-top:3px solid #a55563;padding-top:8px}.ito-momo li:nth-child(2){border-top-style:dashed;background:#faedcb;padding-inline:7px}.ito-momo li small{font-size:.75rem;line-height:1.35}.ito-momo li b{line-height:1.35}.ito-momo svg{width:30px;height:30px;display:block}.ito-momo .text-link{display:inline-flex;align-items:center;min-height:44px}.ito-footer{border-top:1px solid #bd917d;padding-top:12px;margin-top:25px;font-size:.88rem}.ito-footer p+p{margin-top:.55em}
@media(max-width:650px){.ito-rail{grid-template-columns:1fr;gap:0}.ito-mast{grid-template-columns:1fr}.ito-collage{height:148px}.ito-mast-copy{padding-bottom:0}.ito-rail .ito-section+.ito-section{margin-top:10px}}
"""


def render_ito_rules(shell, u, asset):
    items = "".join(f'<li data-ito-value="{number}"><b>{word}</b><span class="ito-number">あとから公開：{number}</span></li>' for number, word in EXAMPLE)
    content = f"""
<article class="ito-guide" aria-labelledby="ito-title">
<header class="ito-mast"><div class="ito-mast-copy"><span class="ito-kicker">ITO / 2019年版・クモノイト</span><h1 id="ito-title">itoの遊び方</h1>
<p>数字は言わない。ことばをつないで、みんなで小さい順を探る。</p></div>{ART}</header>
<nav class="ito-jump" aria-label="このガイドの目次"><a href="#ito-setup">準備</a><a href="#ito-turn">話し方</a><a href="#ito-example">会話の例</a><a href="#ito-end">勝敗</a><a href="#ito-momo">最終ステージの目安</a></nav>
<div class="ito-rail">
<section id="ito-setup" class="ito-section"><span class="ito-kicker">01 / 自分だけに見える数字</span><h2>まずは1人1枚</h2>
<p>1〜100の札を混ぜ、各自に1枚ずつ配ります。自分の数字は他の人に見せません。全員で共有するライフは3。箱のふたにクモノシートを敷き、札を出す場所にします。</p></section>
<section id="ito-turn" class="ito-section"><span class="ito-kicker">02 / 全員で相談</span><h2>テーマに沿って、たとえる</h2>
<p>テーマ札を2枚ほど引き、みんなで1つ選びます。各自が自分の数字を表す言葉を、思いついた順に伝えます。数字をそのまま言うと、その場でゲームオーバーです。</p>
<p>全員が言い終えたら自由に相談。ほかの人に確認してから、出したい人が札を1枚ずつ出します。決まった手番はありません。</p></section>
</div>
<section class="ito-section ito-ex" id="ito-example"><span class="ito-kicker">03 / 静的な会話例</span><h2>「文庫本」の前に、出す人はいる？</h2>
<p>お題は「手に持ったときの重さ」。3人の言葉を聞いて順番を相談します。右の数字は結果を振り返るためにだけ示しています。</p>
<ol class="ito-thread" aria-label="正しい順に並んだ会話例">{items}</ol>
<p><strong>うまくいく例：</strong>木の葉、文庫本、スーツケースの順。小さい数から1枚ずつ置けました。</p>
<div class="ito-consequence"><h3>文庫本を先に出すと？</h3><p>47より小さい18を持つ人は、いったん進行を止めます。もう出せない18を表にして脇に置き、ライフを1つ失います。出せない札が複数なら、その枚数ぶん失います。</p></div>
<p class="ito-footnote">イラスト・テーマ・会話は説明用に作成した例で、製品のカードや体験談ではありません。「重い」の感覚は人によって違うので、例えば「中身は入っている？」と聞くと比較しやすくなります。</p></section>
<section class="ito-section" id="ito-end"><span class="ito-kicker">04 / 脱出の条件</span><h2>3ステージを、全員で抜ける</h2>
<p>ライフが残ったまま全員の手札がなくなれば、そのステージはクリア。次のステージでは札を集めて混ぜ直し、別のお題で再スタートします。</p>
<ol class="ito-stage"><li><b>第1ステージ</b>各自1枚</li><li><b>第2ステージ</b>各自2枚</li><li><b>第3ステージ</b>各自3枚</li></ol>
<p>次に進むときにライフを1つ戻せます（上限3、2人では回復なし）。最終ステージでは「モモちゃん」の札を1枚、表にして場の脇に置きます。全員で言葉を決め、出す順番を考える目安にします。3つともクリアなら全員の勝ち。ライフが0になれば全員の負けです。</p>
</section>
<section class="ito-section ito-momo" id="ito-momo" aria-labelledby="ito-momo-title">
<span class="ito-kicker">05 / 全員に見える目印</span><h2 id="ito-momo-title">みんなで重さの目安を決める</h2>
<p>最終ステージの例。モモちゃんに使う数字は、場の脇で表にします。たとえば公開された50を、相談して「水筒くらい」に決めると、手札のたとえを比べる目安になります。</p>
<figure><ol aria-label="水筒を目安に重さを比べる例">
<li><small>公開の目安より軽い</small><svg aria-hidden="true" viewBox="0 0 32 32"><path d="M5 23C3 14 13 7 27 6c-1 13-9 20-21 18m0 3L22 11" fill="#b2b07a" stroke="#384d35" stroke-width="2"/></svg><b>木の葉</b></li>
<li><small>全員に見える目安</small><svg aria-hidden="true" viewBox="0 0 32 32"><path d="M11 4h10v5l2 3v14q0 3-3 3h-8q-3 0-3-3V12l2-3zm0 10h12" fill="#d29482" stroke="#6c3e49" stroke-width="2"/></svg><b>水筒：50</b></li>
<li><small>公開の目安より重い</small><svg aria-hidden="true" viewBox="0 0 32 32"><path d="M6 12h20v15H6zM12 12V7h8v5m-9 0v15m10-15v15" fill="#cfac80" stroke="#684732" stroke-width="2"/></svg><b>旅行かばん</b></li>
</ol><figcaption>中央は<strong>出す順番に入れない目安</strong>。出すのは参加者の手札だけで、プレイヤーは手札の数字を言いません。イラストとお題は説明用の例です。</figcaption></figure>
<a class="text-link" href="{u('scenes/cooperative/')}#experience-ito">相談しながら遊べる協力ゲームを比べる</a>
</section>
<footer class="ito-footer"><p><a href="{u('games/ito/')}">itoの商品情報に戻る</a></p>
<p>対象は2019年発売の『ito』の協力ルール。『アカイイト』やレインボー・クラシックのルールは含みません。<a href="{OFFICIAL}">アークライトの公式ルールを見る</a></p></footer>
</article>
"""
    return shell("itoの遊び方｜クモノイトの相談・出す順番を図解",
                 "ito初代の協力ルール「クモノイト」。テーマを決めて数字を言わずに相談し、小さい順で札を出す流れ、失敗時のライフと勝敗を図解します。",
                 content, PATH, extra=f"<style>{CSS}</style>")
