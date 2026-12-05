"""Original geological survey for the Japanese standard edition, not a facsimile."""
PATH = "guides/rules/saboteur/"
LOCAL = "https://www.mobius-games.co.jp/Amigo/Saboteur.htm"
JP = "https://blog.amigo-spiele.de/content/ap/rule/04900-JP-AmigoRule.pdf"
EDITION = "https://suppe.sugorokuya.jp/items/90058"

ART = """<svg viewBox="0 0 450 250" role="img" aria-labelledby="sa-illustration" xmlns="http://www.w3.org/2000/svg">
<title id="sa-illustration">山の断面と木枠の坑口、奥へ伸びる金色の鉱脈</title><defs>
<linearGradient id="sa-stone" x2="1" y2="1"><stop stop-color="#17251f"/><stop offset="1" stop-color="#103129"/></linearGradient>
<linearGradient id="sa-wood"><stop stop-color="#dcac68"/><stop offset=".32" stop-color="#7f5839"/><stop offset=".7" stop-color="#be8d52"/><stop offset="1" stop-color="#62462e"/></linearGradient>
<radialGradient id="sa-glow"><stop stop-color="#f9df83" stop-opacity=".65"/><stop offset="1" stop-color="#e19643" stop-opacity="0"/></radialGradient>
<pattern id="sa-chalk" width="28" height="23" patternUnits="userSpaceOnUse"><path d="M1 19 7 17m4-11 8-1m2 13 7-3M4 1 6 6" stroke="#abb897" stroke-opacity=".27" fill="none"/></pattern>
</defs><path d="M5 11H445V239H5Z" fill="url(#sa-stone)" stroke="#657562"/>
<path d="M6 170 64 78 109 90 155 51 212 72 253 31 303 48 340 82 387 65 445 138V239H5Z" fill="#355640"/>
<path d="M6 177 67 88l41 14 53-36 65 23 47-37 47 24 28 27 51-11 46 54V239H5Z" fill="#293d33"/>
<path d="M6 193l63-75 40 15 48-33 72 17 49-34 40 19 32 26 55-14 40 45v80H5Z" fill="#4d5941"/>
<path d="M6 203l70-48 69-10 85 28 63-44 55 32 61-29 36 33v74H5Z" fill="#27392e"/>
<path d="M5 114H445V239H5Z" fill="url(#sa-chalk)" opacity=".75"/>
<path d="m443 100-54 34-37 2-39 35-22-3-26 24-72 4-29 16" fill="none" stroke="#d5a55f" stroke-opacity=".45" stroke-width="1.2"/>
<path d="m448 126-45 22-17 19-28-2-18 9-19 32-56-3-24 13-56-4-32 18" fill="none" stroke="#e2ba66" stroke-opacity=".8" stroke-width="2.2"/>
<path d="m360 166-10-13 5-14m-39 68-9-13m-41 8-17-17m146-25 11 3 23-11" fill="none" stroke="#dbbe77" stroke-width="1.6"/>
<ellipse cx="132" cy="173" rx="81" ry="71" fill="url(#sa-glow)"/>
<path d="M82 219v-64l11-12h78l16 16v60z" fill="#101b15" stroke="#131c15" stroke-width="4"/>
<path d="M92 220v-64h11v64m65 0v-64h11v64M85 149l12-14h73l17 14v14H85z" fill="url(#sa-wood)" stroke="#452f24" stroke-width="2.5"/>
<path d="M97 144h74m-75 19v44m78-48v48" fill="none" stroke="#d9b176" stroke-opacity=".8"/>
<g fill="#e2bd74" stroke="#4b382b"><circle cx="102" cy="155" r="3"/><circle cx="168" cy="155" r="3"/></g>
<path d="M137 163v12m-5 0 2-5h6l3 5m-11 1h11l-2 11h-7z" stroke="#daa75a" fill="#ffe5a1"/><circle cx="136" cy="182" r="25" fill="url(#sa-glow)"/>
<path d="m119 207-18 25m52-25 19 25m-65-6h56m-53-6h47m-42-5h38" stroke="#d2a776" fill="none" stroke-width="1.4" opacity=".72"/>
<path d="M18 34h18v-13m379 13h18V21M16 223v7h16m397-7v7h-15" stroke="#a6ae87" fill="none"/>
</svg>"""

MAP = """<svg viewBox="0 0 380 162" role="img" aria-labelledby="sa-map-title" xmlns="http://www.w3.org/2000/svg">
<title id="sa-map-title">入口から途中の通路が切れずにつながる場合は置ける。分断の先だけには置けない。</title>
<rect x="1" y="1" width="378" height="160" rx="3" fill="#faefd2" stroke="#b79b68"/>
<path d="M21 53h337M21 116h337" stroke="#d7c18e" stroke-dasharray="1 7" stroke-width="3"/>
<path d="M45 52h110l24-19h87" stroke="#385f48" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M266 33h61" stroke="#b57534" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="7 4"/>
<path d="M45 115h73l22-20h24m34 0h63l8 20h57" stroke="#6a5944" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M164 89v13m34-13v13" stroke="#963e36" stroke-width="3"/>
<path d="m315 98 23 24m0-24-23 24m-10-67 10 10 24-24" fill="none" stroke-width="4" stroke="#784112" stroke-linecap="round"/>
<circle cx="44" cy="52" r="8" fill="#2b513e" stroke="#f7e9c8" stroke-width="3"/><circle cx="44" cy="115" r="8" fill="#2b513e" stroke="#f7e9c8" stroke-width="3"/>
<text x="23" y="24" fill="#294735" font-family="sans-serif" font-size="15">つながる</text><text x="23" y="146" fill="#70342c" font-family="sans-serif" font-size="15">切れている</text>
</svg>"""

def goal_survey(both):
    """Abstract mine profile; the station boxes are not reproduced cards."""
    key = "double" if both else "single"
    a11y = ("入口からの道が上下に伸び、伏せたゴール2枚に到達" if both else
            "入口からの道が上だけに伸び、下の伏せたゴールは壁に接している")
    lower = ('<path d="M161 86v29q0 11 10 11h27" class="sa-survey-route"/>'
             '<circle cx="198" cy="126" r="6" fill="#eec77a"/>') if both else (
             '<path d="M195 115v23" stroke="#754b3a" stroke-width="4" stroke-linecap="round"/>'
             '<path d="M168 126h21" stroke="#8a6b59" stroke-width="2" stroke-dasharray="2 3"/>')
    return f"""<svg viewBox="0 0 286 160" role="img" aria-labelledby="sa-survey-{key}" class="sa-goal-survey" xmlns="http://www.w3.org/2000/svg">
<title id="sa-survey-{key}">{a11y}</title>
<path d="M1 1h284v158H1z" fill="#e9d9b6" stroke="#b59358"/>
<path d="M2 57l28-10 36 7 33-13 24 6 38-8 42 11 40-13 42 11v97l-45-6-40 11-37-7-49 10-31-6-33 5-48-12Z" fill="#c3af81"/>
<path d="M2 68l29-9 33 5 38-10 32 6 25-4 48 6 31-7 46 5M2 112l31 9 35-7 34 13 22-7m-48 23 24-7 27 5 36-7 23 9 31-5" fill="none" stroke="#ab9366" stroke-width="1.5"/>
<path d="M2 73h37m6 0h46m6 0h43m4 0h44m5 0h90M82 30v14m0 67v33m104-118v106" fill="none" stroke="#987e51" stroke-width="1" stroke-dasharray="3 5"/>
<rect x="142" y="31" width="56" height="111" rx="4" fill="#6a6445" stroke="#534537" stroke-width="2"/>
<rect x="198" y="18" width="67" height="35" rx="3" fill="#38413a" stroke="#624a2e" stroke-width="2"/>
<rect x="198" y="109" width="67" height="35" rx="3" fill="#38413a" stroke="#624a2e" stroke-width="2"/>
<path d="M38 86h119q4 0 4-8V46q0-11 10-11h27" class="sa-survey-route"/>
<circle cx="198" cy="35" r="6" fill="#eec77a"/>{lower}
<path d="M13 100V79l7-10h24l7 10v21Z" fill="#304138" stroke="#63442d" stroke-width="2"/>
<text x="33" y="90" text-anchor="middle" fill="#fbefd0" font-size="12" font-weight="700">入口</text>
<g fill="#fbefd0" font-size="13" font-weight="700" text-anchor="middle"><text x="232" y="40">上のゴール</text><text x="232" y="132">下のゴール</text></g>
</svg>"""

CSS = """
.sa{--sa-ink:#e9e3ca;--sa-dark:#16251e;--sa-gold:#edc781;--sa-line:#5b694b;background:var(--sa-dark);color:var(--sa-ink);max-width:1090px;margin:26px auto 50px;border:1px solid var(--sa-line);font-size:16px;line-height:1.7}
.sa a{color:#f4d593;text-underline-offset:.22em}.sa a:hover,.sa a:focus-visible{color:#fff4d9}.sa a:focus-visible,.sa summary:focus-visible{outline:3px solid #ffd983;outline-offset:2px}
.sa p{color:inherit;margin:.15em 0 .65em}.sa h1,.sa h2,.sa h3{color:var(--sa-ink);line-height:1.22;margin:0 0 .45em}.sa h1,.sa h2{font-family:'Yu Mincho','Hiragino Mincho ProN','Noto Serif CJK JP',serif}.sa h1{font-size:clamp(30px,5vw,66px)}.sa h2{font-size:clamp(24px,3vw,36px)}.sa h3{font-size:18px}
.sa-cover{padding:clamp(16px,3vw,36px);display:grid;grid-template-columns:1fr 1.13fr;gap:clamp(12px,3vw,36px);align-items:center;border-top:4px solid #b77e40;background:radial-gradient(ellipse at 70% 50%,#2b3b2a 0%,#182820 72%)}
.sa .sa-kicker{font-size:12px;letter-spacing:.1em;color:var(--sa-gold);font-weight:800}.sa-nowrap{white-space:nowrap}.sa .sa-lead{font-weight:800;font-size:clamp(17px,2.4vw,24px);color:#f3dba0}
.sa figure{margin:0;min-width:0}.sa svg{display:block;width:100%;height:auto}.sa figcaption{font-size:13px;color:#ddd0ab;margin-top:6px}
.sa nav{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-block:1px solid var(--sa-line)}
.sa nav a{min-height:46px;display:grid;place-items:center;text-align:center;border-right:1px solid var(--sa-line);font-weight:800;font-size:14px}
.sa nav a:last-child{border:0}.sa-zone{padding:clamp(17px,3vw,29px);scroll-margin-top:96px;border-bottom:1px solid var(--sa-line)}
.sa-roles{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:1em 0}.sa-roles>div{padding:13px;background:#293c2d;border-left:3px solid #d3ac63}.sa-roles>div:last-child{background:#392e24;border-color:#c6855c}.sa-roles p{margin:0}
.sa .sa-worksheet{display:grid;grid-template-columns:1.2fr 1fr;gap:19px}.sa-actions{display:grid;gap:7px;margin:0}.sa-actions div{border-bottom:1px solid #6b7555;padding:0 0 6px}.sa-actions dt{font-weight:800;color:#efd194}.sa-actions dd{margin:0}
.sa summary{cursor:pointer;font-weight:800;min-height:44px;display:flex;gap:.35em;align-items:center;color:#ffdc93}.sa summary::before{content:'＋'}.sa details[open] summary::before{content:'－'}
.sa table{width:100%;max-width:460px;border-collapse:collapse;margin-bottom:.65em}.sa td,.sa th{padding:4px;text-align:center;border-bottom:1px solid var(--sa-line)}.sa th{color:#f1d99d}
.sa-goals{margin:1.25em 0;padding:clamp(12px,2.6vw,24px);border:1px solid #7c7853;background:#22352a}
.sa-goals .sa-goal-pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:.75em 0}
.sa-goals .sa-goal-pair figure{padding:10px;background:#18291f;border:1px solid #73704e}
.sa-goals figcaption strong{display:block;color:#f2cf84;font-size:16px;margin-bottom:3px}
.sa-goals .sa-survey-route{fill:none;stroke:#f1cb7c;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}
.sa-goals .sa-goal-fine{padding:.7em .8em;border-left:2px solid #b69a62;background:#2f3c2c;font-size:14px}
.sa .sa-links{display:flex;flex-wrap:wrap;gap:0 16px}.sa-links a{min-height:44px;display:inline-flex;align-items:center;font-size:13px}
@media(max-width:640px){.sa-goals .sa-goal-pair{grid-template-columns:minmax(0,1fr)}.sa{margin:12px auto 30px}.sa-cover,.sa .sa-worksheet{grid-template-columns:minmax(0,1fr)}.sa-cover svg{max-height:177px}.sa-roles>div{padding:9px}.sa-roles h3{font-size:16px}.sa th,.sa td{font-size:13px}}
"""

def render_saboteur_rules(shell, u, asset):
    game = u("games/saboteur/")
    counts = [(3,3,1,6),(4,4,1,6),(5,4,2,6),(6,5,2,5),(7,5,3,5),(8,6,3,4),(9,7,3,4),(10,7,4,4)]
    rows = "".join(f"<tr><th scope='row'>{n}</th><td>{m}</td><td>{s}</td><td>{h}</td></tr>" for n,m,s,h in counts)
    return shell("お邪魔者の遊び方｜入口から金塊までの道をつなぐ",
      "お邪魔者の日本語基本版。役割の配り方、通路の置き方、道具を壊されたときの手番、3ラウンドの勝ち方を図で解説。",
      f"""<article class="sa" aria-labelledby="sa-title">
<header class="sa-cover"><div><p class="sa-kicker"><a href="{game}">お邪魔者の作品情報</a> / 日本語基本版</p>
<h1 id="sa-title">お邪魔者<span class="sa-nowrap">の遊び方</span></h1><p class="sa-lead"><span class="sa-nowrap">金塊へ向かう道。</span> <span class="sa-nowrap">味方はまだ分からない。</span></p>
<p>金鉱掘りは入口から金塊へ通路をつなぎ、お邪魔者は到達を妨げます。役割は秘密。遠回りの一手が、妨害なのか別の狙いなのかを考えるのが面白いところです。</p></div>
<figure>{ART}<figcaption>坑口と鉱脈のイラストは独自制作。実物カードとは異なります。</figcaption></figure></header>
<nav aria-label="遊び方の目次"><a href="#sa-setup">準備</a><a href="#sa-example">1手の例</a><a href="#sa-ending">勝ち方</a></nav>
<section id="sa-setup" class="sa-zone"><p class="sa-kicker">01 / 坑口で役割を受け取る</p><h2>役割は1枚余らせる。</h2>
<div class="sa-roles"><div><h3>金鉱掘り</h3><p>入口から途切れない道を金塊まで伸ばす。</p></div><div><h3>お邪魔者</h3><p>道を遠回りさせたり、道具を壊したりして到達を妨げる。</p></div></div>
<p>日本語の基本ルールは3〜10人。人数に合わせて役割札を混ぜて1枚ずつ配り、1枚は伏せたまま除外します。最初に、中央のゴールと入口の間をカード7枚分空け、残りのゴールは中央の上下に1枚分ずつ空けて伏せます。ゴール3枚のうち金塊は1枚。通路とアクション札は一緒に混ぜて手札と山札にします。</p>
<details><summary>人数別に、用意する役割札と手札を確認</summary><p>役割2列は配る前の枚数。合計は人数より1枚多くなります。</p><table><thead><tr><th scope="col">人数</th><th scope="col">金鉱掘り</th><th scope="col">お邪魔者</th><th scope="col">手札</th></tr></thead><tbody>{rows}</tbody></table></details></section>
<section id="sa-example" class="sa-zone"><p class="sa-kicker">02 / 通路を置く前の点検</p><h2>新しい道は、入口とつながる？</h2>
<div class="sa-worksheet"><figure>{MAP}<figcaption>上：入口から延ばせる。下：間が切れているので、その先だけには置けない。鉱脈図はルールの模式図です。</figcaption></figure>
<dl class="sa-actions"><div><dt>① 通路を1枚置く</dt><dd>隣接する辺の壁と道を合わせます。縦横を入れ替える90度回転は不可。入口から切れている部分の先に延ばせません。</dd></div>
<div><dt>② アクションを1枚使う</dt><dd>道具の破壊・修理、落石で通路を除く、地図でゴール1枚をひそかに見る、のいずれかです。</dd></div>
<div><dt>③ 伏せて1枚捨てる</dt><dd>置かないなら1枚捨てます。いずれも手番の最後に山札があれば1枚引き、時計回りに次の人へ。</dd></div></dl></div>
<details><summary>道具が壊れても、手番は飛ばさない</summary><p>壊れた道具が1枚でも自分の前にあれば通路は置けません。アクションや捨て札は選べます。修理は対応する道具1つだけ。落石で入口やゴールは取り除けません。</p></details></section>
<section id="sa-ending" class="sa-zone"><p class="sa-kicker">03 / 3ラウンドの採掘記録</p><h2>ラウンドは陣営ごと、最後は個人で勝負。</h2>
<p>入口から続く通路がゴールにつながったら、その札をめくります。石なら続行、金塊なら金鉱掘り側が勝ち。山札が尽きて全員の手札もなくなるまで金塊に届かなければ、お邪魔者側が勝ちます。勝敗が決まったら全員が役割札を公開します。</p>
<aside class="sa-goals" aria-labelledby="sa-goals-heading">
<p class="sa-kicker">坑道の断面記録 / ゴールをめくる判定</p>
<h3 id="sa-goals-heading">接しただけでは、めくらない。</h3>
<p>スタートから途切れずに続き、最後の通路がゴールの辺に向いていることを確かめます。</p>
<div class="sa-goal-pair">
<figure data-goal-example="single">{goal_survey(False)}<figcaption><strong>上だけをめくる</strong>下のゴールに接していても、壁でふさがっているので下は伏せたまま。</figcaption></figure>
<figure data-goal-example="double">{goal_survey(True)}<figcaption><strong>上下の両方をめくる</strong>一手で2枚に到達。どちらか一方に金塊があれば、そこでラウンド終了。</figcaption></figure>
</div>
<p class="sa-goal-fine"><strong>表にしたゴール札だけの例外：</strong>周囲の道と壁がどうしても全部合わないときは、一部がつながらなくても置けます。手札から出す通路札にはこの例外を使えません。</p>
</aside>
<p>金鉱掘りが勝つと、人数分の金カード（10人では9枚）を用意。金塊に道をつないだ人から反時計回りに、金鉱掘りだけで1枚ずつ選び、残りを右へ渡します。金カードがなくなるまで続けます。お邪魔者が勝つと、実際のお邪魔者が1人なら4個、2〜3人なら各3個、4人なら各2個。お邪魔者がいない回で金塊に届かなければ配分はありません。役割は毎回配り直し、3ラウンド後、獲得した金塊の合計が最多の人が勝ち。同点は該当者全員の勝ちです。</p>
<p class="sa-links"><a href="{LOCAL}">国内発売元の説明</a><a href="{JP}">日本語説明書（PDF）</a><a href="{EDITION}">日本語版の製品識別情報</a><a href="{game}">作品情報と購入先に戻る</a></p></section></article>""",
      PATH, extra=f"<style>{CSS}</style>")
