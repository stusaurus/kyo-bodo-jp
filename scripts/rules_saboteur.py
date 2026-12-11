"""Original mine section and editorial diagrams for the Japanese base game."""
PATH = "guides/rules/saboteur/"
JP = "https://www.mobius-games.co.jp/Amigo/Saboteur.htm"
PDF = "https://blog.amigo-spiele.de/content/ap/rule/04900-JP-AmigoRule.pdf"
HERO = """<svg class="sb-mine" viewBox="0 0 560 323" role="img" aria-labelledby="sb-minetitle">
<title id="sb-minetitle">地表の小さな入口から伸びる坑道。ランタンの先は三つの方向へ分かれる</title>
<defs><linearGradient id="sb-rock" x2=".5" y2="1"><stop stop-color="#3b4338"/><stop offset="1" stop-color="#131b1b"/></linearGradient>
<linearGradient id="sb-tunnel"><stop stop-color="#2a251d"/><stop offset="1" stop-color="#161c1b"/></linearGradient>
<radialGradient id="sb-amber"><stop stop-color="#e4ad59" stop-opacity=".46"/><stop offset="1" stop-color="#e4ad59" stop-opacity="0"/></radialGradient>
<pattern id="sb-grain" width="13" height="10" patternUnits="userSpaceOnUse"><path d="M0 2h3m6 5h2m-7 2h1" stroke="#d6b684" stroke-opacity=".19"/></pattern></defs>
<path fill="url(#sb-rock)" d="M0 0h560v323H0z"/>
<path fill="#ac9664" d="M0 0h560v44l-44 10-56 8-60-13-45 10-61 18-64-16-64 29-51-15-42 9L0 68z"/>
<path fill="#6b7054" d="M0 57l73 14 42-8 51 16 64-27 64 15 61-19 45-8 60 12 56-8 44-10v13l-44 13-56 7-60-12-45 9-61 19-64-17-64 27-51-13-42 8L0 74z"/>
<path d="M0 103l83 10 56-14 52 17 70 4 61-29 91 22 48-17 99 8m-560 47 82 2 59-17 51 34 58 1 86-22 54 17 75-20 95 3m-560 81 70-18 79 21 66-13 66 13 67-14 56 16 74-34 82 22m-560 45 91 18 89-14 73 18 67-8 71 12 78-15 91 18" fill="none" stroke="#7d7b58" stroke-opacity=".45" stroke-width="2"/>
<path d="M0 0h560v323H0Z" fill="url(#sb-grain)"/>
<path d="M81 56v136h227l77-64h94m-171 64h171m-171 0 77 65h94" fill="none" stroke="#988266" stroke-width="35" stroke-linejoin="round"/>
<path d="M81 56v136h227l77-64h94m-171 64h171m-171 0 77 65h94" fill="none" stroke="url(#sb-tunnel)" stroke-width="29" stroke-linejoin="round"/>
<g fill="#657365" stroke="#82917a" stroke-opacity=".28">
<path d="m19 157 11-12 15 6 9 16-16 9-15-7zM106 132l15-13 24 9 6 10-14 8-25-3zM171 104l22-12 18 7 11 14-20 6-23-4zM199 257l13-18 20 7 13 18-21 11-19-4zM319 292l10-20 17-5 19 17-8 11-24 6zM487 75l19-15 24 10 5 12-12 6-31-5zM503 283l9-13 21 4 9 14-15 11-20-1z" opacity=".54"/>
<path d="m63 252 13-10 20 7-6 12-20 1zM447 85l13-7 16 5-3 10-16 0zM127 281l15-15 23 10-9 10-21 6z" opacity=".37"/>
</g>
<g fill="none" stroke="#b4ad88" stroke-opacity=".39" stroke-width="1.4">
<path d="m28 195 9 12-12 12 10 13m116-133 5 11-14 11 6 12m52 82-4 12 11 9-4 12m126-136 9 16-6 6 5 9m105 73-6 9 12 9m78-78 10 6-3 8"/>
</g>
<g fill="none" stroke="#a48051" stroke-width="4"><path d="M388 116h76m-76 24h76m-76 39h76m-76 25h76m-76 41h76m-76 24h76"/><path d="M399 115v24m31-24v24m31-24v24m-62 39v24m31-24v24m31-24v24m-62 42v24m31-24v24m31-24v24" stroke-width="2.5" opacity=".55"/></g>
<path d="M79 59v122m9-122v122m-9-112h9m-9 12h9m-9 12h9m-9 12h9m-9 12h9m-9 12h9m-9 12h9m-9 12h9m-9 12h9m-9 12h9" stroke="#c8a777" stroke-width="2.3"/>
<path d="M103 184v17m30-21v23m30-23v23m30-23v23m30-23v23m30-23v23m30-23v23m30-23v23" stroke="#8f6c49" stroke-width="3.2"/>
<path d="M88 184h219m-215 17h213" stroke="#bb9863" stroke-width="1.5"/>
<circle cx="242" cy="189" r="70" fill="url(#sb-amber)"/>
<path d="M234 184h17l-3 14h-11zm5-1v-5h7v5" fill="#fbd18a" stroke="#8c592f" stroke-width="2"/>
<g fill="#292c29" stroke="#9d8258" stroke-width="2">
<path d="M476 110h23v37h-23zM476 173h23v38h-23zM476 239h23v37h-23z"/>
</g><g fill="none" stroke="#d8b882" stroke-width="2">
<path d="M483 118l9 21m-9 41 9 24m-9 42 9 24"/>
</g><path d="M513 258h23m-11-11v22m-7-18 13 14m0-14-13 14" fill="none" stroke="#dba85e" stroke-width="1.7" opacity=".65"/>
<path d="M17 16h24m-24 0v22m526-22h-24m24 0v22m-526 269h24m-24 0v-22m526 22h-24m24 0v-22" stroke="#d5b477" stroke-opacity=".7" fill="none"/>
</svg>"""
SETUP = """<figure class="sb-map"><figcaption>最初に置くのは、入口と裏向きのゴール3枚だけ。</figcaption>
<div class="sb-grid" role="img" aria-label="入口と中央ゴールの間に札7枚分の空間。ゴールは縦に3枚、1枚分ずつ空ける。">
<span class="sb-start">入口</span> <span class="sb-span">間を札7枚分あける</span><span class="sb-goal g1">裏</span><span class="sb-goal g2">裏</span><span class="sb-goal g3">裏</span></div>
<p>ゴール同士も縦に札1枚分ずつあけます。金塊があるのは3枚のうち1枚だけ。</p></figure>"""
def connection(valid):
    tiles = '<path d="M12 39h132" fill="none" stroke="#578577" stroke-width="7"/>' if valid else '<path d="M12 39h82m36 0v24" fill="none" stroke="#9e695a" stroke-width="7"/>'
    label = "道と道がつながっている" if valid else "隣なのに、道が切れている"
    mark = "○ 置ける" if valid else "× 置けない"
    return f'<figure class="sb-join"><svg viewBox="0 0 160 76" role="img" aria-label="{label}"><rect x="9" y="15" width="45" height="48" rx="6" fill="#eeead9"/><rect x="55" y="15" width="46" height="48" rx="6" fill="#eeead9"/><rect x="103" y="15" width="46" height="48" rx="6" fill="#e6dabc"/>{tiles}<circle cx="19" cy="39" r="7" fill="#d8ac63"/></svg><figcaption><strong>{mark}</strong><span>{label}</span></figcaption></figure>'

STYLE = """
.sb{--gold:#9a6330;--paper:#f4ebd7;--ink:#29342f;max-width:1080px;padding:0 clamp(10px,3.4vw,30px) 44px;margin:auto;color:var(--ink);line-height:1.72;font-size:1rem}
.sb *{box-sizing:border-box}.sb :is(h1,h2,h3,p,figure,dl,dd,ol){margin:0}.sb a{color:#504427;text-underline-offset:.22em}.sb a:focus-visible{outline:3px solid #975432;outline-offset:3px}
.sb-hero{background:#e9dbb9;border:1px solid #a0875e;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.32fr);align-items:center}
.sb-hero section{padding:clamp(16px,4vw,36px)}.sb-label{font-size:.78rem;font-weight:850;letter-spacing:.1em;color:#674d32}.sb h1{font-size:clamp(30px,4.8vw,61px);line-height:1.14;margin:6px 0 13px}.sb h1 span{display:inline-block}.sb h2{font-size:clamp(22px,3.2vw,38px);line-height:1.25;margin:4px 0 12px}
.sb-hero figure{background:#24332d;color:#f5ebcc}.sb-mine{width:100%;height:auto;display:block}.sb-hero figcaption{padding:8px 12px;font-size:.86rem}
.sb nav{display:flex;flex-wrap:wrap;gap:0 18px;border-bottom:2px solid #a78d67}.sb nav a,.sb footer a{display:inline-flex;align-items:center;min-height:44px;font-weight:760}
.sb-section{padding:18px 4px 24px;border-bottom:1px solid #c7b69d;scroll-margin-top:16px}
.sb p+p{margin-top:8px!important}.sb-map{padding:clamp(10px,2vw,18px);border:1px solid #ad9770;margin-top:12px!important;background:#efe4cb}.sb-map figcaption{font-weight:800}
.sb-grid{display:grid;grid-template-columns:45px minmax(0,1fr) 42px;grid-template-rows:repeat(3,28px);align-items:center;padding:6px;gap:4px}.sb-start{grid-area:2/1;background:#415b4c;color:#ffefcf}.sb-span{grid-area:2/2;border-bottom:2px dotted #77664f;text-align:center;font-size:.84rem}.sb-goal,.sb-start{border-radius:4px;font-weight:800;text-align:center}.sb-goal{grid-column:3;background:#69543b;color:#fff2d4}.sb .g1{grid-row:1}.sb .g2{grid-row:2}.sb .g3{grid-row:3}
.sb-choices{margin:10px 0!important;display:grid;gap:6px;padding-left:1.46em}.sb-choice{margin:12px 0!important;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.sb-join{background:#26392f;color:#fff1cf;border-radius:5px;min-width:0}.sb-join svg{display:block;width:100%;height:auto;max-height:130px}.sb-join figcaption{display:grid;gap:2px;padding:3px 9px 8px;font-size:.86rem}.sb-join figcaption strong{font-size:.95rem}
.sb .gains{display:grid;grid-template-columns:5.3em minmax(0,1fr);gap:4px 10px;margin:10px 0!important}.sb .gains dt{font-weight:850}.sb footer{padding:16px 4px 0}.sb footer a{margin-right:14px}
.sb table{border-collapse:collapse;margin:9px 0 0;font-size:.94rem;text-align:left}.sb :is(td,th){padding:4px 9px;border-bottom:1px solid #af9a80}
@media(max-width:640px){.sb-hero{grid-template-columns:1fr}.sb-join figcaption{font-size:.82rem}}
"""
def render_saboteur_rules(shell,u,asset):
    return shell("お邪魔者の遊び方｜坑道と正体、3ラウンドの基本","通常日本語版のお邪魔者。ゴール3枚の並べ方、道を置ける条件、妨害と修理、ラウンドの終わりをオリジナルの坑道図で説明。",
        f"""<article class="sb"><header class="sb-hero"><section><p class="sb-label">坑道の見取り図 ／ 通常日本語版</p><h1><span>お邪魔者</span><span>の遊び方</span></h1><p>同じ坑道を伸ばしているように見えて、<strong>金塊に着きたい人と、着かせたくない人</strong>がいる。遠回りの一手が、親切なのか妨害なのかを見抜きます。</p></section><figure>{HERO}<figcaption>見えない三つの行き先と、目の前の一手。絵は説明用のオリジナルです。</figcaption></figure></header>
<nav aria-label="このページの目次"><a href="#sb-start">準備</a><a href="#sb-turn">手番と道</a><a href="#sb-end">金塊と勝敗</a></nav>
<section class="sb-section" id="sb-start"><p class="sb-label">01 ／ 配置と役割</p><h2>正体は自分だけ。行き先は3つ</h2><p>人数に応じて役割札を選び、混ぜて1人1枚配ります。余った1枚は誰も見ずに伏せ、ラウンドの終わりまで役割を明かしません。遊ぶ人数ごとの札は次の表のとおり。</p>
<table aria-label="役割札と最初の手札"><thead><tr><th>人数</th><th>金鉱掘り</th><th>お邪魔者</th><th>手札</th></tr></thead><tbody>{''.join(f'<tr><th>{n}人</th><td>{m}枚</td><td>{s}枚</td><td>{h}枚</td></tr>' for n,m,s,h in ((3,3,1,6),(4,4,1,6),(5,4,2,6),(6,5,2,5),(7,5,3,5),(8,6,3,4),(9,7,3,4),(10,7,4,4)))}</tbody></table>
{SETUP}<p>入口とゴールを除く通路札とアクション札を混ぜて手札を配り、残りを山札に。金の札は別に混ぜておきます。日本語版説明書は6〜10人を基本とし、3〜5人でも遊べると案内しています。</p></section>
<section class="sb-section" id="sb-turn"><p class="sb-label">02 ／ 1手</p><h2>隣に置けるだけでは、道にならない</h2><p>最初の人を決め、時計回りに手番を行います。できるのは次のうち1つ。終えたら山札から1枚補充します。山札がなくなったら、補充せず残った手札で続けます。</p><ol class="sb-choices"><li><strong>通路札を置く。</strong>札の縦横をそろえ、接する全部の辺で道と壁を一致させます。入口から切れずに通れる向きで置きます。</li><li><strong>アクション札を使う。</strong>壊れた道具が1つでもある人は道を置けません。同じ道具を示す修理札なら、その故障を取り除けます。落石は入口とゴール以外の通路札を除き、地図はゴール1枚の正体を自分だけで確認します。</li><li><strong>1枚を伏せて捨て、パスする。</strong>出したくない札を見せる必要はありません。</li></ol>
<div class="sb-choice">{connection(True)}{connection(False)}</div><p>図では、左が入口。右の札が隣り合っていても、入口から右の札へ道が続かなければ置けません。模式図で、実物のカードの絵ではありません。</p></section>
<section class="sb-section" id="sb-end"><p class="sb-label">03 ／ 配当と決着</p><h2>石ころなら続き。金塊ならその回は決着</h2><p>入口から道が切れずにゴールへ着いたら、そのゴールを表にします。金塊なら金鉱掘りの勝ち。石なら続行。金塊に着かないまま山札も全員の手札も尽きたら、お邪魔者の勝ちです。役割を公開して金を分けます。</p><dl class="gains"><dt>金鉱掘り</dt><dd>5人なら金の札を5枚用意。金塊につないだ人から、実際の金鉱掘りだけが反時計回りに1枚ずつ選び、なくなるまで回します。10人では9枚です。</dd><dt>お邪魔者</dt><dd>お邪魔者が1人なら1人あたり金塊4個分、2〜3人なら3個分、4人なら2個分。誰もお邪魔者でなかった回は、金塊に届かなければ誰も受け取りません。</dd></dl><p>役割を配り直して計3ラウンド。手元の金の札に描かれた金塊を合計し、最も多い人が勝ち。最多が同数なら、その人たち全員が勝ちです。</p></section>
<footer><p>『お邪魔者2』や対決版は対象外。配置と配当は通常日本語版の説明書で確認しました。</p><a href="{u('games/saboteur/')}">作品ページへ戻る</a><a href="{JP}">メビウスゲームズの案内</a><a href="{PDF}">版元掲載の日本語説明書</a></footer></article>""",PATH,extra=f"<style>{STYLE}</style>")
