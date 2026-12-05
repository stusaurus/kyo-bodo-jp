"""Original darkroom editorial illustration for the standard Geistesblitz."""
PATH = "guides/rules/geistesblitz/"
JP = "https://www.mobius-games.co.jp/Zoch/GeistersBlitz.html"
ZOCH = "https://www.zoch-verlag.com/zoch_de/kategorien/familienspiele/geistesblitz-601129800-de.html"
PDF = "https://pim.simba-dickie.com/Product/Zoch/Young%20%26%20Wild/601129800%20Geistesblitz/099%20Middleware%20%28Import%20only%29/601129800_Geistesblitz_Rules-online_DE-EN-FR-IT.pdf"

ART = """<svg viewBox="0 0 430 246" role="img" aria-labelledby="gb-ill" xmlns="http://www.w3.org/2000/svg">
<title id="gb-ill">暗室で赤い光を受ける古いカメラと、色を探す三本の光</title>
<defs>
 <linearGradient id="gb-wall" x2="0" y2="1"><stop stop-color="#321e31"/><stop offset="1" stop-color="#211c29"/></linearGradient>
 <linearGradient id="gb-edge"><stop stop-color="#ba5958"/><stop offset=".49" stop-color="#f4b879"/><stop offset="1" stop-color="#784553"/></linearGradient>
 <radialGradient id="gb-lens"><stop stop-color="#9cc0bf"/><stop offset=".29" stop-color="#4b7c80"/><stop offset=".64" stop-color="#50394a"/><stop offset="1" stop-color="#171b30"/></radialGradient>
 <pattern id="gb-grain" width="7" height="8" patternUnits="userSpaceOnUse"><path d="M0 7h2m4-4h1" stroke="#d7947a" opacity=".2" fill="none"/></pattern>
</defs>
<rect width="430" height="246" rx="3" fill="url(#gb-wall)"/>
<path d="M15 224h400M22 24h382v195H22z" stroke="#8d5c62" opacity=".6" fill="none"/>
<path d="M25 206 209 179 403 209v24H25Z" fill="#251e2e"/>
<path d="M40 29h350v194H40z" fill="url(#gb-grain)"/>
<ellipse cx="204" cy="208" rx="142" ry="17" fill="#160f19" opacity=".7"/>
<path d="M335 18v33m-21 8 8-11h30l8 11z" fill="#55434b" stroke="#d08b74" stroke-width="2"/>
<path d="M316 61h41l-12 16h-17z" fill="#eb835e"/>
<path d="M324 74 251 182h125L351 74" fill="#b04756" opacity=".15"/>
<path d="M225 128 397 97 397 115Z" fill="#ce6966" opacity=".62"/><path d="M229 137 397 143 397 159Z" fill="#99bca9" opacity=".53"/><path d="M229 149 392 188 386 200Z" fill="#9b82ba" opacity=".5"/>
<g transform="translate(69 69)">
<path d="M4 25 29 7l98 5 20 20v87l-23 12H15L4 112Z" fill="#43303d" stroke="#df9b70" stroke-width="2.2"/>
<path d="M6 35h111v88H13L6 111z" fill="#272634" stroke="#95515b" stroke-width="2"/>
<path d="M28 6v-7h36v8m39 2V3h19v9m-99 13 7-11h56l9 10Z" fill="#65505a" stroke="#dc9d73" stroke-width="2"/>
<path d="M7 37h108m-99 70h96M118 34v82" fill="none" stroke="#8a5b69" opacity=".65"/>
<circle cx="102" cy="74" r="43" fill="#272433" stroke="url(#gb-edge)" stroke-width="4"/>
<circle cx="102" cy="74" r="33" fill="url(#gb-lens)" stroke="#776573" stroke-width="2"/>
<circle cx="102" cy="74" r="21" fill="none" stroke="#c8ae9b" stroke-opacity=".64" stroke-width="1.1"/>
<path d="M85 59q14-15 29-7m-22 7 3-2m24 34 6-6" stroke="#e4dfad" opacity=".67" stroke-width="2" fill="none"/>
<rect x="17" y="44" width="25" height="13" rx="2" fill="#a17a66" stroke="#efbea2"/>
<circle cx="27" cy="88" r="6" fill="#9a6963" stroke="#be8d69"/>
</g>
<path d="M286 209h63m-18-7 24 7-24 7m-274-6h22M58 151l-19 13m353-68 15-8m-15 57 21 2" stroke="#d89475" stroke-opacity=".64" fill="none"/>
</svg>"""

CSS = """
.gb{--gb-ink:#f6e5d0;--gb-muted:#e3c7b1;--gb-line:#775562;--gb-gold:#f8d191;max-width:1080px;margin:24px auto 48px;color:var(--gb-ink);background:#28222e;border:1px solid #654d5d;line-height:1.68}
.gb h1,.gb h2{font-family:'Yu Mincho','Hiragino Mincho ProN','Noto Serif CJK JP',serif;color:var(--gb-ink);line-height:1.18;letter-spacing:-.018em}
.gb h1{font-size:clamp(29px,5vw,62px);margin:.28em 0 .36em}.gb h2{font-size:clamp(22px,3vw,34px);margin:0 0 .5em}
.gb p{margin:0 0 11px;color:inherit}
.gb a{color:#ffda9d;text-decoration:underline;text-underline-offset:.22em}
.gb a:hover,.gb a:focus-visible{color:#fff0cb}.gb-nowrap{white-space:nowrap}.gb a:focus-visible,.gb summary:focus-visible{outline:3px solid #ffc583;outline-offset:3px}
.gb-kicker{font-size:12px;letter-spacing:.12em;font-weight:800;color:#e8b59c!important}
.gb-hero{display:grid;grid-template-columns:1fr 1.1fr;align-items:center;gap:24px;padding:clamp(18px,3.8vw,39px);border-top:4px solid #9d5559}
.gb-hero .gb-lead{font-size:clamp(16px,2.15vw,23px);font-weight:800;color:#fbe6c5}
.gb figure{margin:0;min-width:0}.gb-hero svg{width:100%;max-height:263px;display:block}
.gb figcaption,.gb-note{font-size:12px;line-height:1.5;color:var(--gb-muted);margin-top:5px}
.gb .gb-tabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin:0;padding:0;border-block:1px solid var(--gb-line)}
.gb .gb-tabs a{display:flex;align-items:center;justify-content:center;min-height:46px;text-align:center;padding:4px;font-size:14px;font-weight:800}
.gb .gb-tabs a+a{border-left:1px solid var(--gb-line)}
.gb-file{padding:22px clamp(14px,3vw,31px);border-bottom:1px solid var(--gb-line);scroll-margin-top:96px}
.gb-file ol{padding-left:1.35em;margin:.35em 0 .9em}
.gb-samples{display:grid;grid-template-columns:1fr 1.2fr;gap:14px}
.gb-sample{border:1px solid var(--gb-line);border-top:3px solid #ad676a;background:#332936;padding:13px 15px}
.gb-sample:last-child{border-top-color:#9dbca8}
.gb-sample h3{margin:0 0 8px;font-size:18px;color:#f7e2c8}
.gb-sample .gb-strip{font-weight:750;font-size:15px;color:#f8ce9e}
.gb-eliminate{margin:10px 0 11px}.gb-eliminate>div{display:grid;grid-template-columns:minmax(75px,1fr) minmax(91px,1.25fr);gap:5px;border-top:1px solid #775964;padding:5px 0;font-size:14px}
.gb-eliminate dd{margin:0;color:#e7c7b3}.gb-eliminate .gb-answer{color:#ffe1a1;font-weight:800}
.gb-details{border-top:1px solid var(--gb-line);padding:3px 0 0}
.gb-details summary{min-height:44px;display:flex;align-items:center;cursor:pointer;font-weight:800}
.gb-details summary::before{content:'＋';color:#ffc690;margin-right:.35em}
.gb-details[open] summary::before{content:'－'}
.gb-links{display:flex;flex-wrap:wrap;gap:4px 16px}.gb-links a{display:inline-flex;align-items:center;min-height:44px;font-size:13px}
@media(max-width:620px){.gb{margin-top:12px}.gb-hero,.gb-samples{grid-template-columns:minmax(0,1fr)}.gb-hero{gap:8px}.gb-hero svg{max-height:156px}.gb-file{padding-block:17px}}
"""

def render_geistesblitz_rules(shell, u, asset):
    game = u("games/geistesblitz/")
    return shell(
        "おばけキャッチの遊び方｜取るコマを2つの例で図解",
        "通常のおばけキャッチのルール。色も形もぴったりなら取る、ぴったりがなければ色も形もない1つを探す。2つの例と勝ち方を解説。",
        f"""<article class="gb" aria-labelledby="gb-title">
<header class="gb-hero"><div><p class="gb-kicker"><a href="{game}">おばけキャッチの作品情報</a> / 通常版</p>
<h1 id="gb-title">おばけキャッチ<span class="gb-nowrap">の遊び方</span></h1><p class="gb-lead">同じコマを取る？ 写っていないコマを探す？</p>
<p>色がおかしく写るカメラの写真を見て、正しいコマをいち早く取るゲーム。早さだけでなく、途中で考え方を切り替えられるかが勝負です。</p></div>
<figure>{ART}<figcaption>暗室のイラストは独自制作。実物のカードやコマではありません。</figcaption></figure></header>
<nav class="gb-tabs" aria-label="遊び方の目次"><a href="#gb-setup">準備</a><a href="#gb-example">2つの例</a><a href="#gb-end">勝ち方</a></nav>
<section class="gb-file" id="gb-setup"><p class="gb-kicker">01 / 写真をめくる前</p><h2>5つのコマを中央に。</h2>
<p>白いおばけ、灰色のネズミ、赤いいす、緑のボトル、青い本をテーブルの中央に輪にして置きます。カード60枚は混ぜて裏向きの山に。通常版は2〜8人、8歳以上です。</p>
<p>1枚ずつ全員に同時に見えるようめくります。順番に答えるのではなく、全員が片手で、取るコマを1個だけ選びます。</p></section>
<section class="gb-file" id="gb-example"><p class="gb-kicker">02 / 現像ノート</p><h2>見る順番は「一致」から。</h2>
<div class="gb-samples">
<figure class="gb-sample"><h3>A｜色も形も同じ</h3><p class="gb-strip">写っているもの：青い本 ＋ 白いネズミ</p><p>青い本はテーブルにある色・形と両方一致。<strong>青い本</strong>を取ります。白いネズミの形や色が別のコマと共通でも、ここで消去法にはしません。</p><figcaption>色や形の一方だけでは一致になりません。</figcaption></figure>
<figure class="gb-sample"><h3>B｜ぴったりのコマなし</h3><p class="gb-strip">写っているもの：赤い本 ＋ 緑のネズミ</p>
<dl class="gb-eliminate"><div><dt>青い本</dt><dd>形が写っている</dd></div><div><dt>灰色のネズミ</dt><dd>形が写っている</dd></div><div><dt>赤いいす</dt><dd>色が写っている</dd></div><div><dt>緑のボトル</dt><dd>色が写っている</dd></div><div class="gb-answer"><dt>白いおばけ</dt><dd>色も形も写っていない</dd></div></dl>
<figcaption>取るのは白いおばけ。二つの例は説明用で、実物カードの再現ではありません。</figcaption></figure></div></section>
<section class="gb-file" id="gb-end"><p class="gb-kicker">03 / 写真を集める</p><h2>正しく取ると1枚。山札がなくなれば終了。</h2>
<p>最初に正しく取った人がめくったカードを受け取り、次のカードをめくります。間違ったコマを取った人は、獲得済みのカードがあれば1枚渡し、正解した人がその分も受け取ります。最後にカードが最も多い人が勝ちです。</p>
<details class="gb-details"><summary>本が写ったら声で答える遊び方（原版の追加ルール）</summary><p>通常のコマ選びは同じ。カードに本が写っているときは、本が正解かどうかに関係なく、コマを取らずに答えを声に出します。本が写っていなければコマを取ります。判定と失点の詳しい扱いは原版元の説明書を参照してください。</p></details>
<p class="gb-links"><a href="{JP}">日本の発売元・通常版の説明</a><a href="{PDF}">原版元の説明書（PDF・英語ほか）</a><a href="{game}">作品情報と購入先に戻る</a></p></section>
</article>""", PATH, extra=f"<style>{CSS}</style>")
