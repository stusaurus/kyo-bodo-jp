"""An editorial, non-playable Geister guide scoped to the Mobius listing."""
PATH = "guides/rules/geister/"
MOBIUS = "https://mobiusgames.shop-pro.jp/?pid=144929015"
RULEBOOK = "https://www.goblins.net/files/downloads/Geister_Multilingual_Rules.pdf"
# Original felt-and-paper theatre silhouettes. They do not depict the supplied pieces.
HERO = '''<svg viewBox="0 0 480 310" role="img" aria-labelledby="ge-hero-img" focusable="false">
<title id="ge-hero-img">二つの影絵。手前の札は色が見えるが、向こうの札は輪郭しか見えない。</title>
<defs><linearGradient id="ge-dusk" x2="0" y2="1"><stop stop-color="#243f48"/><stop offset="1" stop-color="#112631"/></linearGradient>
<linearGradient id="ge-gold" x2="1" y2="1"><stop stop-color="#f6dec3"/><stop offset="1" stop-color="#b79069"/></linearGradient>
<pattern id="ge-grain" width="31" height="23" patternUnits="userSpaceOnUse"><path d="M1 12l6-2m13-6 3 2m2 13-4 2" stroke="#f3d5ac" stroke-opacity=".14" fill="none"/></pattern></defs>
<path d="M14 17q69-6 230 0t223 8l-5 260-447 5Z" fill="url(#ge-dusk)" stroke="#a18f72" stroke-width="2"/>
<path d="M15 17h451v270H15z" fill="url(#ge-grain)"/>
<circle cx="319" cy="85" r="51" fill="#f3d2a1" opacity=".89"/><path d="M273 97q50 13 95-5m-103 17q61 16 107-4" stroke="#a08b76" stroke-width="3" fill="none" opacity=".66"/>
<path d="M30 222l71-112H7m451 92-65-76h77" fill="#0c202c" opacity=".45"/>
<path d="M28 233q162-41 428-12v56H22Z" fill="#132832"/><path d="M43 234q215-37 393-15" stroke="#989879" stroke-width="2" stroke-dasharray="4 8" fill="none"/>
<path d="M274 97q11-25 36-9 12 9 16 35l17 70-30-10-13 19-14-15-16 5 1-46Z" fill="#172a38" stroke="#716e68" stroke-width="1.5"/>
<path d="M351 156q2-20 16-19 16-1 22 20l9 54-26-9-10 13-18-7Z" fill="#122832" stroke="#5f6867" stroke-width="1.5"/>
<path d="M82 170q5-38 27-42 23-7 36 18l17 84-29-6-15 15-19-12-24 6Z" fill="url(#ge-gold)" stroke="#5e5148" stroke-width="2"/>
<path d="M91 191l6-23 15-4 9 21-12 15Z" fill="#326d79" stroke="#164d5c" stroke-width="2"/><path d="m103 171 5-2 6 14" fill="none" stroke="#acf4e4" stroke-width="2"/>
<path d="M158 187q9-23 25-18 19 3 21 31l11 34-19-7-16 12-14-7-18 7Z" fill="#c7b79c" stroke="#5e5148" stroke-width="2"/>
<path d="M173 190h12l11 11-11 13-13-4-5-13Z" fill="#9c463f" stroke="#5d2c32" stroke-width="2"/><path d="m174 192 8 1 5 4" stroke="#ffb998" stroke-width="2" fill="none"/>
<path d="M73 244h140m60-29h113" fill="none" stroke="#c7a76d" opacity=".64" stroke-width="2"/>
</svg>'''
CSS = '''
.ge{max-width:1080px;margin:18px auto 54px;padding:0 clamp(12px,3vw,28px);font-size:16px;line-height:1.7;color:#233235}
.ge *{box-sizing:border-box}.ge :is(h1,h2,h3,p,figure,ol,ul){margin:0}.ge a{color:#255b61;text-underline-offset:4px}.ge a:focus-visible{outline:3px solid #ad642b;outline-offset:3px}
.ge-hero{display:grid;grid-template-columns:1fr 1fr;align-items:center;background:#142c36;color:#fff0d9;border-radius:6px 6px 24px 6px;overflow:hidden;padding:clamp(17px,4vw,43px);gap:10px;border:1px solid #66716a}
.ge-hero a{color:#ffd99c}.ge-k{font-size:.78rem;font-weight:800;letter-spacing:.11em}.ge-hero h1{font-size:clamp(32px,5vw,60px);line-height:1.14;letter-spacing:-.045em;margin:8px 0 11px}.ge-hero h1 span{display:block;font-size:.58em;letter-spacing:.02em}.ge-hero strong{font-size:clamp(18px,3.1vw,29px);display:block;margin-bottom:9px;line-height:1.38}.ge-hero p{max-width:27em}
.ge-hero svg{display:block;width:100%;height:auto;max-height:275px}.ge-hero figcaption{font-size:.75rem;text-align:center;color:#dfcaac}
.ge-nav{display:flex;gap:0 15px;flex-wrap:wrap;border-bottom:1px solid #b8bdac}.ge-nav a:nth-child(n),.ge-source a{display:inline-flex;align-items:center;min-height:44px;min-width:44px}
.ge section{padding:clamp(23px,4vw,41px) 0;border-bottom:1px solid #b8bdac;scroll-margin-top:110px}.ge h2{font-size:clamp(23px,3.8vw,36px);line-height:1.36;margin:4px 0 12px}
.ge-setup{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.72fr);align-items:center;gap:18px}.ge-setup svg{display:block;width:100%;max-height:224px}.ge figcaption{margin-top:8px;font-size:.86rem}
.ge-example{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);gap:16px;align-items:center;background:#edf1e9;border:1px solid #a8b7a7;padding:clamp(12px,2.7vw,20px);border-radius:6px 22px 6px 6px}.ge-example svg{display:block;width:100%;max-height:210px}.ge-example ul{padding-left:1.25em}
.ge-win{counter-reset:end;list-style:none;padding:0;display:grid;gap:9px;margin-top:15px!important}.ge-win li{position:relative;display:grid;grid-template-columns:40px minmax(0,1fr);align-items:center;gap:10px;border:1px solid #a8b8ad;border-radius:6px 6px 14px 6px;padding:11px 13px;background:#ecf3ed}.ge-win li::before{display:grid;place-items:center;counter-increment:end;content:counter(end);background:#286976;color:white;width:37px;height:37px;border-radius:50%;font-weight:800}.ge-win li:nth-child(2){background:#f8ece5;border-color:#c6a594}.ge-win li:nth-child(2)::before{background:#873c3c}.ge-win li:last-child{background:#f7eed9;border-color:#b9ae83}.ge-win li:last-child::before{background:#67512c}
.ge-win h3{font-size:1.02rem}.ge-win p{font-size:.9rem}.ge-source{display:flex;flex-wrap:wrap;gap:0 18px}
@media(max-width:650px){.ge{margin-top:12px}.ge-hero{grid-template-columns:minmax(0,1fr);gap:7px;padding:15px 14px}.ge-hero svg{max-height:158px}.ge-setup,.ge-example{grid-template-columns:minmax(0,1fr);gap:10px}.ge-setup svg,.ge-example svg{max-height:184px}.ge section{scroll-margin-top:94px}}
'''
def setup_board():
    cells = "".join(f'<rect x="{28+c*28}" y="{16+r*28}" width="28" height="28" fill="{("#d7ded2" if (c+r)%2==0 else "#b9c9bf")}" stroke="#586b67" stroke-width=".7"/>' for r in range(6) for c in range(6))
    markers = "".join(f'<circle cx="{42+c*28}" cy="{30+r*28}" r="8" fill="{("#374b51" if r<2 else "#2c697c" if (c+r)%2==0 else "#954d44")}"/>' for r in (0,1,4,5) for c in (1,2,3,4))
    gates = '<path d="M31 30h-18m6-5-6 5 6 5m172-5h18m-6-5 6 5-6 5" fill="none" stroke="#175b66" stroke-width="2.4" stroke-linejoin="round"/>'
    return '<svg viewBox="0 0 224 201" role="img" aria-labelledby="ge-grid" focusable="false"><title id="ge-grid">6列6行。左右の端の列を空け、上下それぞれ中央4列・各自の手前2段に8駒を置く。下側から見ると上の二隅が自分の出口。</title>'+cells+markers+gates+'</svg>'
EXAMPLE = '''<svg viewBox="0 0 340 200" role="img" aria-labelledby="ge-one" focusable="false">
<title id="ge-one">ひとつ先のマスにいる相手を取る例。移動前には相手の色が分からず、取った例では赤だった。</title>
<path d="M3 10h334v178H3z" fill="#1d3740" rx="10"/>
<g stroke="#71867e" stroke-width="1"><path d="M19 57h114v76H19Z" fill="#e0e6d8"/><path d="M19 95h114M57 57v76m38-76v76" fill="none"/><path d="M207 57h114v76H207Z" fill="#e0e6d8"/><path d="M207 95h114m-76-38v76m38-76v76" fill="none"/></g>
<circle cx="38" cy="114" r="12" fill="#346a7c" stroke="#173b47" stroke-width="2"/><circle cx="76" cy="114" r="12" fill="#303d41" stroke="#272c2b" stroke-width="2"/><circle cx="264" cy="114" r="12" fill="#346a7c" stroke="#173b47" stroke-width="2"/>
<path d="M147 94h42m-13-9 13 9-13 9" stroke="#f2d6a2" stroke-width="4" fill="none"/><path d="m274 152 14-5 13 6-1 11-12 7-13-4Z" fill="#af6257" stroke="#f7c8a1" stroke-width="2"/>
<g fill="#fce7be" font-size="14" font-weight="750" text-anchor="middle"><text x="76" y="38">動かす前</text><text x="266" y="38">取ったあと</text></g>
</svg>'''
def render_geister_rules(shell, u, asset):
    return shell("ガイスターの遊び方｜3つの勝ち方と出口の見分け方", "駒の正体、1マスの動き、相手を取ったあと、3つの勝ち方をオリジナル図解で説明。メビウスゲームズ取扱版。", f'''
<article class="ge" aria-labelledby="ge-title"><header class="ge-hero"><div>
<p class="ge-k"><a href="{u('games/geister/')}">ガイスターの作品情報</a> ／ 遊び方</p>
<h1 id="ge-title">ガイスター<span>の遊び方</span></h1><strong>取りたい駒と、取らせたい駒。</strong>
<p>相手には駒の色が見えません。近づいてくるおばけを取るか、それとも無視して自分の出口へ向かうか。動かし方に意図が出る、2人の読み合いです。</p></div>
<figure>{HERO}<figcaption>遊びの仕組みを表した影絵。実際の商品や駒の絵ではありません。</figcaption></figure></header>
<nav class="ge-nav" aria-label="遊び方の目次"><a href="#ge-setup">並べ方</a><a href="#ge-example">1手を図解</a><a href="#ge-win">3つの勝ち方</a></nav>
<section id="ge-setup"><p class="ge-k">01　相手には伏せる</p><h2>自分の8駒を、手前の中央に。</h2>
<div class="ge-setup"><div><p>各プレイヤーは、よいおばけ（青）と悪いおばけ（赤）を4個ずつ使います。手前2段の左右の端を空けた中央4列に、8個を好きな順番で並べます。背中の色は自分だけに見える向きに。先手はくじなどで決めます。</p></div>
<figure>{setup_board()}<figcaption>下が自分。上側の8駒が灰色なのは、相手の色が見えないため。矢印は自分が使う向こう側の出口です。</figcaption></figure></div></section>
<section id="ge-example"><p class="ge-k">02　一手は一駒・一マス</p><h2>取って初めて、色が分かる。</h2>
<figure class="ge-example">{EXAMPLE}<div><ul><li>自分の駒を縦か横に1マス。斜めには動かせません。</li><li>移動先に相手の駒があれば取り除きます。図では赤を取りました。</li><li>青を取ると自分の勝ちに近づきますが、赤を取ると相手の勝ちに近づきます。</li></ul></div><figcaption>盤面の一部を使った別の例です。動かす前に、相手の駒の背中は見えません。</figcaption></figure></section>
<section id="ge-win"><p class="ge-k">03　どれか一つで勝ち</p><h2>青を集める、赤を渡す、青を逃がす。</h2>
<ol class="ge-win"><li data-goal="capture"><div><h3>相手の青を4駒取る</h3><p>相手のよいおばけを全部取れたら勝ち。</p></div></li>
<li data-goal="sacrifice"><div><h3>自分の赤を4駒取ってもらう</h3><p>相手が自分の悪いおばけを全部取ったら、自分の勝ち。</p></div></li>
<li data-goal="escape"><div><h3>自分の青を1駒、向こうの角から外へ</h3><p>相手側の角にある出口を使います。角に着くだけでは勝ちではありません。青を、矢印の向きに盤の外へ動かしたら勝ちです。</p></div></li></ol></section>
<section><h2>確認した版とルール</h2><p>メビウスゲームズの取扱版。2人、10歳から、20分が目安。図はルール説明用のオリジナルです。</p><div class="ge-source"><a href="{MOBIUS}">メビウスゲームズの作品案内</a><a href="{RULEBOOK}">版元の説明書（多言語PDF）</a></div><p><a href="{u('games/geister/')}">作品情報に戻る</a></p></section>
</article>''', PATH, extra=f'<meta name="robots" content="noindex, nofollow"><style>{CSS}</style>')
