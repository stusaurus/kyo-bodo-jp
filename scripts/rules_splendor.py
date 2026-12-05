"""Editorial preview. The jewel engravings and ledger are not game components."""
PATH = "guides/rules/splendor/"
JP = "https://hobbyjapan.games/splendor/"
SKU = "https://www.hobbyjapanstore.com/SHOP/3558380120841.html"
EN = "https://cdn.svc.asmodee.net/production-spacecowboys/uploads/2025/10/SCSPL01EN_SPLENDOR_RULES_LIGHT.pdf"

CSS = """
.sp-guide{--ink:#172b28;--accent:#5c3718;--rule:#b99361;--paper:#f9f2e1;max-width:1140px;margin:12px auto 55px;padding:0 clamp(12px,3vw,31px);color:var(--ink);line-height:1.68}
.sp-guide *{box-sizing:border-box}.sp-guide :is(h1,h2,h3,p,figure){margin:0}.sp-guide a{color:#126051;text-underline-offset:.19em}.sp-guide :is(a,summary):focus-visible{outline:3px solid #a55a29;outline-offset:2px}
.sp-hero{position:relative;isolation:isolate;display:grid;grid-template-columns:minmax(0,.91fr) minmax(0,1.09fr);align-items:center;overflow:hidden;background:#15342e;color:#fcf3d7;border:1px solid #9f7b4f;border-radius:15px 3px 15px 3px;box-shadow:0 16px 33px #202b2330}
.sp-hero::before{content:"";position:absolute;inset:8px;pointer-events:none;border:1px solid #b88e5c55;border-radius:11px 0 11px 0;z-index:1}
.sp-title{padding:clamp(16px,4.3vw,48px);position:relative;z-index:2}.sp-kicker{font-weight:850;letter-spacing:.12em;font-size:.79rem;color:#775026}.sp-hero .sp-kicker{color:#f1d19b}
.sp-hero h1{font-family:"Yu Mincho","Hiragino Mincho ProN","Noto Serif CJK JP",serif;font-size:clamp(34px,5.65vw,72px);line-height:1.09;letter-spacing:-.045em;margin:8px 0 14px;font-weight:800;color:white}
.sp-hero h1 span{display:block;font-family:inherit;font-size:.49em;margin-top:5px;letter-spacing:.05em;color:#e5c489}.sp-deck{max-width:23em;font-size:clamp(.92rem,1.52vw,1.12rem);color:#fcf3dd}.sp-edition{font-size:.8rem;color:#eadcc0;margin-top:9px!important}
.sp-meta{display:flex;gap:5px 8px;flex-wrap:wrap;margin-top:12px}.sp-meta span{font-weight:760;border:1px solid #d4b6897d;letter-spacing:.01em;font-size:.82rem;padding:1px 7px}
.sp-hero figure{min-width:0}.sp-engraving{display:block;width:100%;height:auto}.sp-hero figcaption{font-size:.73rem;text-align:right;padding:0 14px 9px;color:#e9e3c5}
.sp-index{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px;margin-top:9px;padding:4px!important;background:#e7dac0;border:1px solid #c8b28a}.sp-guide .sp-index a{display:grid;place-items:center;min-height:45px;text-align:center;background:#fcf3df;font-weight:800;font-size:.88rem}
.sp-section{margin-top:clamp(25px,5.1vw,56px);scroll-margin-top:16px}.sp-section h2{font-size:clamp(25px,4vw,42px);letter-spacing:-.03em;line-height:1.24;margin:0 0 10px}.sp-section p+.sp-prep{margin-top:11px}
.sp-prep{display:grid;grid-template-columns:minmax(0,1.24fr) minmax(0,.76fr);gap:12px;align-items:start}.sp-prep ol{margin:0;padding:10px 10px 10px 31px;background:#f3ebd8;border-left:3px solid #aa7b44}.sp-prep li+li{margin-top:5px}
.sp-guide table{width:100%;border-collapse:collapse;background:#fcf6e8;font-size:.9rem}.sp-guide caption{color:#4f371c;font-weight:770}.sp-guide th,.sp-guide td{text-align:center;border:1px solid #c9b795;padding:7px 5px}
.sp-choices{counter-reset:spl;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;padding:0;list-style:none;margin:10px 0}
.sp-choices li{counter-increment:spl;display:grid;grid-template-columns:36px minmax(0,1fr);gap:9px;padding:10px;background:#f7f0df;border-bottom:2px solid #846b49}
.sp-choices li::before{content:"0" counter(spl);height:34px;display:grid;place-items:center;background:#27534b;color:#fff5d0;font:700 .9rem Georgia,serif}.sp-choices li strong{display:block}.sp-choices li p{font-size:.9rem}
.sp-ledger{background:#ead9b5;border:1px solid #a58355;box-shadow:inset 0 0 0 5px #eddcba;padding:clamp(12px,3vw,24px)!important;margin:13px 0 0!important}
.sp-ledger h3{font-size:1rem;letter-spacing:.07em;color:#553819}.sp-ledger p{margin:3px 0 8px;font-size:.92rem}.sp-ledger dl{margin:10px 0 7px}
.sp-ledger dl div{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:5px;padding:7px 2px;border-top:1px solid #a28353}.sp-ledger dt{font-size:.88em;font-weight:780}.sp-ledger dd{margin:0;display:flex;flex-wrap:wrap;gap:4px 6px}
.sp-ledger dd span{display:inline-flex;align-items:center;padding:1px 6px;border:1px solid #597068;background:#f9f6e7;min-height:32px;font-weight:750;white-space:nowrap;color:#23372e}.sp-ledger dd span:last-child{background:#cee3d5}
.sp-ledger .sp-paid{background:#27534b;color:white;border-radius:3px;padding:6px 8px}.sp-ledger .sp-paid dt{color:#fff2ce}.sp-ledger figcaption{padding-top:7px;color:#514327;font-size:.8rem}
.sp-winbar{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px;margin:10px 0;background:#234c44;padding:7px}.sp-winbar span{padding:7px;background:#fbf0d7;font-size:.9rem}
.sp-guide details{padding:0 10px;border-top:1px solid #ba9a6b;margin-top:8px;background:#f6edda}.sp-guide summary{min-height:45px;cursor:pointer;font-weight:800;padding:9px 0}.sp-guide details p{padding-bottom:9px}.sp-source{background:#efe3c8;border-top:2px solid #967347;margin-top:24px;padding:12px;font-size:.85rem}
.sp-source a{display:inline-flex;align-items:center;min-height:44px;margin-right:12px}
@media(max-width:670px){.sp-hero,.sp-prep,.sp-choices{grid-template-columns:1fr}.sp-title{padding:14px 14px 3px}.sp-hero h1{margin:4px 0 6px}.sp-hero h1 span{margin-top:4px}.sp-engraving{max-height:198px}.sp-meta{margin-top:7px}.sp-index{grid-template-columns:repeat(2,minmax(0,1fr))}.sp-edition{margin-top:7px!important}.sp-winbar span{padding:5px;font-size:.78rem}}
"""

# Drawn for this guide. A jeweler's leather folio and loose cut stones, not printed tokens.
ART = '''
<svg class="sp-engraving" role="img" viewBox="0 0 600 354" aria-labelledby="sp-art-title">
<title id="sp-art-title">真鍮枠の作業台に置かれた、深緑・乳白・紫の磨いた宝石の創作画</title>
<defs>
<radialGradient id="sp-back"><stop stop-color="#467363"/><stop offset="1" stop-color="#142c28"/></radialGradient>
<linearGradient id="sp-brass" x2="1" y2="1"><stop stop-color="#f1d29a"/><stop offset=".28" stop-color="#987047"/><stop offset=".59" stop-color="#594236"/><stop offset="1" stop-color="#be8c54"/></linearGradient>
<linearGradient id="sp-velvet" x2="1" y2="1"><stop stop-color="#315b4d"/><stop offset=".56" stop-color="#243d38"/><stop offset="1" stop-color="#142a27"/></linearGradient>
<linearGradient id="sp-green" x2=".8" y2="1"><stop stop-color="#b0e8b7"/><stop offset=".4" stop-color="#5db998"/><stop offset="1" stop-color="#0b675d"/></linearGradient>
<linearGradient id="sp-ivory" x2=".65" y2="1"><stop stop-color="#ffffec"/><stop offset=".53" stop-color="#c4dbc9"/><stop offset="1" stop-color="#718a84"/></linearGradient>
<linearGradient id="sp-amethyst" x2=".9" y2="1"><stop stop-color="#dbbbe1"/><stop offset=".34" stop-color="#96719d"/><stop offset="1" stop-color="#4a355e"/></linearGradient>
<pattern id="sp-warp" patternUnits="userSpaceOnUse" width="5" height="5"><path d="M0 1h5M0 3h5M1 0v5M3 0v5" stroke="#9bb5a2" stroke-width=".23" opacity=".31"/></pattern>
<pattern id="sp-hatch" patternUnits="userSpaceOnUse" width="9" height="9" patternTransform="rotate(-27)"><path d="M0 2H9M0 7H9" stroke="#edd49a" stroke-width=".4" opacity=".22"/></pattern>
</defs>
<rect x="0" y="0" width="600" height="354" fill="url(#sp-back)"/>
<path d="M46 300Q199 257 383 281T590 317M22 94Q169 41 406 64T599 93" fill="none" stroke="#acceac" opacity=".13"/>
<path d="M14 282L87 82l362-49 135 60-52 222-351 23z" fill="#10231e" opacity=".74"/>
<path d="M34 275 107 75l321-43 129 50-52 210-319 40z" fill="url(#sp-brass)" stroke="#dfbf85" stroke-width="2"/>
<path d="m41 269 74-183 309-42 117 46-49 191-302 38z" fill="#234239" stroke="#513b2c" stroke-width="4"/>
<path d="m57 259 67-158 291-42 113 39-47 170-285 38z" fill="url(#sp-velvet)" stroke="#b68f5d"/>
<path d="m57 259 67-158 291-42 113 39-47 170-285 38z" fill="url(#sp-warp)"/>
<path d="m57 259 67-158 291-42 113 39-47 170-285 38z" fill="none" stroke="#e0c489" stroke-width="1.5" stroke-dasharray="3 5" opacity=".64"/>
<g fill="#c3a16a" stroke="#543f34"><circle cx="110" cy="84" r="4"/><circle cx="426" cy="38" r="4"/><circle cx="535" cy="87" r="4"/><circle cx="495" cy="286" r="4"/><circle cx="190" cy="325" r="4"/><circle cx="40" cy="270" r="4"/></g>
<g fill="none" stroke="#d5b777" opacity=".45">
<path d="m139 114 48-7 4 8m269-30 40 14-5 12m-87 174 56-9 5-11m-349-46-11 24 36 10" stroke-width="1.35"/>
<path d="m123 159 363-49M98 202l372-50m-390 91 373-48" opacity=".19"/>
<ellipse cx="286" cy="184" rx="165" ry="71" transform="rotate(-10 286 184)" stroke-dasharray="2 8"/>
</g>
<g fill="#10221e"><ellipse cx="209" cy="218" rx="62" ry="22" opacity=".85"/><ellipse cx="349" cy="207" rx="75" ry="23" opacity=".88"/><ellipse cx="438" cy="249" rx="57" ry="19" opacity=".85"/></g>
<!-- Pale cushion cut -->
<g stroke="#253e37" stroke-width="1.5" stroke-linejoin="round">
<path d="m154 180 19-42 53-16 38 29 0 48-32 35-53-10z" fill="#577a71"/>
<path d="m154 180 19-42 53-16 38 29-28 39-53 15z" fill="url(#sp-ivory)"/>
<path d="m173 138 27 8 26-24m-72 58 38-9 8-25 37 3 27 2m-28 39-35-19h-9l-9 34" fill="none" stroke="#e9f3da"/>
<path d="m183 205 53-15-4 44-53-10zm53-15 28-39v48l-32 35z" fill="#597b70"/>
<path d="m189 171 11-25 37 3 8 11-17 18z" fill="#f4f3d8" opacity=".8"/>
<path d="m170 194 15-14m42 7 19-18" fill="none" stroke="#ebefdc"/>
</g>
<!-- Stepped emerald cut -->
<g stroke="#204b42" stroke-width="1.7" stroke-linejoin="round">
<path d="m274 150 37-39 86-14 34 25-15 63-42 43-80 10-37-29z" fill="#0b504a"/>
<path d="m274 150 37-39 86-14 34 25-26 48-88 18-43-12z" fill="url(#sp-green)"/>
<path d="m301 151 25-25 64-12 19 14-14 30-72 15-24-10z" fill="#388f79" stroke="#c4e6b6"/>
<path d="m274 150 27 1 25-25-15-15m86-14-7 17 19 14 22-6m-114 66 6-15 72-15 10 12" fill="none" stroke="#c4e6b6"/>
<path d="m257 209 37 29 23-50-43-12zm60-21 88-18-31 58-80 10zm88-18 26-48-15 63-42 43z" fill="#147565"/>
<path d="m323 194 10-3-19 33-11 2zm67-16 8-4-17 30-11 6z" fill="#73ba91" stroke="none"/>
<path d="m309 146 21-17 58-11m-66 47 25-6m44 18 26-35" fill="none" stroke="#e0f1ba" opacity=".73"/>
</g>
<!-- Violet pear cut -->
<g stroke="#43364d" stroke-width="1.5">
<path d="m380 220 48-28 46 10 20 31-19 33-41 14-43-18z" fill="#513f66"/>
<path d="m380 220 48-28 46 10 20 31-67 22z" fill="url(#sp-amethyst)"/>
<path d="m380 220 45-5 3-23m-3 63 0-40 49-13m-47 53 48 11m-48-11 7 25" fill="none" stroke="#d6bad7" opacity=".73"/>
<path d="m390 223 36 19 45-17-32-19z" fill="#bc95c4" opacity=".57"/>
</g>
<g stroke="#fae8b2" stroke-width="1.3" opacity=".9">
<path d="M339 100v-15m-8 8h16m83 74v-12m-7 6h14m-264-23v-11m-6 5h12"/>
<circle cx="303" cy="95" r="1.5" fill="#fae8b2"/><circle cx="404" cy="86" r="1.5" fill="#fae8b2"/>
</g>
<path d="M60 254l64-153 291-42 113 39-6 24-15-13-97-33-278 41-56 136z" fill="url(#sp-hatch)" opacity=".36"/>
</svg>
'''


def render_splendor_rules(shell, u, asset):
    return shell(
        "宝石の煌きの遊び方｜宝石を払う数が減る仕組み",
        "宝石の煌き（2024年新版）の準備、手番の4つの選択、発展カードの値引き、貴族、勝敗を独自の図解で読む編集プレビューです。",
        f'''<article class="sp-guide">
<header class="sp-hero"><div class="sp-title"><p class="sp-kicker">宝石商の台帳｜基本ゲーム</p><h1>宝石の煌き<span>の遊び方</span></h1>
<p class="sp-deck">最初は宝石で買う。そろえた発展カードが、次の買い物を安くする。</p>
<div class="sp-meta"><span>2〜4人</span><span>約30分</span><span>10歳以上</span></div><p class="sp-edition">2024年新版の基本ゲーム｜編集プレビュー</p>
</div><figure>{ART}<figcaption>宝石工房の創作画。実際の商品やコマではありません。</figcaption></figure></header>
<nav class="sp-index" aria-label="宝石の煌きの遊び方の目次"><a href="#sp-prep">場の準備</a><a href="#sp-turn">手番</a><a href="#sp-example">値引きの図解</a><a href="#sp-win">貴族と勝敗</a></nav>
<section class="sp-section" id="sp-prep"><p class="sp-kicker">01｜場に出すもの</p><h2>発展カードは、各段に4枚ずつ</h2><div class="sp-prep">
<ol><li>レベル別に発展カードを混ぜて3つの山に。各山から4枚ずつ表に並べます。</li><li>貴族タイルは混ぜて、人数より1枚多く表に並べ、残りは使いません。</li><li>宝石は色ごとに分け、黄金は別に5枚。最年少が開始マーカーを取り、その人から時計回り。はじめは手札と手元のトークンなし。</li></ol>
<table><caption>人数で変わる用意の数</caption><thead><tr><th scope="col">人数</th><th scope="col">宝石<br>各色</th><th scope="col">貴族</th></tr></thead><tbody><tr><th scope="row">2人</th><td>4枚</td><td>3枚</td></tr><tr><th scope="row">3人</th><td>5枚</td><td>4枚</td></tr><tr><th scope="row">4人</th><td>7枚</td><td>5枚</td></tr></tbody></table></div></section>
<section class="sp-section" id="sp-turn"><p class="sp-kicker">02｜宝石商が選べること</p><h2>手番にするのは、4つから一つだけ</h2>
<ol class="sp-choices"><li><div><strong>違う色を1枚ずつ、計3枚取る</strong><p>取れる色が2色または1色しかなければ、その分だけ。黄金は取れません。</p></div></li>
<li><div><strong>同じ色の宝石を2枚取る</strong><p>その色が取る前に場に4枚以上あるときだけ。黄金は対象外。</p></div></li>
<li><div><strong>発展カード1枚を予約する</strong><p>場の表向きから1枚、または山の一番上を相手に見せずに1枚。取ったカードは手札へ。場にあれば黄金1枚を取り、なければ予約だけ。予約は手札に3枚まで。</p></div></li>
<li><div><strong>発展カード1枚を買う</strong><p>場の表向きか、自分の予約から。持っている発展カードの分だけ色ごとに安くなり、払ったトークンは場へ戻します。黄金は任意の宝石1枚の代わり。</p></div></li></ol>
<p>場から予約・購入したカードは同じレベルの山から補充。手番終了時、黄金を含むトークンが10枚を超えたら、選んで10枚に戻します。</p>
<details><summary>予約したカードは、いらなくなったら捨てられる？</summary><p>捨てられません。手札からなくす方法は購入だけ。ゲーム終了まで手札に残っても減点はありません。</p></details></section>
<section class="sp-section" id="sp-example"><p class="sp-kicker">03｜台帳で一手を追う</p><h2>白3・緑2の値段が、白1・緑1になる</h2>
<p>すでに白ボーナスの発展カードが2枚、緑ボーナスの発展カードが1枚ある場面です。</p>
<figure class="sp-ledger"><h3>購入伝票｜この手番に買う1枚</h3><dl>
<div><dt>もとの値段</dt><dd><span>白 3</span><span>緑 2</span></dd></div>
<div><dt>持っているカード分を引く</dt><dd><span>白 −2</span><span>緑 −1</span></dd></div>
<div class="sp-paid"><dt>場に返すトークン</dt><dd><span>白 1</span><span>緑 1</span></dd></div>
</dl><p>割引に使った発展カードは返しません。買った1枚も自分の前に置き、そのボーナスは次の手番以降の購入に使えます。</p>
<figcaption>説明用の金額例です。実際のカードやコマのデザインは再現していません。</figcaption></figure></section>
<section class="sp-section" id="sp-win"><p class="sp-kicker">04｜貴族と終わり</p><h2>15点で終盤へ。そこで勝ちとは限らない</h2>
<p>自分の手番の終わりに、発展カードの色と数が貴族タイルの条件を満たしたら、そのタイルを受け取ります。トークンを払うのではなく、カードも消費しません。複数に合う場合は一つだけ選びます。</p>
<div class="sp-winbar" aria-label="終了までの三段階"><span>手番の終わりに誰かが15点以上</span><span>全員の手番回数が同じになるまで続ける</span><span>発展カードと貴族の合計が最高なら勝ち</span></div>
<details><summary>最高点が同じときは？</summary><p>同点の人のうち、購入した発展カードが少ない人が勝ち。それも同じなら、その人たちが勝利を分け合います。</p></details></section>
<footer class="sp-source"><p>日本語版の版情報と、原出版社が公開する2024年新版の英語基本説明書を照合しています。日本語版の同梱説明書は未照合。拡張と「デュエル」は対象外です。版の参照番号：3558380120841。</p>
<a href="{u('games/splendor/')}">宝石の煌きの作品情報</a><a href="{JP}">日本販売元の製品情報</a><a href="{SKU}">日本販売元の版・品番</a><a href="{EN}">原出版社の基本ルール（英語PDF）</a></footer>
</article>''',
        PATH, extra=f'<meta name="robots" content="noindex, nofollow"><style>{CSS}</style>',
    )
