"""Preview-only Japanese basic rules for Sugorokuya's White and Green editions."""
PATH = "guides/rules/nanjamonja/"
PUBLISHER = "https://sugorokuya.jp/p/nanjamonja/"
WHITE = "https://suppe.sugorokuya.jp/items/160021"
GREEN = "https://suppe.sugorokuya.jp/items/160022"

# Original editorial paper constructions, not any of the published characters.
MARKS = {
    "kite": '<path d="M19 31 50 10 81 31 54 78 46 78Z" fill="#d47935"/><path d="m21 31 29 5 30-5-26 47Z" fill="#b45433"/><path d="m50 10 4 68m-33-47 59 0" fill="none" stroke="#ffd495" stroke-width="2"/><path d="M51 76c-10 3-25 9-16 21m5-16-9 2m7 6-7 5" fill="none" stroke="#87533e" stroke-width="2"/>',
    "arch": '<path d="M20 74V38a30 30 0 0 1 60 0v36H63V39a13 13 0 0 0-26 0v35Z" fill="#517970"/><path d="M20 71V38a30 30 0 0 1 60 0" fill="none" stroke="#c1d5b1" stroke-width="2"/><path d="M21 61h16m-16 6h16m26-6h16m-16 6h16" stroke="#193f39" stroke-width="1.7"/>',
}
def marker(shape="kite"):
    return f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{MARKS[shape]}</svg>'

HERO = '''<svg viewBox="0 0 478 300" role="img" aria-labelledby="nn-art" focusable="false">
<title id="nn-art">紙のたことアーチの絵。別々に名前を書いた紙片が添えられている。</title>
<defs><pattern id="nn-dots" x="0" y="0" width="13" height="13" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#f9dba2" opacity=".34"/></pattern>
<linearGradient id="nn-paper" x2="0" y2="1"><stop stop-color="#fff6df"/><stop offset="1" stop-color="#e9cb96"/></linearGradient></defs>
<path d="M18 39Q110 25 143 30T326 20L454 41l-7 222q-177 14-205 6T20 274Z" fill="#203e35"/>
<path d="M25 49 442 31l7 229-425 7Z" fill="url(#nn-dots)"/>
<path d="M49 204q41 27 89 18t116 24m16-183q49-21 86 0t59 21" fill="none" stroke="#edc487" stroke-width="2" stroke-dasharray="4 6"/>
<path d="m60 89 145-36 47 162-147 39Z" fill="#1b2c24" opacity=".65"/>
<path d="m45 79 149-36 49 163-148 41Z" fill="url(#nn-paper)" stroke="#dfb771" stroke-width="2"/>
<path d="m57 86 128-31 45 144-126 35Z" fill="none" stroke="#8b764d" stroke-dasharray="4 4"/>
<g transform="translate(75 73) scale(1.25)">'''+MARKS["kite"]+'''</g>
<path d="m108 193 90-19 9 27-92 20Z" fill="#f4dda9"/>
<path d="m123 204 63-14" stroke="#8b6751" stroke-width="3" stroke-linecap="round"/>
<path d="m270 96 136 26-30 131-137-30Z" fill="#1b2c24" opacity=".65"/>
<path d="m264 86 136 27-32 132-135-29Z" fill="#f4eee0" stroke="#d9c9a6" stroke-width="2"/>
<path d="m273 98 115 22-24 111-118-23Z" fill="none" stroke="#9b9875" stroke-dasharray="4 4"/>
<g transform="translate(262 114) scale(1.04)">'''+MARKS["arch"]+'''</g>
<path d="m271 194 78 18" stroke="#758172" stroke-width="3" stroke-linecap="round"/>
<path d="M387 55l5-16m11 22 11-11m-8 20 17-1M39 227l-13 7m24 1-8 17" stroke="#ffc982" stroke-width="3" stroke-linecap="round"/>
</svg>'''
CSS = '''
.nn{--ink:#203c31;--accent:#873f26;max-width:1080px;margin:18px auto 52px;padding-inline:clamp(12px,3.5vw,30px);color:var(--ink);font-size:16px;line-height:1.65}
.nn :is(p,h1,h2,h3,figure,ol){margin:0}.nn *{box-sizing:border-box}.nn a{color:#285f48;text-decoration-thickness:1.5px;text-underline-offset:4px}.nn :is(a,summary):focus-visible{outline:3px solid #a85c2d;outline-offset:3px}
.nn-hero{overflow:hidden;display:grid;grid-template-columns:1.05fr 1fr;gap:14px;padding:clamp(20px,4vw,43px);align-items:center;border-radius:10px 10px 40px 10px;background:#284a3e;color:#fff1d8}
.nn-hero a{color:#ffe1a7}.nn-hero p{max-width:27em}.nn-hero h1{font-size:clamp(29px,4.75vw,56px);line-height:1.17;letter-spacing:-.06em;margin:8px 0 16px}.nn-title-word,.nn-title-tail{display:block}.nn-title-word{white-space:nowrap}.nn-title-tail{font-size:.64em;letter-spacing:.012em;margin-top:3px}.nn-hero strong{display:block;font-size:clamp(19px,3vw,30px);line-height:1.4;margin-bottom:8px}
.nn-eyebrow{font-size:.81rem;letter-spacing:.11em;font-weight:750}.nn-hero svg{display:block;width:100%;height:auto}.nn-hero figcaption{font-size:.77rem;color:#ffebc6;text-align:center}
.nn-nav{display:flex;flex-wrap:wrap;gap:0 15px;border-bottom:1px solid #c9c1a8;margin-top:9px}.nn-nav a:nth-child(n){display:inline-flex;align-items:center;min-width:44px;min-height:44px;font-size:.9rem}
.nn section{padding:clamp(22px,4vw,42px) 0;border-bottom:1px solid #c9c1a8;scroll-margin-top:108px}.nn section h2{font-size:clamp(23px,3.8vw,36px);line-height:1.34;margin:6px 0 12px}
.nn-lanes{padding:0;display:grid;gap:9px;grid-template-columns:repeat(3,minmax(0,1fr));list-style:none;margin:16px 0 0!important}.nn-lanes li{min-width:0;padding:11px 12px 13px;background:#f5ead0;border:1px solid #d7c19a;border-radius:7px 7px 14px 7px}.nn-lanes li:nth-child(2){background:#e9eee3;border-color:#acbeaa}.nn-lanes li:last-child{background:#fff2df;border:2px solid #ac6d3d}
.nn-lanes .nn-number{font-size:.79rem;font-weight:800;color:#763e2a}.nn-lanes h3{font-size:1.07rem;margin:2px 0 5px}.nn-token{display:flex;align-items:center;gap:9px;font-weight:850;min-height:71px}.nn-token svg{width:64px;height:64px;flex:none}.nn-lanes li:last-child .nn-token{color:#854422}
.nn-sequence figcaption,.nn-scope{font-size:.88rem;color:#425449;margin-top:10px}.nn-choice{background:#f2ecdc;border-left:4px solid #836341;padding:12px 14px;margin-top:14px!important}.nn-choice b{color:var(--accent)}.nn-sources{display:flex;flex-wrap:wrap;gap:0 18px}.nn-sources a{min-height:44px;display:inline-flex;align-items:center}

.nn-editions{margin-top:16px;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:8px;background:#f2e8cf;padding:8px;border:1px solid #cbb58c;border-radius:6px 6px 17px 6px}.nn-editions>div{padding:11px 12px;background:#fffaec;border-radius:4px 4px 11px 4px}.nn-editions>div+div{background:#e5eddb}.nn-editions h3{font-size:1rem}.nn-editions b{display:block;color:#803e29;font-size:1.32rem;letter-spacing:-.035em;margin:3px 0}.nn-editions p{font-size:.88rem}.nn-editions svg{width:75px;height:35px;margin:0 0 3px;display:block}.nn-editions svg path{stroke:#694c3c;stroke-width:1.4;stroke-linejoin:round}.nn-editions svg .blank{fill:#fffdf3}.nn-editions svg .green{fill:#799981}
@media(max-width:350px){.nn-editions{grid-template-columns:1fr}}
@media(max-width:640px){.nn{margin-top:12px}.nn-hero{grid-template-columns:minmax(0,1fr);gap:0;padding:17px 16px}.nn-hero svg{max-height:170px}.nn-hero h1{font-size:clamp(28px,8.1vw,41px)}.nn section{scroll-margin-top:94px}.nn-lanes{grid-template-columns:minmax(0,1fr)}.nn-token{min-height:58px}.nn-token svg{width:50px;height:50px}.nn-nav{gap:0 11px}}
'''
def render_nanjamonja_rules(shell, u, asset):
    return shell("ナンジャモンジャの遊び方｜シロ・ミドリの基本ルール",
        "シロ・ミドリ共通の基本ルール。初めての絵に名前を付け、見覚えのある絵を呼び、中央のカードを取るまでをオリジナルの図案で紹介。", f'''
<article class="nn" aria-labelledby="nn-title">
<header class="nn-hero"><div>
<p class="nn-eyebrow"><a href="{u('games/nanjamonja/')}">ナンジャモンジャの作品情報</a> ／ 遊び方</p>
<h1 id="nn-title"><span class="nn-title-word">ナンジャモンジャ</span><span class="nn-title-tail">の遊び方</span></h1>
<strong>さっき付けた名前、もう呼べる？</strong>
<p>初めて出た絵には名前を。次に同じ絵が出たら、誰よりも先にその名前を呼びます。シロ・ミドリ共通の基本ルールです。</p></div>
<figure>{HERO}<figcaption>紙のたことアーチは図解用。実物のカードやキャラクターではありません。</figcaption></figure>
</header>
<nav class="nn-nav" aria-label="遊び方の目次"><a href="#nn-setup">準備</a><a href="#nn-example">3枚で図解</a><a href="#nn-finish">勝ち負け</a><a href="#nn-optional">別のルール</a></nav>
<section id="nn-setup"><p class="nn-eyebrow">01　卓の準備</p><h2>よく混ぜて、伏せた山を一つ。</h2>
<p>シロかミドリの一箱を使います。12種類が各5枚、合計60枚。よく混ぜ、中央に裏向きで積みます。順番に1枚ずつ全員に見えるようにめくり、出したカードを中央に重ねます。</p>
<div class="nn-editions" aria-label="箱の組み合わせと遊べる人数">
<div data-nn-edition="one"><svg viewBox="0 0 75 35" aria-hidden="true" focusable="false"><path class="blank" d="M12 29 4 10l18-7 7 19ZM16 31 14 8l21-2 2 22Z"/><path class="green" d="m46 29-4-21 20-4 4 21Z"/><path fill="none" d="m37 14 3 1m-4 3 3 1"/></svg><h3>シロかミドリ、どちらか1箱</h3><b>2〜6人</b><p>別々の絵が12種類ずつ。どちらからでも同じ基本ルールです。</p></div>
<div data-nn-edition="both"><svg viewBox="0 0 75 35" aria-hidden="true" focusable="false"><path class="green" d="M11 29 4 10l24-7 6 22ZM42 30l1-22 22 1-1 22Z"/><path class="blank" d="m26 31-7-24 23-3 6 22Z"/><path fill="none" d="m61 7 5-4m2 6 6-2"/></svg><h3>シロ＋ミドリ、2箱を混ぜる</h3><b>最大12人</b><p>同じ箱を2つではなく、絵が異なるシロとミドリを合わせます。</p></div>
</div>
<p class="nn-scope">1箱は4歳から、15分が目安。以下は1箱の例です。「おしり」「デラックス」の固有ルールは扱いません。</p></section>
<section id="nn-example"><p class="nn-eyebrow">02　名前が点になる瞬間</p><h2>「はじめまして」と「見たことある」で、することが変わる。</h2>
<figure class="nn-sequence"><ol class="nn-lanes">
<li data-name-phase="name"><span class="nn-number">1枚目　／　初めて</span><h3>めくった人が命名</h3><div class="nn-token">{marker()}<span>「そよたこ」</span></div><p>みんなに名前を伝えます。場には1枚。</p></li>
<li data-name-phase="new"><span class="nn-number">2枚目　／　別の絵</span><h3>別の名前を付ける</h3><div class="nn-token">{marker("arch")}<span>「まどやま」</span></div><p>最初のカードに重ねます。場には2枚。</p></li>
<li data-name-phase="call"><span class="nn-number">3枚目　／　最初と同じ</span><h3>今度は全員で早呼び</h3><div class="nn-token">{marker()}<span>「そよたこ！」</span></div><p>一番早く正しく呼んだ人が、今の1枚を含めて<strong>中央の3枚全部</strong>を取ります。</p></li>
</ol><figcaption>同じ絵に前と同じ名前。めくった本人だけでなく、全員に取るチャンスがあります。</figcaption></figure>
<p class="nn-choice"><b>誰が先か決められない？</b> その場では誰も取らず、中央の重なりはそのまま。次の人が上に重ねて続けます。</p></section>
<section id="nn-finish"><p class="nn-eyebrow">03　勝ち負け</p><h2>取ったカードの枚数を数える。</h2><p>山札がなくなったら終了。自分の手元に取ったカードが一番多い人の勝ちです。新しい種類にいくつ名前を付けたかでは競いません。</p></section>
<section id="nn-optional"><p class="nn-eyebrow">04　基本ルールとは別</p><h2>「誰かと同じ？」を加えるとき。</h2>
<p>加える場合だけ、各自が取った山の一番上も見ます。新しくめくった絵が誰かの獲得した山の一番上と同じなら、付けた名前ではなく「ナンジャモンジャ！」と呼びます。いち早く呼んだ人が中央のカードを取ります。</p>
<p class="nn-scope">普段の早呼びと混ぜないよう、どちらで遊ぶか先に決めておきましょう。</p></section>
<section><h2>発売元の案内</h2><div class="nn-sources"><a href="{PUBLISHER}">シロ・ミドリの違い</a><a href="{WHITE}">シロの詳しいルール</a><a href="{GREEN}">ミドリの詳しいルール</a></div><p><a href="{u('games/nanjamonja/')}">作品情報に戻る</a></p></section>
</article>''', PATH, extra=f'<meta name="robots" content="noindex, nofollow"><style>{CSS}</style>')
