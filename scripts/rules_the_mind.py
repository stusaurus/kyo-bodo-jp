"""An original static illustrated reading guide; no simulation or product art."""
PATH = "guides/rules/the-mind/"
JP = "https://arclightgames.jp/product/%E3%82%B6%E3%83%9E%E3%82%A4%E3%83%B3%E3%83%89/"
NSV = "https://www.nsv.de/wp-content/uploads/2024/04/TheMind_GB.pdf"
ART = """<svg class="mind-portrait" viewBox="0 0 550 330" aria-hidden="true">
<defs>
 <radialGradient id="mindCone"><stop stop-color="#e1b879" stop-opacity=".74"/><stop offset="1" stop-color="#b99468" stop-opacity="0"/></radialGradient>
 <linearGradient id="mindWood" x2="0" y2="1"><stop stop-color="#5f4251"/><stop offset="1" stop-color="#251f35"/></linearGradient>
 <pattern id="mindInk" width="9" height="11" patternUnits="userSpaceOnUse"><path d="M1 5l6-4m-2 10 4-4" stroke="#fff4d6" opacity=".12" stroke-width=".65"/></pattern>
</defs>
<ellipse cx="279" cy="172" rx="249" ry="137" fill="url(#mindCone)"/>
<path d="M67 204Q151 147 270 138q123 3 211 62l-34 87q-174 46-349 1Z" fill="url(#mindWood)" stroke="#bb9777" stroke-width="2"/>
<path d="M67 204Q151 147 270 138q123 3 211 62l-34 87q-174 46-349 1Z" fill="url(#mindInk)"/>
<g fill="none" stroke="#d9ae88" stroke-opacity=".36"><path d="M93 235q168-60 362 0M106 256q175-44 337 0M120 277q148-35 313-1M160 184q125-42 239 4"/></g>
<g fill="#261e33" stroke="#e1a77c" stroke-width="2.5">
 <path d="M44 250q36-41 68-49l40-16 37-24q8-3 12 4 3 5-5 12l-19 17 37-10q8-1 9 6 0 6-6 9l-33 15-30 23q-13 10-40 8l-38 39Z"/>
 <path d="M500 239q-31-36-60-44l-32-10-38-24q-8-3-12 4-3 5 5 12l20 15-33-6q-9 0-9 7 0 5 7 8l31 12 31 24q13 9 36 8l29 33Z"/>
</g>
<path d="M43 251q23 1 34 33l-27 20-30-27Zm457-12q-20 2-29 32l27 19 28-28Z" fill="#63495c" stroke="#e1a77c" stroke-width="2"/>
<path d="M274 24v52M253 78q20-22 40 0l10 13h-61Z" fill="#e0ba86" stroke="#fbe3a4" stroke-width="2"/>
<ellipse cx="273" cy="94" rx="26" ry="6" fill="#fff1a5"/>
<g stroke="#f8d99c" fill="none" stroke-linecap="round"><path d="M226 107l-19 23m113-23 19 22m-65-17v19" opacity=".45"/><path d="M121 123v12m-6-6h12m321-6v10m-5-5h10"/></g>
<path d="M229 224q21-23 42-23t53 22" stroke="#edd6b0" stroke-width="1.5" stroke-dasharray="2 6" fill="none"/>
<g fill="#f5cf91" stroke="#503b4a" stroke-width="2"><circle cx="231" cy="224" r="11"/><circle cx="272" cy="201" r="14"/><circle cx="324" cy="224" r="11"/></g>
</svg>"""
STYLE = """
.mind-guide{--ink:#292139;--night:#211b31;--plum:#5c3d58;--gold:#edc68c;--sheet:#faf0df;max-width:1100px;margin:14px auto 58px;padding:0 clamp(10px,3.6vw,28px);font-size:1rem;color:var(--ink);line-height:1.72}
.mind-guide *{box-sizing:border-box}.mind-guide :is(p,h1,h2,h3,figure,ul,ol){margin:0}.mind-guide a{color:#704057;text-underline-offset:.22em}.mind-guide a:focus-visible{outline:3px solid #94633f;outline-offset:3px}
.mind-night{position:relative;color:#fff1cc;background:var(--night);border-radius:26px 26px 5px 5px;border:1px solid #785972;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);align-items:center;overflow:hidden}
.mind-copy{padding:clamp(20px,4vw,49px)}.mind-kicker{font-size:.76rem;font-weight:820;letter-spacing:.13em;color:#674259}.mind-night .mind-kicker{color:#edd09e}.mind-night h1{font-size:clamp(27px,4.6vw,57px);line-height:1.15;margin:.25em 0 .35em}.mind-night p{color:#f9e6bc}.mind-portrait{width:100%;height:auto;display:block}
.mind-nav{display:flex;flex-wrap:wrap;gap:0 16px;border-bottom:1px solid #a88792}.mind-guide .mind-nav a{min-height:44px;display:inline-flex;align-items:center;font-size:.89rem;font-weight:730}
.mind-section{margin:24px 0 0;scroll-margin-top:20px}.mind-guide h2{font-size:clamp(23px,3.35vw,37px);line-height:1.28;margin:4px 0 12px}.mind-section>p+p{margin-top:8px}
.mind-score{width:100%;border-collapse:collapse;margin:12px 0;font-size:.94rem}.mind-score :is(th,td){text-align:center;padding:8px 3px;border-bottom:1px solid #c8acb3}.mind-score thead th{background:#ecdfe2;color:#462a46}.mind-score tbody th{color:#53334f}
.mind-example{padding:clamp(12px,3.4vw,26px);background:var(--sheet);border:1px solid #c6a38e;border-radius:5px 25px 5px 25px}
.mind-run{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:18px;margin-top:14px}.mind-run h3{font-size:1rem;color:#522b48}.mind-run ol{padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:7px;margin:7px 0 8px}.mind-run li{display:flex;flex-direction:column;align-items:center;justify-content:center;border:1px solid #76516b;background:#fffaf0;border-radius:50%;min-width:48px;width:48px;height:48px;font-weight:790;line-height:1}.mind-run li small{font-size:.65rem;color:#5f3653;margin-top:4px}.mind-run .mind-stop{border-style:dashed;background:#ecdce5}
.mind-note{font-size:.84rem;color:#654b5a;margin-top:12px!important}
.mind-end{padding:clamp(12px,2.6vw,22px);border-left:4px solid #87607b;background:#efe5ea}
.mind-recovery{border:1px solid #c1a18f;padding:clamp(13px,3.2vw,28px);border-radius:7px 21px 8px 21px;background:#f6ece2}
.mind-recovery-grid{display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(12px,2.5vw,26px);margin-top:14px}
.mind-recovery-grid>div{min-width:0}.mind-recovery h3{font-size:1.07rem;color:#532e45;margin:0 0 8px}
.mind-recovery-art{display:block;width:100%;height:auto;border-radius:12px;background:linear-gradient(142deg,#423342,#302537 60%)}
.mind-misses dl{display:grid;gap:5px;margin:10px 0 0}.mind-misses dl>div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:5px;padding:4px 0;border-bottom:1px solid #d9c2b5}
.mind-misses dt{color:#604658;font-size:.9rem}.mind-misses dd{margin:0;color:#352536}.mind-misses dd span{font-size:.87rem}
.mind-on-table,.mind-missed,.mind-one-loss{display:inline-block;padding:0 .45em;border-radius:4px;white-space:nowrap}
.mind-on-table{background:#f3d39d;color:#402434}.mind-missed{color:#742f3f;background:#f5dddb}.mind-one-loss{margin:0 .25em;background:#ede0e6;color:#692c47}
.mind-continue ol{margin:0;padding-left:1.25rem}.mind-continue li{padding-left:.2rem;margin-bottom:.55rem}.mind-example-return{display:inline-flex;align-items:center;min-height:44px;font-size:.9rem}
@media(max-width:680px){.mind-recovery-grid{grid-template-columns:minmax(0,1fr)}}
.mind-foot{margin-top:26px;padding-top:12px;border-top:1px solid #a88792;font-size:.88rem}.mind-foot a{min-height:44px;display:inline-flex;align-items:center;margin-right:14px}
@media(max-width:670px){.mind-night,.mind-run{grid-template-columns:minmax(0,1fr)}.mind-copy{padding:19px 15px 0}.mind-portrait{max-height:230px}.mind-score{font-size:.82rem}.mind-run{gap:15px}}
"""
def render_the_mind_rules(shell, u, asset):
    return shell("ザ・マインドの遊び方｜無言の協力・数字の順番を図解",
        "ザ・マインド日本語版の基本ルール。人数ごとの準備、手番のない数字カードの出し方、ヒットポイントと手裏剣、終了条件を図解します。",
        f'''<article class="mind-guide">
<header class="mind-night"><div class="mind-copy"><span class="mind-kicker">ザ・マインド 日本語版 / 基本</span><h1>ザ・マインドの遊び方</h1><p>誰が次に出すか、相談できない。全員の数字を小さい順に重ね、最後のレベルを一緒に越えます。</p><p>2〜4人・20分・8歳以上</p></div>{ART}</header>
<nav class="mind-nav" aria-label="このページの目次"><a href="#mind-start">準備</a><a href="#mind-play">出し方</a><a href="#mind-example">成功と失敗の例</a><a href="#mind-recover">飛ばした札が2枚なら</a><a href="#mind-star">手裏剣</a><a href="#mind-finish">勝敗</a></nav>
<section class="mind-section" id="mind-start"><p class="mind-kicker">01 / 準備</p><h2>人数で、最後のレベルが変わる</h2><p>表どおりのレベルと、チームで使うヒットポイント（HP）・手裏剣を用意。レベル1を一番上にします。</p>
<table class="mind-score"><thead><tr><th scope="col">人数</th><th scope="col">最後のLv.</th><th scope="col">初期HP</th><th scope="col">手裏剣</th></tr></thead><tbody><tr><th scope="row">2人</th><td>12</td><td>2</td><td>1</td></tr><tr><th scope="row">3人</th><td>10</td><td>3</td><td>1</td></tr><tr><th scope="row">4人</th><td>8</td><td>4</td><td>1</td></tr></tbody></table>
<p>毎レベル、数字カード100枚を混ぜ、レベルと同じ枚数を1人ずつに配ります。レベル1なら1人1枚。手札は互いに見せません。</p></section>
<section class="mind-section" id="mind-play"><p class="mind-kicker">02 / 出し方</p><h2>時計回りには進まない</h2><p>全員が手のひらを卓上に置き、そろったら離して開始。出す人は決まっていません。自分が出すときは、自分の手札で一番小さい札を1枚、中央の山に表向きで重ねます。</p><p>目標は<strong>全員の手札を通して小さい順</strong>に出すこと。数字や出すタイミングは言葉でも合図でも伝えません。仕切り直しはできても、札を置く順番の相談はできません。</p></section>
<section class="mind-section mind-example" id="mind-example"><p class="mind-kicker">03 / 卓上の二つの例</p><h2>41を出すのが早すぎたら？</h2><p>3人でレベル1。Aは16、Bは41、Cは73を持っています。相手の数字は実際には見えません。</p><div class="mind-run">
<div><h3>全員の札を小さい順に</h3><ol aria-label="16、41、73の順"><li>16<small>A</small></li><li>41<small>B</small></li><li>73<small>C</small></li></ol><p>16 → 41 → 73。全員が出し切り、次のレベルへ。</p></div>
<div><h3>先に41を出してしまった</h3><ol aria-label="41を出し、16を脇に置き、73で続ける"><li>41<small>B</small></li><li class="mind-stop">16<small>脇へ</small></li><li>73<small>C</small></li></ol><p>16を持つAが止めます。チームのHPを1つ失い、手札に残った41未満をすべて脇へ。HPが残れば、同じレベルを続けます。</p></div></div><p class="mind-note">飛ばした札が複数でも、1回の誤りで失うHPは1つ。図は説明用で、公式カードの絵や実物ではありません。</p></section>
<section class="mind-section mind-recovery" id="mind-recover" aria-labelledby="mind-recover-title">
<p class="mind-kicker">レベル2の小さな事故 / 説明用</p>
<h2 id="mind-recover-title">飛ばした札が2枚でも、HPは1つだけ減る</h2>
<p>3人でレベル2。下の図は説明のために手札を開いています。実際は、自分以外の札は見えません。</p>
<div class="mind-recovery-grid">
 <div class="mind-misses"><h3>先に35が置かれた</h3>
  <svg viewBox="0 0 440 128" class="mind-recovery-art" aria-hidden="true" focusable="false">
   <defs>
    <radialGradient id="mindRecoverLamp"><stop stop-color="#f6d8a6" stop-opacity=".65"/><stop offset="1" stop-color="#f6d8a6" stop-opacity="0"/></radialGradient>
    <pattern id="mindRecoverWood" width="68" height="23" patternUnits="userSpaceOnUse"><path d="M-4 12q34-13 74 0m-74 6q29-10 72 0" stroke="#dfc3a2" stroke-opacity=".14" fill="none"/></pattern>
   </defs>
   <path d="M11 91L56 25Q219 3 384 25l45 66q-200 55-418 0Z" fill="#59424f" stroke="#997377" stroke-width="2"/>
   <path d="M11 91L56 25Q219 3 384 25l45 66q-200 55-418 0Z" fill="url(#mindRecoverWood)"/>
   <ellipse cx="220" cy="62" rx="126" ry="57" fill="url(#mindRecoverLamp)"/>
   <path d="M80 71c51-34 65-33 102-12m72 0c45-22 61-22 107 12" stroke="#f7d8ab" stroke-dasharray="4 7" fill="none"/>
   <ellipse cx="219" cy="63" rx="29" ry="19" fill="#f4d2a0" stroke="#392631" stroke-width="2"/>
   <path d="M203 54q15-8 30 0m-31 17q13 8 31 0" stroke="#ac765d" fill="none"/>
   <ellipse cx="86" cy="77" rx="21" ry="14" fill="#755051" stroke="#e1a493" stroke-width="2"/>
   <ellipse cx="354" cy="77" rx="21" ry="14" fill="#755051" stroke="#e1a493" stroke-width="2"/>
   <g text-anchor="middle" font-size="19" font-family="Georgia, serif" font-weight="700">
    <text x="86" y="83" fill="#ffdcc2">11</text><text x="219" y="70" fill="#492a38">35</text><text x="354" y="83" fill="#ffdcc2">22</text>
   </g>
  </svg>
  <dl><div><dt>Aの手札</dt><dd><b class="mind-missed">11</b>、58</dd></div><div><dt>Bが出した札</dt><dd><b class="mind-on-table">35</b> <span>（手札に70）</span></dd></div><div><dt>Cの手札</dt><dd><b class="mind-missed">22</b>、84</dd></div></dl>
 </div>
 <div class="mind-continue"><h3>同じレベルを続ける</h3>
  <ol>
   <li><strong>いったん止める。</strong>35より小さい札を持つAとCが知らせます。</li>
   <li><strong>11と22を脇に置く。</strong>チーム全体のHPは<span class="mind-one-loss">−1</span>。1枚につき1つではありません。ここでHPが0なら負けです。</li>
   <li><strong>集中し直し、残った札から再開。</strong>HPが残っていれば、配り直さずに58 → 70 → 84を目指します。35は場に残ります。</li>
  </ol>
 </div>
</div>
<p class="mind-note">図は説明用のオリジナルイラストです。公式カードや製品の画像ではありません。</p>
<a class="mind-example-return" href="#mind-example">1枚だけ飛ばした、最初の例に戻る</a>
</section>
<section class="mind-section" id="mind-star"><p class="mind-kicker">04 / 手裏剣</p><h2>全員の一番小さい札を、1枚ずつ外す</h2><p>誰でも挙手して提案できます。全員が同意したら手裏剣を1つ消費し、手札が残っている人は自分の最小の札を1枚ずつ表にして脇へ置きます。それから集中し直して続けます。</p></section>
<section class="mind-section mind-end" id="mind-finish"><p class="mind-kicker">05 / 勝敗</p><h2>最後のレベルを越えれば、全員の勝ち</h2><p>HPを残したまま全員が手札をなくせばレベルクリア。指定のレベルではカードの表示に従い、HPか手裏剣を受け取ります。最後のレベルをクリアすれば全員の勝ち。HPが0になれば全員の負けです。</p></section>
<footer class="mind-foot"><p>対象：2018年発売のアークライト日本語版の基本ルール。『エクストリーム』や追加のブラインドモードは含めません。</p><a href="{u('games/the-mind/')}">ザ・マインドの作品情報</a><a href="{JP}">アークライト公式</a><a href="{NSV}">NSV公式ルール（英語PDF）</a></footer>
</article>''',
        PATH, extra=f"<style>{STYLE}</style>")
