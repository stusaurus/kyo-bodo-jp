"""An original static illustrated reading guide; no simulation or product art."""
PATH = "guides/rules/the-mind/"
JP = "https://arclightgames.jp/product/285fgd/"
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
/* The table pauses, but the level never rewinds. The split rail separates the two hand destinations. */
.mind-recovery{margin-top:20px!important;padding:clamp(12px,3vw,25px);color:#fff1d4;background:#302237;border-radius:7px 24px 7px 7px;border:1px solid #725268}
.mind-recovery .mind-kicker{color:#e8be86}.mind-recovery h3{font-size:clamp(1.13rem,2.2vw,1.52rem);line-height:1.4;margin:.32em 0}
.mind-pause{display:flex;gap:9px 15px;align-items:center;flex-wrap:wrap;padding:9px 0;margin:8px 0;border-block:1px solid #9e7d87;color:#ffe1a7}
.mind-pause code{font:inherit;font-weight:790;background:#f1d19b;color:#352234;padding:1px 8px;border-radius:5px}
.mind-destinations{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;margin:0;padding:0;list-style:none}
.mind-destinations>li{padding:9px 10px;border:1px dashed #baa0aa;border-radius:5px;line-height:1.5}
.mind-destinations>li+li{border-style:solid;border-color:#d8ba83}.mind-destinations strong{display:block;margin-bottom:4px}
.mind-steps{display:flex;flex-wrap:wrap;gap:7px;margin:2px 0;color:#ffe3ae;font-variant-numeric:tabular-nums}
.mind-steps b{display:grid;place-items:center;width:31px;height:30px;border:1px solid currentColor;border-radius:50%;font-size:.91rem}
.mind-recovery figcaption{margin-top:10px;font-size:.86rem;color:#f1d8b9}
@media(max-width:470px){.mind-destinations{grid-template-columns:minmax(0,1fr)}}
.mind-foot{margin-top:26px;padding-top:12px;border-top:1px solid #a88792;font-size:.88rem}.mind-foot a{min-height:44px;display:inline-flex;align-items:center;margin-right:14px}
@media(max-width:670px){.mind-night,.mind-run{grid-template-columns:minmax(0,1fr)}.mind-copy{padding:19px 15px 0}.mind-portrait{max-height:230px}.mind-score{font-size:.82rem}.mind-run{gap:15px}}
"""
def render_the_mind_rules(shell, u, asset):
    return shell("ザ・マインドの遊び方｜無言の協力・数字の順番を図解",
        "ザ・マインド日本語版の基本ルール。人数ごとの準備、手番のない数字カードの出し方、ヒットポイントと手裏剣、終了条件を図解します。",
        f'''<article class="mind-guide">
<header class="mind-night"><div class="mind-copy"><span class="mind-kicker">ザ・マインド 日本語版 / 基本</span><h1>ザ・マインドの遊び方</h1><p>誰が次に出すか、相談できない。全員の数字を小さい順に重ね、最後のレベルを一緒に越えます。</p><p>2〜4人・20分・8歳以上</p></div>{ART}</header>
<nav class="mind-nav" aria-label="このページの目次"><a href="#mind-start">準備</a><a href="#mind-play">出し方</a><a href="#mind-example">成功と失敗の例</a><a href="#mind-star">手裏剣</a><a href="#mind-finish">勝敗</a></nav>
<section class="mind-section" id="mind-start"><p class="mind-kicker">01 / 準備</p><h2>人数で、最後のレベルが変わる</h2><p>表どおりのレベルと、チームで使うヒットポイント（HP）・手裏剣を用意。レベル1を一番上にします。</p>
<table class="mind-score"><thead><tr><th scope="col">人数</th><th scope="col">最後のLv.</th><th scope="col">初期HP</th><th scope="col">手裏剣</th></tr></thead><tbody><tr><th scope="row">2人</th><td>12</td><td>2</td><td>1</td></tr><tr><th scope="row">3人</th><td>10</td><td>3</td><td>1</td></tr><tr><th scope="row">4人</th><td>8</td><td>4</td><td>1</td></tr></tbody></table>
<p>毎レベル、数字カード100枚を混ぜ、レベルと同じ枚数を1人ずつに配ります。レベル1なら1人1枚。手札は互いに見せません。</p></section>
<section class="mind-section" id="mind-play"><p class="mind-kicker">02 / 出し方</p><h2>時計回りには進まない</h2><p>全員が手のひらを卓上に置き、そろったら離して開始。出す人は決まっていません。自分が出すときは、自分の手札で一番小さい札を1枚、中央の山に表向きで重ねます。</p><p>目標は<strong>全員の手札を通して小さい順</strong>に出すこと。数字や出すタイミングは言葉でも合図でも伝えません。仕切り直しはできても、札を置く順番の相談はできません。</p></section>
<section class="mind-section mind-example" id="mind-example"><p class="mind-kicker">03 / 卓上の二つの例</p><h2>41を出すのが早すぎたら？</h2><p>3人でレベル1。Aは16、Bは41、Cは73を持っています。相手の数字は実際には見えません。</p><div class="mind-run">
<div><h3>全員の札を小さい順に</h3><ol aria-label="16、41、73の順"><li>16<small>A</small></li><li>41<small>B</small></li><li>73<small>C</small></li></ol><p>16 → 41 → 73。全員が出し切り、次のレベルへ。</p></div>
<div><h3>先に41を出してしまった</h3><ol aria-label="41を出し、16を脇に置き、73で続ける"><li>41<small>B</small></li><li class="mind-stop">16<small>脇へ</small></li><li>73<small>C</small></li></ol><p>16を持つAが止めます。チームのHPを1つ失い、手札に残った41未満をすべて脇へ。HPが残れば、同じレベルを続けます。</p></div></div><p class="mind-note">飛ばした札が複数でも、1回の誤りで失うHPは1つ。図は説明用で、公式カードの絵や実物ではありません。</p>
<figure class="mind-recovery" aria-labelledby="mind-recovery-title">
<p class="mind-kicker">3人・レベル2の途中</p><h3 id="mind-recovery-title">2枚飛ばしても、減るHPは1</h3>
<p>すでに13が場に出ています。仲間が24と37をまだ持っているのに、先に49が出ました。</p>
<div class="mind-pause"><strong>いったん止める</strong><span>チームのHP <code>2 → 1</code></span></div>
<ul class="mind-destinations">
<li class="mind-set-aside"><strong>49より小さい札は脇へ</strong><span class="mind-steps"><b>24</b><b>37</b></span><span>持ち主が違っても両方外す</span></li>
<li class="mind-keep"><strong>残った手札で再開</strong><span class="mind-steps"><b>62</b><b>89</b></span><span>49は場に残したまま</span></li>
</ul>
<figcaption>全員で集中し直し、手札を配り直さず同じレベルを続けます。<br>HPが0なら再開せず、全員の負けです。</figcaption></figure></section>
<section class="mind-section" id="mind-star"><p class="mind-kicker">04 / 手裏剣</p><h2>全員の一番小さい札を、1枚ずつ外す</h2><p>誰でも挙手して提案できます。全員が同意したら手裏剣を1つ消費し、手札が残っている人は自分の最小の札を1枚ずつ表にして脇へ置きます。それから集中し直して続けます。</p></section>
<section class="mind-section mind-end" id="mind-finish"><p class="mind-kicker">05 / 勝敗</p><h2>最後のレベルを越えれば、全員の勝ち</h2><p>HPを残したまま全員が手札をなくせばレベルクリア。指定のレベルではカードの表示に従い、HPか手裏剣を受け取ります。最後のレベルをクリアすれば全員の勝ち。HPが0になれば全員の負けです。</p></section>
<footer class="mind-foot"><p>対象：2018年発売のアークライト日本語版の基本ルール。『エクストリーム』や追加のブラインドモードは含めません。</p><a href="{u('games/the-mind/')}">ザ・マインドの作品情報</a><a href="{JP}">アークライト公式</a><a href="{NSV}">NSV公式ルール（英語PDF）</a></footer>
</article>''',
        PATH, extra=f"<style>{STYLE}</style>")
