"""Static handoff illustration for Gigamic Quarto Classic, standard rules."""
PATH = "guides/rules/quarto/"
JP = "https://www.cast-japan.com/common/pdf/2016PLAY_final.pdf#page=14"
RULES = "https://export.gigamic.com/wp-content/uploads/2021/01/INS-RULE_QUARTO-CLASSIC_11-2016.pdf"

ART = """<svg class="qt-art" viewBox="0 0 475 338" width="475" height="338" aria-hidden="true" focusable="false">
<defs><pattern id="qt-cloth" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 1h7m-6-1v7" stroke="#e9d4b5" opacity=".12" stroke-width=".7"/></pattern>
<linearGradient id="qt-amber" x2="1" y2="1"><stop stop-color="#f6ce93"/><stop offset="1" stop-color="#a9694d"/></linearGradient>
<radialGradient id="qt-window"><stop stop-color="#e1a670" stop-opacity=".43"/><stop offset="1" stop-color="#504766" stop-opacity="0"/></radialGradient></defs>
<path d="M0 0h475v338H0z" fill="url(#qt-cloth)"/><circle cx="232" cy="178" r="160" fill="url(#qt-window)"/>
<g fill="none" stroke="#aa9dbe" opacity=".64"><path d="M28 284 277 46m-207 252 252-252m-206 250L368 48"/><path d="m52 138 303 102M61 89l333 114M93 49l327 109" stroke-dasharray="3 6"/></g>
<g transform="translate(232 163) rotate(-18)">
<path d="m-98 76 75-19 106 19-68 32Z" fill="#2a2436" opacity=".56"/>
<path d="M-66 63V-17l55-47 76 21 4 86-55 46Z" fill="url(#qt-amber)" stroke="#563b4a" stroke-width="4"/>
<path d="m-66-17 81 24 50-50-76-21Z" fill="#f9dcb0" stroke="#7f5c59" stroke-width="3"/>
<path d="m15 7 54-50v86L14 89Z" fill="#996548" stroke="#734b47" stroke-width="3"/>
<path d="m-51 15 50 15m-48-4 48 15m-47-4 47 14m-49 0 49 14" stroke="#9d5c4a" stroke-opacity=".47" fill="none" stroke-width="1.4"/>
<path d="m-28-29 35-18 29 8-36 19Z" fill="#5a4255" stroke="#d69d75" stroke-width="2"/>
</g>
<g fill="#eccaa0"><circle cx="105" cy="115" r="4"/><circle cx="360" cy="214" r="4"/><circle cx="334" cy="66" r="3"/><path d="M77 229h25m-12-12v25m282-113h24m-12-12v24" stroke="#e6b982" stroke-width="2" stroke-linecap="round"/></g>
</svg>"""

BOARD = """<svg viewBox="0 0 360 237" width="360" height="237" class="qt-board" role="img" aria-label="4×4の盤面。下から2段目の横列の左3マスに背の高い駒。右端は空き。">
<title>高い駒が横に3個</title><rect x="36" y="14" width="288" height="202" rx="3" fill="#eadbc3" stroke="#70533e" stroke-width="2"/>
<path d="M108 14v201m72-201v201m72-201v201M36 64h288M36 115h288M36 165h288" fill="none" stroke="#98765b" stroke-width="1.1"/>
<path d="M36 115h288v50H36z" fill="#f4d9a4" opacity=".8"/><path d="M46 141h266" stroke="#936343" stroke-width="2" stroke-dasharray="4 6"/>
<g stroke-width="2.5"><rect x="62" y="121" width="22" height="38" rx="1.5" fill="#f4dfb6" stroke="#745238"/><circle cx="73" cy="129" r="3" fill="#916649"/>
<rect x="132" y="121" width="23" height="38" rx="10" fill="#66546c" stroke="#403348"/>
<rect x="204" y="121" width="23" height="38" rx="1.5" fill="#66546c" stroke="#403348"/>
<rect x="271" y="121" width="31" height="38" rx="3" fill="none" stroke="#925c45" stroke-dasharray="3 3"/></g>
</svg>"""

CSS = """
.qt-guide{--ink:#2d2536;--plum:#3c334e;--bronze:#80513a;--paper:#f8edd9;color:var(--ink);max-width:1040px;margin:14px auto 50px;padding:0 clamp(10px,3vw,26px);line-height:1.72}
.qt-guide *{box-sizing:border-box}.qt-guide :is(h1,h2,h3,p,figure,ol,dl,dd){margin:0}.qt-guide a{color:#64354d;text-underline-offset:.15em}.qt-guide a:focus-visible{outline:3px solid #8d4d35;outline-offset:3px}
.qt-cover{display:grid;grid-template-columns:1.03fr 1fr;align-items:center;background:#3c334e;color:#fdebd1;border:1px solid #755f71;border-bottom:6px double #dba770;overflow:hidden}
.qt-mast{padding:clamp(16px,5vw,49px)}.qt-label{display:block;font-size:.8rem;letter-spacing:.09em;color:#80513a;font-weight:820}.qt-cover .qt-label{color:#f1bf83}.qt-art{display:block;width:100%;height:auto}
.qt-guide h1{font-size:clamp(30px,5.4vw,56px);line-height:1.12;margin:5px 0 11px}.qt-guide h1 small{font-size:.55em;display:block;margin-top:.3em}.qt-facts{margin-top:10px!important;font-weight:750;color:#ffe1b4}
.qt-index{display:flex;gap:0 16px;flex-wrap:wrap;border-bottom:1px solid #be9c7d}.qt-guide :is(.qt-index a,.qt-link){display:inline-flex;align-items:center;min-height:44px;font-weight:750}.qt-slice{margin:24px 0 0;scroll-margin-top:90px}.qt-guide h2{font-size:clamp(22px,3.6vw,34px);line-height:1.28;margin:6px 0 10px}.qt-guide h3{font-size:1rem}
.qt-traits{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;margin:11px 0 0!important}.qt-traits div{padding:7px 9px;background:#f0e5d4;border-top:2px solid #96654b}.qt-traits dt{font-weight:810}.qt-traits dd{font-size:.88rem}
.qt-study{background:var(--paper);padding:clamp(13px,3vw,24px);border:1px solid #b18e6e;border-top:5px solid #69516c}
.qt-pair{display:grid;grid-template-columns:1.13fr 1fr;gap:17px;align-items:center;margin-top:10px!important}.qt-board{display:block;width:100%;height:auto}.qt-choices{display:grid;gap:10px}
.qt-choice{padding:8px 11px;background:#fff8ec;border-left:4px solid #8c4e40}.qt-choice strong{white-space:nowrap}.qt-choice:last-child{border-left-color:#5e694e}
.qt-study figcaption{margin-top:8px;font-size:.88rem;color:#503d37}.qt-finish{border-top:1px solid #bf9f80;padding-top:9px}.qt-finish ol{padding-left:1.45em}.qt-finish li+li{margin-top:7px}.qt-footer{margin-top:22px;border-top:1px solid #af8b6b;font-size:.93rem}
@media(max-width:640px){.qt-cover,.qt-pair{grid-template-columns:minmax(0,1fr)}.qt-mast{padding-bottom:0}.qt-art{height:147px}.qt-traits{grid-template-columns:repeat(2,minmax(0,1fr))}.qt-pair{gap:5px}}
"""


def render_quarto_rules(shell, u, asset):
    body = f"""
<article class="qt-guide" aria-labelledby="qt-title">
<header class="qt-cover"><div class="qt-mast"><span class="qt-label">二人の配置ノート ／ 通常版</span><h1 id="qt-title">クアルト<small>の遊び方</small></h1>
<p>置く駒は、相手が選ぶ。自分が渡す駒にこそ、気をつけたい4目並べ。</p>
<p class="qt-facts">2人 · 約15分 · 6歳から</p></div>{ART}</header>
<nav class="qt-index" aria-label="このガイドの目次"><a href="#qt-prep">準備と手番</a><a href="#qt-handoff">渡す駒の例</a><a href="#qt-finish">勝敗</a></nav>
<section class="qt-slice" id="qt-prep"><span class="qt-label">01 ／ 盤の外の16個から</span><h2>置く。勝っていなければ、次を渡す。</h2>
<p>4×4の盤を空にして、16個の駒を外に並べます。先に渡す人をくじで決めます。最初の人は駒を置かず、相手に1個を渡します。受け取った人が空きマスに置き、勝敗が決まらなければ、盤の外の駒を選んで相手に渡します。</p>
<dl class="qt-traits"><div><dt>色</dt><dd>明るい／暗い</dd></div><div><dt>高さ</dt><dd>高い／低い</dd></div><div><dt>形</dt><dd>丸／四角</dd></div><div><dt>上面</dt><dd>穴あり／穴なし</dd></div></dl>
<p style="margin-top:10px">縦・横・斜めに4個が並び、その4個で特徴が一つでも共通なら「クアルト！」です。4種類すべてを揃える必要はありません。</p></section>
<section class="qt-slice qt-study" id="qt-handoff"><span class="qt-label">02 ／ 一つの列だけを見比べる</span><h2>渡す駒で、右端の結果が変わる</h2>
<p>例の3個は、色・形・穴の有無がばらばら。共通しているのは「高い」だけです。</p>
<figure class="qt-pair">{BOARD}<div class="qt-choices">
<div class="qt-choice"><h3>A｜高い駒を渡す</h3><p>相手が右端へ置くと<strong>高い駒が4個</strong>。相手はその列を示して勝てます。</p></div>
<div class="qt-choice"><h3>B｜低い駒を渡す</h3><p>右端に置かれても<strong>この列では揃わない</strong>。実際の対局では、ほかの列や斜めも確認します。</p></div>
</div></figure><p style="margin-top:8px;font-size:.88rem">駒の記号と図は高低を説明するために描いたものです。実際の商品写真ではありません。</p>
<a class="qt-link" href="{u('scenes/two-player/')}#experience-quarto">2人で遊べる作品を比べる</a></section>
<section class="qt-slice qt-finish" id="qt-finish"><span class="qt-label">03 ／ 揃えた列を示す</span><h2>置いただけでなく「クアルト！」</h2>
<ol><li>4個が揃ったら「クアルト！」と宣言し、どの列で何が揃ったか示します。</li>
<li>置いた人が見落として次の駒を渡したら、その場で相手が揃った列を示し、勝つことができます。どちらもその手番中に気づかなければ、後からその列だけで勝ちにはできません。</li>
<li>16個すべてを置いても勝者がいなければ引き分け。ここでは直線だけを使う基本ルールを紹介しています。</li></ol></section>
<footer class="qt-footer"><a class="qt-link" href="{u('games/quarto/')}">クアルトの商品情報に戻る</a>
<p>出典：<a href="{JP}">CAST JAPANの通常版（GC001）製品資料</a>・<a href="{RULES}">GigamicのQuarto Classic公式説明書</a></p></footer>
</article>
"""
    return shell("クアルトの遊び方｜相手に渡す駒で変わる4目並べ",
                 "クアルト通常版の基本ルール。相手に渡す駒、色・高さ・形・穴の揃え方、クアルトの宣言と見落としたときの扱いを静的図解で解説。",
                 body, PATH, extra=f"<style>{CSS}</style>")
