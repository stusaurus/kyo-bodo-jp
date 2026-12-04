"""Opt-in editorial proof for Sky Team. Never an interactive flight simulator."""
PATH = "guides/rules/sky-team/"
JP = "https://sugorokuya.jp/p/sky-team"
EN = "https://www.scorpionmasque.com/sites/scorpionmasque.com/files/st_rules01_en_06jun2023.pdf"
ART = "rules-sky-team-blue-hour-960.webp"

CSS = """
.sky{--navy:#0a1b2b;--ink:#142b3b;--paper:#f5f5ef;--run:#174d61;--amber:#ffc993;max-width:1070px;margin:18px auto 56px;padding:0 clamp(12px,3.3vw,32px);color:var(--ink);font-size:1rem;line-height:1.65}
.sky *{box-sizing:border-box}.sky :is(h1,h2,h3,p,figure){margin:0}.sky a{color:#104b60;text-underline-offset:.25em}.sky a:focus-visible,.sky summary:focus-visible{outline:3px solid #b95a31;outline-offset:3px}
.sky-cover{position:relative;isolation:isolate;display:grid;align-items:end;min-height:clamp(265px,48vw,434px);border-radius:17px 17px 4px 4px;overflow:hidden;background:#0d1d34;color:#fff9f0;box-shadow:0 9px 34px #182f4230}.sky-canvas{width:100%;height:100%;position:absolute;inset:0;object-fit:cover;object-position:center 52%;z-index:-2}.sky-cover:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,#051421ef 5%,#07182ac9 36%,#07162835 66%),linear-gradient(0deg,#071825e8,transparent 46%);pointer-events:none}.sky-cover>div{max-width:600px;padding:clamp(18px,4vw,44px)}.sky-cover h1{font-size:clamp(30px,5.1vw,61px);letter-spacing:-.03em;line-height:1.12;margin:7px 0 13px}.sky-cover h1 span{display:inline-block;white-space:nowrap}.sky-cover .sky-brow{color:#ffca93}.sky-cover .sky-deck{font-size:clamp(.95rem,1.7vw,1.14rem);line-height:1.54;max-width:25em}.sky-brow{font-weight:800;letter-spacing:.09em;color:#18576b;font-size:.78rem}.sky-meta{display:flex;flex-wrap:wrap;gap:5px 8px;margin-top:13px}.sky-meta span{padding:1px 9px;border:1px solid #a8c1ca;border-radius:3px;font-size:.79rem;color:#f1f9fa;background:#0c2338b5}
.sky-toc{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;margin-top:4px;background:#c5d3d2;border-bottom:1px solid #a7b9be}.sky .sky-toc a{display:grid;place-items:center;min-height:48px;background:#edf4f1;font-size:.88rem;font-weight:800;text-align:center;padding:4px}.sky section{margin-top:clamp(23px,5vw,49px);scroll-margin-top:13px}.sky h2{font-size:clamp(23px,4vw,37px);line-height:1.25;margin:4px 0 10px;letter-spacing:-.02em}
.sky-dispatch{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:12px 0}.sky-dispatch>div{border:1px solid #9db7bf;background:#e8f3f5;padding:12px;border-radius:5px}.sky-dispatch>div+div{border-color:#c6aa94;background:#f6ebe0}.sky-dispatch h3{font-size:1rem;margin-bottom:2px}
.sky-flow{list-style:none;padding:0;margin:13px 0 8px;counter-reset:steps;display:grid;grid-template-columns:repeat(3,1fr);gap:11px}.sky-flow li{counter-increment:steps;border-top:3px solid #235a6b;background:#f0f5f0;padding:10px 11px}.sky-flow b{display:block;color:#173b4b}.sky-flow b:before{content:"0" counter(steps) " / ";font-family:monospace;color:#15566e}
.sky-demo{margin-top:13px!important;background:#0c2234;color:#f1fbfb;border-radius:11px;padding:clamp(9px,2.3vw,24px);border:1px solid #27495a}.sky-demo figcaption{font-size:.88rem;color:#d2e5e9;border-top:1px solid #52707b;margin-top:11px;padding-top:8px}.sky-lines{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.sky-line{border:1px solid #618394;padding:10px;border-radius:6px;background:#102f42}.sky-line h3{font-size:1.02rem;margin:0 0 5px;color:#e2f6ff}.sky-line p{font-size:.92rem}.sky-equation{display:flex;align-items:center;flex-wrap:wrap;gap:5px;margin:8px 0}.sky-token{display:inline-grid;place-items:center;min-width:29px;min-height:34px;padding:3px 7px;border:1px solid #7fc0d9;border-radius:6px;font-weight:850;color:#daf5ff;background:#17495c}.sky-token ~ .sky-token{border-color:#e5a66d;color:#ffdfa1;background:#4d342f}.sky-equation strong{color:#ffdaa5;font-size:1.11rem}.sky-safety{border:1px solid #b3c6c7;border-left:5px solid #287785;margin-top:11px!important;padding:12px;background:#eef3ef}.sky-landing{list-style:none;padding:0;margin:12px 0;display:grid;grid-template-columns:repeat(2,1fr);gap:7px}.sky-landing li{border:1px solid #a8bcc0;border-radius:4px;background:#edf3ef;padding:9px 10px}.sky-landing span{display:block;font-size:.8rem;font-weight:800;color:#1d5670}.sky-details{margin:12px 0;border-block:1px solid #abc0c7;padding:0 8px}.sky-details summary{min-height:46px;padding:9px 0;font-weight:800;cursor:pointer}.sky-details p{padding-bottom:8px}.sky footer{margin-top:29px;border-top:1px solid #adc1c4;padding-top:9px;font-size:.84rem}.sky footer a{min-height:44px;display:inline-flex;align-items:center;margin-right:12px}
@media(max-width:650px){.sky-cover{min-height:0;display:block;isolation:auto}.sky-cover:after{content:none}.sky-cover>div{padding:14px 15px 17px;background:linear-gradient(160deg,#12293e,#0b1b2c)}.sky-canvas{display:block;position:relative;inset:auto;z-index:auto;min-height:152px;height:clamp(152px,45vw,218px);object-position:center 52%}.sky-toc{grid-template-columns:repeat(2,1fr)}.sky-flow,.sky-lines{grid-template-columns:1fr}.sky-flow{gap:6px}.sky-dispatch>div{padding:9px}.sky-landing li{padding:7px;font-size:.91rem}}
"""

def render_sky_team_rules(shell, u, asset):
    return shell("スカイチームの遊び方｜無言の連携と着陸の条件",
        "スカイチームの基本ゲーム。2人でダイスを置く順、機体の傾きと速度の違い、最後の着陸条件を独自図解で紹介します。",
        f'''<article class="sky"><header class="sky-cover">
<img class="sky-canvas" data-editorial-art="sky-team" src="{asset(ART)}" width="960" height="540" alt="" fetchpriority="high" decoding="async">
<div><p class="sky-brow">YUL / 二人の進入記録</p><h1><span>スカイチーム</span><span>の遊び方</span></h1>
<p class="sky-deck">相談できるのは、ダイスを振る前まで。あとは一手ずつ、相手に何を任せるかを伝えながら、二人で旅客機を着陸させます。</p>
<div class="sky-meta" aria-label="作品の基本情報"><span>2人専用</span><span>20分</span><span>12歳以上</span><span>基本・モントリオール</span></div></div></header>
<nav class="sky-toc" aria-label="このページの目次"><a href="#sky-setup">準備</a><a href="#sky-turn">ラウンド</a><a href="#sky-example">出目の図解</a><a href="#sky-end">着陸条件</a></nav>
<section id="sky-setup"><p class="sky-brow">01 / 準備</p><h2>二人の役割は、同じではない</h2>
<p>基本のモントリオール・トリドー空港用。中央にコントロールパネルを置き、高度と進入のトラック、機体傾度のディスク、各マーカーとスイッチを箱の手順書の初期位置に。進入トラックの印に合わせて他機コマを置きます。</p>
<div class="sky-dispatch"><div><h3>機長　青</h3><p>ダイス4個とついたて。着陸装置とブレーキを担当。</p></div><div><h3>副操縦士　オレンジ</h3><p>ダイス4個とついたて。フラップを担当。</p></div></div>
<p>傾き・エンジン・無線は二人に出番があります。どちらも自分の色、または共用の場所に置き、印刷された数字の条件にも従います。</p></section>
<section id="sky-turn"><p class="sky-brow">02 / 7ラウンド</p><h2>振ったら、ダイスが会話になる</h2><ol class="sky-flow">
<li><b>方針を相談</b>先に他機をどかすか、どの程度進むかを話し、各自4個をついたての裏で振ります。相談で出目や「どの数字を置くか」は指定しません。</li>
<li><b>黙って交互に1個</b>高度トラックの矢印の人から空きマスへ。ルール違いの訂正を除き、振った後は無言です。各自、傾きとエンジンに最低1個ずつ置きます。</li>
<li><b>高度を下げる</b>全8個を使ったら高度トラックを1段進め、ダイスを回収します。機体が着陸する表示になれば、進入位置を確認します。</li>
</ol></section>
<section id="sky-example"><p class="sky-brow">03 / 二人で1組</p><h2>エンジンは合計。傾きは差。</h2>
<p>二人が1個ずつ置く場所は、2個目が入ったときに効果を読みます。同じ出目でも置く場所で意味が変わります。</p>
<figure class="sky-demo"><div class="sky-lines"><div class="sky-line"><h3>エンジン｜進み方を決める</h3><div class="sky-equation" aria-label="機長の2と副操縦士の5を足して7"><span class="sky-token">2</span><span>＋</span><span class="sky-token">5</span><strong>＝ 7</strong></div><p>合計7がこの時点の二つの目印の間なら、滑走路へ1マス近づきます。目印の位置により0・1・2マスが変わります。</p></div>
<div class="sky-line"><h3>傾き｜左右のバランスを取る</h3><div class="sky-equation" aria-label="機長と副操縦士が共に3。差は0"><span class="sky-token">3</span><span>−</span><span class="sky-token">3</span><strong>＝ 0</strong></div><p>二つが同じなら、今の傾きのままです。片方が大きければ、その側へ差の分だけ傾きます。</p></div></div>
<figcaption>数字と図は遊び方の模式図です。実際の盤面やダイスの図柄ではありません。</figcaption></figure>
<p class="sky-safety"><strong>進む前に、無線。</strong>無線に置いたダイスの目は現在のマスを起点にした何マス目かを表し、該当位置の他機コマを1個取り除きます。今いる位置に他機が残ったまま、さらに前進すると敗北です。</p></section>
<section id="sky-end"><p class="sky-brow">04 / 到着</p><h2>空港に着いただけでは、まだ勝てない</h2><p>進入側に空港、高度側に着陸する機体が見えたら最終ラウンド。先に空港に着いた場合は進みすぎないよう待ち、高度だけ先に尽きたら敗北です。最後はエンジンの合計を進入の目印ではなく、ブレーキと比べます。</p>
<ol class="sky-landing" aria-label="基本ゲームの四つの着陸条件"><li><span>01 / 進入路</span>他機コマが残っていない</li><li><span>02 / 機体</span>傾きが水平</li><li><span>03 / 準備</span>フラップ・着陸装置がすべて有効</li><li><span>04 / 停止</span>エンジンの合計がブレーキ値<strong>未満</strong></li></ol>
<details class="sky-details"><summary>迷ったら：ブレーキと速度が同じなら？</summary><p>同じでは止まりきれず敗北です。ブレーキ4なら、最後のエンジン合計3は条件を満たし、4は満たしません。停止条件を満たせるなら、すべてのブレーキを有効にしなくても構いません。</p></details></section>
<footer><p>すごろくや発売の日本語版（基本シナリオ）が対象。暫定の編集プレビューです。詳細の手順は原出版社の英語版を参照し、箱の日本語手順書でお確かめください。</p><a href="{u('games/sky-team/')}">スカイチームの作品情報</a><a href="{JP}">すごろくやの日本語版案内</a><a href="{EN}">原出版社の手順書（英語PDF）</a></footer>
</article>''', PATH, extra=f'<meta name="robots" content="noindex, nofollow"><style>{CSS}</style>')
