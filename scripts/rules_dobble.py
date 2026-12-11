"""Dobble Classic: independent editorial diagrams, not assets or a trial."""
PATH = "guides/rules/dobble/"
JP = "https://hobbyjapan.games/dobble/"
CLASSIC = "https://cdn.svc.asmodee.net/production-zygomatic/uploads/2026/08/DOBB07JA_RULES_1langue_220x275mm_JP.pdf"

MOTIFS = (
    '<path d="M-11 0Q-12-11 0-11Q12-11 12 0Q12 12 0 12Q-11 12-11 0Z M-5 0Q-5 5 0 5Q5 5 5 0Q5-5 0-5Q-5-5-5 0Z" fill-rule="evenodd"/>',
    '<path d="M-11 9V-7h22V9H3V3H-3v6Z"/><path d="M-9-11h18v2H-9Z"/>',
    '<path d="m0-14 11 6v13l-11 8-11-8V-8Zm0 6-6 4v7l6 5 6-5v-7Z" fill-rule="evenodd"/>',
    '<path d="M-11-9h7l2 17h-6Zm16 1 7 2-5 16-5-1Z"/>',
    '<path d="M-10-11h20l-3 8-3 3 3 3 3 8h-20l3-8 3-3-3-3Z"/>',
    '<path d="M0-13Q8-12 11-4Q12 6 3 11l-3 1-2-5 7-6-6 2-8-3Q-12-11 0-13Z"/>',
    '<path d="m-11-9 19-3 4 9-3 9-18 4 4-10Z"/>',
    '<path d="M-13-3h7v-7h12v7h7v7H6v7H-6V4h-7Z"/>',
    '<path d="m-12-5 9-8 12 5 2 11-7 10-13-1-3-9Zm8 8 5 4 5-5-5-6Z" fill-rule="evenodd"/>',
    '<path d="M-11 0c0-7 12-11 15-4 3-3 8-2 8 3 0 7-6 11-13 9-5 2-10-2-10-8Z"/>',
    '<path d="M-9-12c10 1 17 7 20 16l-3 8-9-4-9-10Z"/>',
    '<path d="M-10 9V-3Q-10-11 0-11Q10-11 10-3V9H6V-2Q6-7 0-7Q-6-7-6-2V9Z M-2 2h4v8h-4Z"/>',
    '<path d="M-9-12h11l8 8v16H-9Zm4 7v12h10v-9L0-5Z" fill-rule="evenodd"/>',
    '<path d="M-13-8h26L8 0l5 8h-26l5-8Z"/>',
    '<path d="M-10-10h21v9H5v-4H-4V8h8v5h-14Z"/>',
)
A = [(0,-51,-43,.64),(1,15,-54,.73),(2,39,19,1.35),(3,-36,23,1.06),(4,8,-9,.68),(5,-7,53,.7),(6,-65,-2,.57),(7,49,-27,.57)]
B = [(8,-44,-47,.71),(9,19,-49,.77),(10,45,-13,.81),(11,-17,-12,.67),(2,-46,23,.72),(12,0,42,1.17),(13,55,31,.69),(14,3,14,.51)]
PALETTE = ("#a3483b","#163f4c","#b65340","#255560","#917237","#365441","#533b56")
assert len(A)==len(B)==8 and {p[0] for p in A}&{p[0] for p in B}=={2}

def draw_marks(spec, cx, cy):
    return "".join(f'<g fill="{PALETTE[i%len(PALETTE)]}" transform="translate({cx+x} {cy+y}) rotate({0 if i==2 else i*27%83-41}) scale({s})">{MOTIFS[i]}</g>' for i,x,y,s in spec)

def optics():
    return f'''<svg class="db-optics" viewBox="0 0 510 241" role="img" aria-label="自分の円と中央の円には別々の記号が8つ。大きさの違う赤い六角リングだけが共通">
<defs><pattern id="db-grid" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M18 0H0v18" fill="none" stroke="#e5ddc6" opacity=".27"/></pattern>
<pattern id="db-paper" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 1h4M3 5h4" stroke="#615648" opacity=".10"/></pattern>
<linearGradient id="db-lens" x2=".4" y2="1"><stop stop-color="#fffcee"/><stop offset="1" stop-color="#e8d6b7"/></linearGradient></defs>
<rect width="510" height="241" fill="#183d45"/><rect x="10" y="10" width="490" height="221" fill="url(#db-grid)" stroke="#779494"/>
<path d="M32 42h25m-12-11v23M453 195h25m-12-11v23M244 32h22M244 207h22" fill="none" stroke="#d5bb77" opacity=".82"/>
<path d="M46 120H463M255 40v161" stroke="#e3cc84" stroke-dasharray="3 5" opacity=".50"/>
<circle cx="146" cy="113" r="84" fill="url(#db-lens)" stroke="#d1a85a" stroke-width="3"/>
<circle cx="364" cy="113" r="84" fill="url(#db-lens)" stroke="#d1a85a" stroke-width="3"/>
<circle cx="146" cy="113" r="82" fill="url(#db-paper)"/><circle cx="364" cy="113" r="82" fill="url(#db-paper)"/>
{draw_marks(A,146,113)}{draw_marks(B,364,113)}
<path d="M204 132c28 19 66 19 100 4" fill="none" stroke="#efb759" stroke-width="2" stroke-dasharray="2 5"/>
<circle cx="185" cy="132" r="22" fill="none" stroke="#833a31" stroke-dasharray="3 2"/><circle cx="318" cy="136" r="14" fill="none" stroke="#833a31" stroke-dasharray="3 2"/>
<g fill="#efdaa1" font-family="sans-serif" font-size="18" font-weight="700" text-anchor="middle" letter-spacing="2"><text x="146" y="218">自分のカード</text><text x="364" y="218">中央のカード</text></g>
</svg>'''

def transfer_direction():
    # Direction, source and destination are redundant with the labels.
    # Each thumbnail compresses the same two editorial practice cards.
    return "".join(f"""<figure class="db-transfer" data-direction="{direction}">
<figcaption>{name}</figcaption>
<svg viewBox="0 0 260 117" role="img" aria-label="{alt}">
<defs><pattern id="db-transfer-{direction}" width="11" height="11" patternUnits="userSpaceOnUse"><path d="M0 11L11 0" fill="none" stroke="#dbc29a" opacity=".33"/></pattern></defs>
<rect x="1" y="1" width="258" height="115" rx="8" fill="{bg}" stroke="#a6926e"/>
<rect x="1" y="1" width="258" height="115" rx="8" fill="url(#db-transfer-{direction})"/>
<path d="M18 61q0-21 32-21t32 21v9q0 18-32 18t-32-18zM178 61q0-21 32-21t32 21v9q0 18-32 18t-32-18z" fill="#c2ae88" stroke="#76827a"/>
<circle cx="50" cy="51" r="33" fill="#fff2d7" stroke="#936449" stroke-width="2"/>
<circle cx="210" cy="51" r="33" fill="#fff2d7" stroke="#936449" stroke-width="2"/>
{draw_marks([(i,int(x*.34),int(y*.34),scale*.34) for i,x,y,scale in A],50,51)}
{draw_marks([(i,int(x*.34),int(y*.34),scale*.34) for i,x,y,scale in B],210,51)}
<path class="db-transfer-arrow" d="{arrow}" fill="none" stroke="#8b4939" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<g fill="#253a3b" font-size="15" font-weight="700" text-anchor="middle"><text x="50" y="107">自分</text><text x="210" y="107">中央</text></g>
</svg><p>{line}</p></figure>""" for direction,name,alt,bg,arrow,line in (
("take","ザ・タワー","中央から自分へ。宣言した人が中央の札を受け取る。","#dde5d4","M165 52H96m13-12-13 12 13 12","中央の札を取る。山が空になったら、手元が最多の人の勝ち。"),
("shed","井戸掘り","自分から中央へ。宣言した人が自分の札を中央へ置く。","#eadfc9","M96 52h69m-13-12 13 12-13 12","自分の札を中央へ置く。自分の山が最初になくなった人の勝ち。"),
))


STYLE = """
.db{--text:#182f35;--blue:#183d45;--paper:#f7efdd;--rust:#854438;--line:#aa9471;max-width:1100px;padding:0 clamp(10px,3vw,30px);margin:18px auto 60px;color:var(--text);font-size:1rem;line-height:1.74}
.db *{box-sizing:border-box}.db :is(h1,h2,h3,figure,p){margin:0}.db a{color:#783d31;text-underline-offset:.22em}.db a:focus-visible{outline:3px solid #854438;outline-offset:3px}
.db-head{display:grid;grid-template-columns:minmax(0,0.77fr) minmax(0,1.23fr);align-items:center;border:1px solid var(--line);background:var(--paper);box-shadow:5px 6px 0 #d9cab1}
.db-text{padding:clamp(15px,3vw,34px)}.db-small{font-size:.78rem;font-weight:800;letter-spacing:.12em;color:var(--rust)}.db-head h1{font:800 clamp(29px,3.8vw,43px)/1.12 system-ui;white-space:nowrap;margin:10px 0 14px;letter-spacing:-.055em}.db-head small{margin-top:14px;display:block;font-size:.84rem;font-weight:700}.db-head figcaption{font-size:.82rem;background:#e7d9bb;padding:7px 12px;color:#233e43}
.db-optics{display:block;width:100%;height:auto}
.db nav{display:flex;flex-wrap:wrap;gap:0 17px;margin-top:13px;border-bottom:2px solid #a48d62}.db nav a,.db footer a{display:inline-flex;align-items:center;min-height:44px;font-size:.87rem;font-weight:760}
.db section{scroll-margin-top:22px}.db-part{display:grid;grid-template-columns:112px minmax(0,1fr);gap:24px;margin-top:29px}.db-part>p{padding-top:5px;border-top:4px solid #476d65}.db h2{font:800 clamp(22px,3.2vw,34px)/1.31 system-ui;letter-spacing:-.04em;margin-bottom:8px}.db h3{font-size:1.02rem;line-height:1.4;margin:4px 0}.db-part p+p{margin-top:8px}
.db-story{margin-top:12px!important;border:1px solid #ac9974;background:#faf4e8}.db-story figcaption{padding:9px 14px;background:var(--blue);color:#fff5da;font-weight:740}
.db-flow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding:0;margin:0;list-style:none}.db-flow li{min-width:0;padding:11px 12px 14px;border-inline-end:1px dashed #ad9d7f;position:relative}.db-flow li:last-child{border:0}.db-flow li p{font-size:.88rem}
.db-cue{min-height:35px;margin:4px 0 7px!important;display:flex;align-items:center;gap:5px;color:#7f3d30;font-size:.85rem;font-weight:800}.db-cue span{border:1px solid #b9a47c;border-radius:4px;padding:2px 5px;background:#fffaf1;white-space:nowrap}
.db-note{background:#e8eddf;color:#253d38;border-inline-start:4px solid #597f6d;padding:9px 13px;margin-top:12px!important;font-size:.91rem}
.db-transfer-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:13px}
.db-transfer{border:1px solid #b5a380;background:#f7efdd;min-width:0}.db-transfer figcaption{font-weight:800;background:#294e55;color:#fff5da;padding:7px 10px}.db-transfer svg{display:block;width:100%;height:auto}.db-transfer p{padding:4px 10px 11px;font-size:.9rem}
@media(max-width:625px){.db-transfer-grid{grid-template-columns:minmax(0,1fr)}}
.db footer{margin-top:24px;padding-top:12px;border-top:1px solid #a6926e;font-size:.85rem}.db footer a{margin-right:14px}
@media(max-width:625px){.db-head,.db-part{grid-template-columns:minmax(0,1fr)}.db-head h1{margin:5px 0 8px}.db-text{padding:13px}.db-part{gap:4px;margin-top:23px}.db nav{gap:0 12px}.db-flow{grid-template-columns:1fr}.db-flow li{border:0;border-bottom:1px dashed #ad9d7f}.db-cue{margin:1px 0 4px!important}}
"""

def render_dobble_rules(shell, u, asset):
    return shell("ドブルの遊び方｜共通マークを見つけて中央の札を取る",
        "通常の日本語版『ドブル』。2枚に同じマークは1つ。全員同時に始める基本と、中央から札を取るミニゲームをオリジナル図で説明。",
        f'''<article class="db">
<header class="db-head"><div class="db-text"><p class="db-small">観察と早口の小競争 ／ 通常の日本語版</p><h1>ドブルの遊び方</h1><p>2枚の絵を見比べ、<strong>たった1つの同じマーク</strong>を誰よりも早く声に出す。順番を待たず、全員が同時に探します。</p><small>2〜8人 ／ 約15分 ／ 6歳から</small></div>
<figure>{optics()}<figcaption>答えは六角リング。大きさが違っても、形と色が同じなら一致。図は説明用のオリジナル記号で、実物のカードとは異なります。</figcaption></figure></header>
<nav aria-label="このページの目次"><a href="#db-start">準備</a><a href="#db-move">1回の動き</a><a href="#db-end">勝敗</a><a href="#db-variants">別の遊び方</a></nav>
<section id="db-start" class="db-part"><p class="db-small">01 ／ 準備</p><div><h2>最初は「ザ・タワー」から</h2><p>55枚をよく混ぜ、一人に1枚ずつ、裏向きで配ります。残りは表向きの山にして中央へ置きます。開始の合図で全員が手元の1枚を表にします。</p><p>初めてなら、先に任意の2枚を見せて、どちらにもあるマークを一緒に1つ探すと説明が短く済みます。</p></div></section>
<section id="db-move" class="db-part"><p class="db-small">02 ／ 1回の動き</p><div><h2>見つけて、言って、置き替える</h2><p>見比べるのは、自分の一番上と中央の一番上。ほかの人の札は、この遊びでは見比べる相手ではありません。</p>
<figure class="db-story"><figcaption>六角リングを見つけた人の例</figcaption><ol class="db-flow">
<li><p class="db-cue"><span>自分の上</span> ＋ <span>中央の上</span></p><h3>2枚だけ見る</h3><p>両方にあるのは六角リングだけ。大きさは違ってもかまいません。</p></li>
<li><p class="db-cue"><span>六角リング！</span></p><h3>名前を言ってから取る</h3><p>先に正しく宣言できた人が、中央の一番上の札を取ります。</p></li>
<li><p class="db-cue"><span>取った札</span> → <span>自分の上</span></p><h3>新しい2枚ですぐ再開</h3><p>取った札は手元の一番上へ。中央に次の札が見えたら、全員が続けて探します。</p></li>
</ol></figure>
<p class="db-note">先に指さすだけで終わらせず、何のマークか声に出します。迷ったら形と色を見て、サイズの違いは無視します。</p></div></section>
<section id="db-end" class="db-part"><p class="db-small">03 ／ 勝敗</p><div><h2>中央が空になったら、いちばん集めた人の勝ち</h2><p>手元の山を比べます。全員が最初に1枚ずつ持っているので、取った枚数で比べても順位は同じです。</p><p>宣言が同時なら、先に札を取った人を優先。終了時に首位が2人なら、1枚ずつ同時に表にして共通マークを先に言う決勝です。3人以上の同点は「アツアツポテト」で1ラウンド行います。</p></div></section>
<section id="db-variants" class="db-part"><p class="db-small">04 ／ もう1つの遊び方</p><div><h2>合図は同じ。札は逆に動く</h2><p>「井戸掘り」は中央に表向きで1枚。残りはなるべく均等に配ります。手元の山を一斉に表にし、自分と中央の一番上を比べます。</p><div class="db-transfer-grid">{transfer_direction()}</div><p class="db-note">ほかの3種類も日本語説明書で選べます。手持ちを渡す「アツアツポテト」、相手に札を置く「毒された贈り物」、3枚に同じマークを探す「スリーカード」です。</p></div></section>
<footer><p>通常版が対象。『ドブルキッズ』や作品コラボ版のルールは含みません。日本語版の仕様は販売元、図の遊び方は版元が公開している日本語の通常版説明書で確認しました。</p>
<a href="{u('games/dobble/')}">ドブルの作品ページへ戻る</a><a href="{JP}">ホビージャパンの日本語版情報</a><a href="{CLASSIC}">版元の日本語説明書（PDF）</a></footer></article>''', PATH, extra=f"<style>{STYLE}</style>")
