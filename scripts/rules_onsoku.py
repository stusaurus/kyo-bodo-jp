"""Original static editorial guide, Japanese Onsokuhanten, JAN 4571345800946."""

PATH = "guides/rules/onsoku-hanten/"
PUBLISHER = "https://sugorokuya.jp/p/onsoku-hanten"
RULES = "https://suppe.sugorokuya.jp/items/220112"

WOK = """<svg class="os-wok" viewBox="0 0 545 382" width="545" height="382" aria-hidden="true" focusable="false">
<defs>
<radialGradient id="os-flame"><stop stop-color="#f6a052" stop-opacity=".52"/><stop offset="1" stop-color="#933c31" stop-opacity="0"/></radialGradient>
<pattern id="os-grain" width="13" height="9" patternUnits="userSpaceOnUse"><path d="M1 2h3m5 4h2M6 0l1 1" stroke="#ffcb8d" stroke-width=".65" opacity=".26"/></pattern>
<linearGradient id="os-iron" x2=".21" y2="1"><stop stop-color="#582e28"/><stop offset="1" stop-color="#241515"/></linearGradient>
</defs>
<path d="M0 0h545v382H0z" fill="url(#os-grain)"/>
<circle cx="263" cy="213" r="178" fill="url(#os-flame)"/>
<circle cx="263" cy="213" r="141" fill="none" stroke="#f2b572" stroke-width="1.8" stroke-dasharray="2 8" opacity=".5"/>
<g transform="rotate(-11 286 194)">
<path d="M348 224h144q24 0 22 16t-22 16H331" fill="#60362d" stroke="#241515" stroke-width="6"/>
<path d="M447 229h40q20 0 20 8h-62" fill="#996043"/>
<path d="M132 211q-32-22-46 2-7 15 39 30" fill="none" stroke="#2d1919" stroke-width="12" stroke-linecap="round"/>
<path d="M124 207h248q-16 86-103 115-25 8-50 0-78-22-95-115Z" fill="url(#os-iron)" stroke="#281715" stroke-width="7"/>
<path d="M142 252q51 52 123 46" fill="none" stroke="#bc6b4c" stroke-width="4" stroke-linecap="round" opacity=".72"/>
<ellipse cx="248" cy="205" rx="125" ry="35" fill="#44231e" stroke="#f4ab70" stroke-width="7"/>
<path d="M148 212q29 16 98 16 70 0 105-18" stroke="#d18a58" fill="none" stroke-width="3"/>
</g>
<g fill="none" stroke-width="5" stroke-linecap="round"><path d="M204 175q-33-39-7-72t-12-57M246 158q31-23 14-43t13-65M307 190q-10-39 30-55t33-47" stroke="#ffdc98" opacity=".77"/><path d="M184 133q-29-4-53-32m205 81q57-19 79-43" stroke="#f9a46b" stroke-width="3"/></g>
<g fill="#fbc77e"><path d="m155 165 18-26 7 15-14 12zM311 82l22-19 2 17-12 15zM389 179l20-15 11 8-18 21z"/><circle cx="227" cy="64" r="3"/><circle cx="261" cy="184" r="4"/><circle cx="119" cy="147" r="5"/></g>
<g fill="#96a577"><path d="m226 132 15-19 9 7-20 19zM291 150l26-12 2 10-23 9zM417 104l22-11 5 7-20 11z"/><circle cx="159" cy="85" r="4"/></g>
<path d="M57 316h106m-87 14h62m247-30h82m-67 14h45" stroke="#f6ae76" stroke-width="2.5" opacity=".69" stroke-linecap="round"/>
</svg>"""

CSS = """
.os-guide{--ink:#301d19;--red:#7d2e29;--paper:#fff2da;max-width:1090px;margin:12px auto 52px;padding:0 clamp(8px,3vw,25px);font-size:1rem;color:var(--ink);line-height:1.72}
.os-guide *{box-sizing:border-box}.os-guide :is(h1,h2,h3,p,ol,ul,figure){margin:0}.os-guide a{color:#752720;text-underline-offset:.19em}.os-guide a:focus-visible{outline:3px solid #963526;outline-offset:3px}
.os-cover{isolation:isolate;position:relative;display:grid;grid-template-columns:minmax(0,1.04fr) minmax(0,1fr);align-items:center;overflow:hidden;color:#ffefd3;background:linear-gradient(111deg,#4b251f,#793a31 67%,#854337);border-top:8px solid #40241e;border-bottom:5px solid #d99b50}
.os-mast{padding:clamp(18px,5vw,52px);z-index:1}.os-guide h1{margin:6px 0 11px;font-size:clamp(31px,5vw,58px);line-height:1.1;font-weight:900;letter-spacing:-.035em}.os-guide h1 small{display:block;font-size:.52em;margin-top:.27em;letter-spacing:.04em}
.os-label{display:block;font-weight:820;letter-spacing:.085em;font-size:.82rem;color:#7d2e29}.os-cover .os-label{color:#ffcc88}.os-cover p{font-size:clamp(.94rem,1.8vw,1.14rem)}.os-cover .os-facts{margin-top:13px;font-size:.86rem;color:#ffdfa9;font-weight:750}
.os-wok{display:block;width:100%;height:auto}
.os-nav{display:flex;gap:0 16px;flex-wrap:wrap;border-bottom:1px solid #b77f65}.os-guide :is(.os-nav a,.os-link){display:inline-flex;align-items:center;min-height:44px;font-weight:750}
.os-setup,.os-finish{margin:24px 0 0;scroll-margin-top:90px}.os-guide h2{font-size:clamp(22px,3.4vw,34px);line-height:1.25;margin:4px 0 9px}.os-guide h3{font-size:1rem;line-height:1.4}
.os-ticket{position:relative;margin:24px 0 0;scroll-margin-top:90px;background:var(--paper);border-block:3px double #9b5945;padding:clamp(13px,4.3vw,36px)}
.os-ticket figure{margin-top:14px!important}.os-queue{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}
.os-queue li{position:relative;display:grid;align-content:start;gap:4px;padding:12px;background:#fffaf0;border-top:3px solid #a04737;border-bottom:1px dashed #ae795d}.os-queue li:last-child{border-top-color:#465f48}
.os-queue small{font-weight:780;color:#6d392b}.os-word{font-size:clamp(22px,3vw,32px);font-weight:900;line-height:1.2}.os-queue strong{white-space:nowrap}.os-mark{border-bottom:3px dotted #935a43}.os-end{color:#39523d}
.os-aside{margin:13px 0 0;padding:10px 12px;border-left:4px solid #8e4230;background:#f3dcc5}.os-ticket figcaption{font-size:.86rem;margin-top:10px;color:#533a2c}
.os-finish ol{padding-left:1.35em;margin-top:8px}.os-finish li+li{margin-top:.29em}
.os-footer{margin-top:20px;border-top:1px solid #ac7957;font-size:.93rem;color:#533a2c}.os-footer p{padding-top:8px}
@media(max-width:610px){.os-cover{display:block;min-height:0}.os-mast{padding-bottom:0}.os-wok{height:154px;object-fit:contain;margin-block:-4px 1px}.os-queue{grid-template-columns:minmax(0,1fr);gap:7px}.os-queue li{grid-template-columns:minmax(0,4.9rem) minmax(0,1fr);column-gap:9px;padding:9px}.os-queue small{grid-column:1/-1}.os-queue p{font-size:.91rem}.os-word{align-self:start}.os-facts{white-space:normal}}
"""


def render_onsoku_rules(shell, u, asset):
    body = f"""
<article class="os-guide" aria-labelledby="os-title">
<header class="os-cover"><div class="os-mast"><span class="os-label">早出し勝負 ／ 注文伝票</span>
<h1 id="os-title">音速飯店<small>の遊び方</small></h1>
<p>いま続けられる具材を見つけて、声と一緒に出す。手札を出し切った人は次の試合へ。</p>
<p class="os-facts">2〜6人 · 約15分 · 6歳から</p></div>{WOK}
</header>
<nav class="os-nav" aria-label="このガイドの目次"><a href="#os-start">準備</a><a href="#os-service">注文の流れ</a><a href="#os-final">勝敗</a></nav>
<section class="os-setup" id="os-start"><span class="os-label">01 ／ 開店前</span><h2>順番はなし。全員いっせいに。</h2>
<p>中央にトレイを置き、各自の札の束は伏せておきます。「ちゅうもーん！」の声で、全員が自分の束を見ます。料理名の始まりを出せる人が、新しい注文を始めます。</p></section>
<section class="os-ticket" id="os-service"><span class="os-label">02 ／ 注文伝票</span><h2>「チャー」のあと、出せる一声は？</h2>
<p>始まっている料理につながる札を探し、その札の名前を声に出しながらトレイへ。出す人は同じでなくてかまいません。</p>
<figure><ol class="os-queue" aria-label="一つの料理ができ、次の料理が始まる流れ">
<li><small>一声め｜料理を始める</small><b class="os-word os-mark">チャー</b><p>Aさんが先に出す。別の料理はまだ始められません。</p></li>
<li><small>続く一声｜完成</small><b class="os-word os-mark">ハン</b><p>Bさんが出して<strong>チャーハンが完成</strong>。また別の料理を始められます。</p></li>
<li><small>次の注文｜別の料理</small><b class="os-word os-end">ミソ</b><p>今度はCさんが最初に出す。次の料理が始まります。</p></li>
</ol><figcaption>伝票と中華鍋は遊び方を説明するオリジナル図解です。実際のカードや商品内容ではありません。</figcaption></figure>
<div class="os-aside"><h3>「とりけし」で割り込むなら、料理が完成する前</h3><p>途中の料理に「とりけし」を出したら、その注文は取り消し。次はまた料理名の始まりからです。</p></div>
<a class="os-link" href="{u('scenes/laugh/')}#experience-onsoku-hanten">笑えるゲームをもっと見る</a></section>
<section class="os-finish" id="os-final"><span class="os-label">03 ／ 試合のあと</span><h2>先に出し切ると、次の試合へ</h2>
<ol><li>全部出し切ったら「あがり！」と宣言します。その人は次の試合に進みます。</li>
<li>手札のある人が最後の1人になったとき、または残った人の誰も出せなくなったとき、その試合が終了。手札が残った人は脱落します。</li>
<li>進出者だけで繰り返し、最後に残った1人が優勝です。</li></ol></section>
<footer class="os-footer"><a class="os-link" href="{u('games/onsoku-hanten/')}">音速飯店の商品情報に戻る</a>
<p>出典：<a href="{PUBLISHER}">すごろくやの製品情報</a>・<a href="{RULES}">公式の遊び方紹介</a>（日本語版・2022年・JAN 4571345800946）</p></footer>
</article>
"""
    return shell("音速飯店の遊び方｜チャーハンの早出しと「とりけし」を図解",
                 "音速飯店の日本語版を解説。全員いっせいに出す仕組み、チャーハンの作り方、とりけしを使うタイミング、勝敗をオリジナル図解で紹介。",
                 body, PATH, extra=f"<style>{CSS}</style>")
