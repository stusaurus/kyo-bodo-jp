"""Original static editorial guide for one standard Nanjamonja deck."""
PATH = "guides/rules/nanjamonja/"
PUBLISHER = "https://sugorokuya.jp/p/nanjamonja/"
RULES_GREEN = "https://suppe.sugorokuya.jp/items/160022"
RULES_WHITE = "https://suppe.sugorokuya.jp/items/160021"

ART = """<svg class="nm-print" viewBox="0 0 460 270" aria-hidden="true" focusable="false">
<defs>
<pattern id="nm-pulp" width="11" height="11" patternUnits="userSpaceOnUse"><path d="M1 2h2m4 6h2" stroke="#f6c057" stroke-opacity=".17" stroke-width="1.1"/></pattern>
<pattern id="nm-ink" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 0l7 7m-7-3 3 3" stroke="#f6df8c" stroke-opacity=".33" stroke-width=".8"/></pattern>
</defs>
<path d="M0 0h460v270H0z" fill="url(#nm-pulp)"/>
<g stroke="#f2c564" fill="none" stroke-width="1.6" opacity=".74"><path d="M30 161q76-127 180-65t217-48" stroke-dasharray="3 7"/><path d="M74 41l-6-19m7 29-14-8m325 144 17 14m-14-25 20 1"/></g>
<g transform="translate(85 60) rotate(-12 86 70)">
<path d="M12 21h124q24 0 25 22l-1 54q0 20-22 22H65l-34 23 8-23H19Q0 117 0 100V44Q1 25 12 21Z" fill="#f3cc69" stroke="#363048" stroke-width="6"/>
<path d="M31 88q9-18 27-18t20 17q11 16 19 1t29-21" fill="none" stroke="#2c4762" stroke-width="7" stroke-linecap="round"/>
<path d="M37 103h85" stroke="#e58a6c" stroke-width="2" stroke-dasharray="2 4"/>
</g>
<g transform="translate(224 87) rotate(14 97 77)">
<path d="M9 19h144q17 3 17 18v79q0 19-18 19h-17l-3 26-23-26H20q-19 0-19-18l1-78q0-14 7-20Z" fill="#f3a987" stroke="#363048" stroke-width="6"/>
<path d="M38 90q13-20 29-19t20 16q10 17 20 1t30-21" fill="none" stroke="#33475f" stroke-width="8" stroke-linecap="round"/>
<path d="M15 22h145v108h-145z" fill="url(#nm-ink)" opacity=".48"/>
</g>
<g fill="#ecdcb0"><circle cx="55" cy="194" r="3.5"/><circle cx="165" cy="218" r="4"/><circle cx="308" cy="42" r="5"/><circle cx="428" cy="141" r="3"/><path d="M221 30v24m-12-12h24m173 164v30m-14-15h28" stroke="#ffd98c" stroke-width="2.2" stroke-linecap="round"/></g>
</svg>"""
WAVE = """<svg viewBox="0 0 48 35" aria-hidden="true"><path d="M5 24q7-15 14-4t12 0 12-9" stroke="#2b4560" stroke-width="4" stroke-linecap="round" fill="none"/></svg>"""
RING = """<svg viewBox="0 0 48 35" aria-hidden="true"><circle cx="22" cy="17" r="10" stroke="#7c3b3e" stroke-width="4" fill="none"/><circle cx="36" cy="8" r="3" fill="#7c3b3e"/></svg>"""
CSS = """
.nm-guide{--paper:#fcf1d8;--ink:#282940;--coral:#872d3b;max-width:1060px;margin:14px auto 58px;padding:0 clamp(9px,3vw,28px);color:var(--ink);line-height:1.75}
.nm-guide *{box-sizing:border-box}.nm-guide :is(h1,h2,h3,p,figure,ol){margin:0}.nm-guide a{color:#7f293a;text-underline-offset:.18em}.nm-guide a:focus-visible{outline:3px solid #834c25;outline-offset:3px}
.nm-cover{display:grid;grid-template-columns:1fr 1.07fr;align-items:center;color:#fff2c7;background:#2e425c;border-radius:4px 38px 4px 26px;border-bottom:8px solid #ce775f;overflow:hidden}
.nm-mast-copy{padding:clamp(17px,4.6vw,52px)}.nm-print{display:block;width:100%;height:auto}.nm-guide h1{font-size:clamp(27px,4.35vw,52px);margin:4px 0 12px;line-height:1.16;text-wrap:balance}
.nm-guide h1 span{white-space:nowrap}.nm-tag{display:block;font-weight:830;font-size:.79rem;letter-spacing:.08em;color:#8c3440}.nm-cover .nm-tag{color:#ffd28b}.nm-cover p{color:#f6e8bd;font-size:clamp(.93rem,2vw,1.14rem)}
.nm-jump{display:flex;gap:0 1.1rem;flex-wrap:wrap;border-bottom:1px dashed #a97d55}.nm-guide .nm-jump a,.nm-guide .nm-back{min-height:44px;display:inline-flex;align-items:center;font-weight:740}
.nm-section{margin-top:26px;scroll-margin-top:18px}.nm-guide h2{font-size:clamp(21px,3.3vw,35px);margin:5px 0 10px;line-height:1.3}
.nm-how{display:grid;grid-template-columns:1fr 1fr;gap:15px;margin-top:12px}.nm-how div{border-top:3px solid #a14a50;background:#f5ead5;padding:11px 14px}.nm-guide h3{line-height:1.4;font-size:1rem}
.nm-field{background:var(--paper);border:1px solid #b78354;border-radius:4px 23px 4px 23px;padding:clamp(12px,3vw,24px)}
.nm-track{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;padding:0;margin-top:15px!important}.nm-track li{display:grid;grid-template-rows:auto auto 1fr auto;gap:3px;padding:10px;background:#fff7e5;border:1px solid #be9870;border-top:5px solid #a75b62;border-radius:3px 11px 3px 11px}.nm-track li:last-child{border-top-color:#224e62}.nm-track svg{display:block;height:35px;width:48px}.nm-track small{font-weight:800;color:#6d3c37}.nm-pile{font-weight:780;color:#3b5260;border-top:1px dashed #b59367;padding-top:4px}.nm-note{margin-top:11px!important;font-size:.86rem;color:#55412c}.nm-field figcaption{margin-top:11px;font-weight:700}
.nm-sources{margin-top:22px;border-top:1px solid #b08456;padding-top:10px;font-size:.92rem}.nm-sources p+p{margin-top:.4em}
@media(max-width:640px){.nm-cover,.nm-how,.nm-track{grid-template-columns:1fr}.nm-mast-copy{padding-bottom:5px}.nm-print{height:140px}.nm-track li{grid-template-columns:48px 1fr;grid-template-rows:auto auto auto;column-gap:10px}.nm-track small{grid-column:1/-1}.nm-track .nm-pile{grid-column:2}.nm-track b{align-self:center}}
"""


def render_nanjamonja_rules(shell, u, asset):
    body = f"""
<article class="nm-guide" aria-labelledby="nm-title">
<header class="nm-cover">
<div class="nm-mast-copy"><span class="nm-tag">名前の採集帳 / シロ・ミドリ</span><h1 id="nm-title"><span>ナンジャモンジャ</span><wbr><span>の遊び方</span></h1>
<p>初めてなら名付ける。もう会っていたら、付けた名前を思い出す。</p>
<p>1箱で2〜6人・15分・4歳から</p></div>{ART}
</header>
<nav class="nm-jump" aria-label="このガイドの目次"><a href="#nm-play">準備と手番</a><a href="#nm-example">3枚の流れ</a><a href="#nm-finish">勝敗</a></nav>
<section class="nm-section" id="nm-play"><span class="nm-tag">01 / 1箱で始める</span><h2>めくるのは順番。呼ぶのは全員。</h2>
<p>シロかミドリのどちらか1箱（60枚）を混ぜ、裏向きの山にします。手番の人は1枚めくって、みんなに見えるよう中央に置きます。場に札があれば、その上に重ねます。</p>
<div class="nm-how"><div><h3>まだ名前のない生き物</h3><p>めくった人が好きな名前を付けます。場の山はそのままで、次の人がめくります。</p></div>
<div><h3>もう名前のある生き物</h3><p>めくった人に限らず全員が名前を呼べます。最初に正しい名前を言った人が、めくった札を含む中央の山をすべて取ります。</p></div></div></section>
<section class="nm-section nm-field" id="nm-example"><span class="nm-tag">02 / 名前が戻ってくる瞬間</span><h2>全部で3枚、最後の1枚だけじゃない</h2>
<p>波線と輪は、見分け方を説明するために描いた記号です。実際の商品カードやキャラクターではありません。</p>
<figure><ol class="nm-track" aria-label="最初に名付け、再登場で中央の山を取る例">
<li><small>1枚目｜初登場</small>{WAVE}<b>「なみなみ」と名付ける</b><p class="nm-pile">場に1枚</p></li>
<li><small>2枚目｜別の初登場</small>{RING}<b>「まるぽち」と名付ける</b><p class="nm-pile">場に2枚</p></li>
<li><small>3枚目｜同じ絵が再登場</small>{WAVE}<b>「なみなみ！」</b><p class="nm-pile">先に正解した人が3枚取る</p></li></ol>
<figcaption>取るのは、名前を当てた1枚だけでなく、中央に重なっている全部です。</figcaption></figure>
<p class="nm-note">誰が先か決められないときは、誰も取らず山をそのまま残します。場を取ったときは、次の手番から新しい場の山を作ります。</p>
<a class="nm-back" href="{u('scenes/laugh/')}#experience-nanjamonja">笑えるゲームをもっと比べる</a></section>
<section class="nm-section" id="nm-finish"><span class="nm-tag">03 / 取った枚数を数える</span><h2>山札が尽きたら、集めた枚数で勝負</h2>
<p>最後に各自が獲得した枚数を数え、いちばん多い人が勝ちます。この資料は1箱で遊ぶ基本の流れです。「誰かと同じ？」を使うときや、シロとミドリを混ぜて遊ぶときは公式説明をご覧ください。</p></section>
<footer class="nm-sources"><p><a href="{u('games/nanjamonja/')}">ナンジャモンジャの商品情報に戻る</a></p>
<p>出典：<a href="{PUBLISHER}">すごろくやの製品情報</a>・公式の遊び方 <a href="{RULES_WHITE}">シロ</a> / <a href="{RULES_GREEN}">ミドリ</a></p></footer>
</article>
"""
    return shell("ナンジャモンジャの遊び方｜名付けと早呼びを3枚で図解",
                 "ナンジャモンジャのシロ・ミドリを1箱で遊ぶ基本ルール。初めての名前付け、再登場で早く呼ぶと取れる場の山、勝敗をオリジナル図解で紹介します。",
                 body, PATH, extra=f"<style>{CSS}</style>")
