"""Editorial guide for Japanese Carcassonne 21, no official art or sim."""
PATH = "guides/rules/carcassonne/"
JP = "https://www.mobius-games.co.jp/HansimGluck/Carcassonne21.html"
PUBLISHER = "https://www.hans-im-glueck.de/en/game/carcassonne/"
BASE = PUBLISHER
SUPPLEMENT = "https://www.hans-im-glueck.de/wp-content/uploads/2024/11/Carcassonne-v3_Supplement_EN_web.pdf"

MAP = '''<svg viewBox="0 0 550 260" aria-hidden="true" focusable="false">
<defs><pattern id="ca-fields" width="27" height="27" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".65" fill="#8f805d" opacity=".43"/></pattern>
<pattern id="ca-wall" width="9" height="5" patternUnits="userSpaceOnUse"><path d="M0 0h9M6 0v5" stroke="#984a31" stroke-width=".8"/></pattern>
<linearGradient id="ca-hill" x2="0" y2="1"><stop stop-color="#d2cc99"/><stop offset="1" stop-color="#c1ae79"/></linearGradient></defs>
<rect x="0" y="0" width="550" height="260" rx="12" fill="#ede2c8"/>
<path d="M0 150 60 104l40 14 46-35 48 9 30-26 63 27 52-21 78 46 67-25 66 22v145H0z" fill="url(#ca-hill)"/>
<path d="M0 178c90 5 77 41 157 39 62-2 100-56 192-52 81 4 103 32 201 18v77H0z" fill="#c8c09a"/>
<path d="M0 195c57 2 98 50 163 39 75-13 107-64 184-53 70 10 111 53 203 29" fill="none" stroke="#a9bcb0" stroke-width="23"/>
<path d="M0 195c57 2 98 50 163 39 75-13 107-64 184-53 70 10 111 53 203 29" fill="none" stroke="#e2e7d1" stroke-width="1.2"/>
<path d="M0 0h550v260H0z" fill="url(#ca-fields)"/>
<path d="M8 163c57-18 104-22 141-35 45-16 84-44 122-37 52 10 72 53 123 50 67-4 109-16 150-5" stroke="#a5694e" stroke-width="7" fill="none"/>
<path d="M8 163c57-18 104-22 141-35 45-16 84-44 122-37 52 10 72 53 123 50 67-4 109-16 150-5" stroke="#f5deb1" stroke-width="3" fill="none"/>
<g stroke="#834031" stroke-width="1.7" fill="#b95f45"><path d="M118 128V95h4v-7h4v7h7v-7h4v7h4v33zM104 118V80h4v-6h4v6h6v38zM144 118V85h4v-7h4v7h7v-7h4v40z"/><path d="M98 130v-21h15v7h15v-7h15v7h16v-7h12v21z" fill="#be6f4f"/><path d="M98 119h73v11H98z" fill="url(#ca-wall)"/></g>
<g transform="translate(399 79)" stroke="#847053" stroke-width="1.8"><path d="M-12 21V-1L2-16 18 0v23z" fill="#e7d5ae"/><path d="M-18 2 2-20 22 1" fill="none" stroke="#9d5479" stroke-width="5"/><path d="M-11 21v-9Q-4 5 2 12v9" fill="#847053"/><path d="M8 22V6h12v16" fill="#d4c9a0"/></g>
<g fill="#656e4a" stroke="#e5d7a8" stroke-width="1.2"><path d="m51 99 8-16 8 16zm18-7 7-15 7 15zm271 37 7-15 7 15zm-17 8 8-16 8 16zm162-27 6-13 6 13zm-17-1 7-15 7 15z"/></g>
<g fill="#fff7df" stroke="#865239" stroke-width="2"><circle cx="66" cy="149" r="5"/><circle cx="233" cy="95" r="5"/><circle cx="447" cy="138" r="5"/></g>
<g transform="translate(492 42)" stroke="#5b5945" fill="none"><circle r="19"/><path d="M0-22V22m-21-22h42"/><path d="M0-14 4 2 0-2-4 2z" fill="#9f4935"/></g>
<path d="M27 25h80m-80 7h53m385 204h58" stroke="#8f7953" stroke-width="1.5"/>
</svg>'''

CSS = '''
.ca-route{max-width:1050px;margin-inline:auto;background:#fbf6e8;color:#322815;border:1px solid #d7c6a1;border-radius:14px;padding:clamp(15px,4vw,46px);box-shadow:0 12px 40px #3d2e1314}
.ca-route h1,.ca-route h2{font-family:"Yu Mincho","Hiragino Mincho ProN",serif;line-height:1.23;letter-spacing:.02em;color:#312615;overflow-wrap:anywhere}
.ca-route h1{font-size:clamp(2rem,6vw,4.2rem);margin:.35em 0}.ca-route h1 span{display:block;font-size:.47em;letter-spacing:.12em}
.ca-note{color:#733829;font-weight:700;letter-spacing:.1em}.ca-route p,.ca-route li{line-height:1.8}.ca-route figure{margin:0}.ca-route svg{display:block;width:100%;height:auto}
.ca-route figcaption{font-size:.88rem;color:#665238;margin-top:7px}
.ca-hero{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(12px,4vw,44px);align-items:center;padding-bottom:18px}
.ca-jump{display:flex;flex-wrap:wrap;gap:8px 18px;border-block:1px solid #ccb991;padding:8px 0;margin:18px 0}
.ca-jump a,.ca-jump a:nth-child(3),.ca-sources a{display:inline-flex;align-items:center;min-height:44px;min-width:44px;color:#793623;text-decoration:underline;text-underline-offset:4px}
.ca-route section{padding:24px 0;border-bottom:1px solid #dac9a7;scroll-margin-top:1rem}.ca-route h2{font-size:clamp(1.45rem,3.8vw,2.3rem);margin:.35em 0}
.ca-route h3{font-size:1.11rem}.ca-route ul,.ca-route ol{padding-left:1.35em}
.ca-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;list-style:none;padding:0!important}
.ca-steps li{border-top:5px solid #9e563d;padding:12px;background:#f0e5cc;border-radius:0 0 8px 8px;min-width:0}
.ca-steps strong{display:block}.ca-steps p{margin:.4em 0 0}
.ca-example{padding:clamp(12px,3.2vw,25px);background:#efe3c4;border:1px solid #d8c39c;border-radius:12px}
.ca-trace{display:flex;align-items:center;gap:5px;margin:10px 0}
.ca-trace span{display:grid;place-items:center;min-height:43px;flex:1;min-width:0;background:#fff7e4;border:1px solid #a36948;border-radius:7px;color:#4d2b1b;font-size:.86rem;text-align:center}
.ca-trace b{color:#8c452f}.ca-cut{background:#d7e0c8!important;border-style:dashed!important}
.ca-score{border-collapse:collapse;width:100%;table-layout:fixed;font-size:.91rem}.ca-score th,.ca-score td{border-bottom:1px solid #d9c7a5;text-align:left;padding:9px 6px;overflow-wrap:anywhere;vertical-align:top}.ca-score thead th{background:#ecdfc1}.ca-score caption{text-align:left;font-weight:700;padding:0 0 8px}
.ca-route details{border:1px solid #cbb994;padding:0 10px;margin:12px 0;border-radius:8px}.ca-route summary{min-height:44px;cursor:pointer;padding:10px 0;line-height:1.5;color:#682f22;font-weight:700}
.ca-sources{padding-top:16px}.ca-sources a{margin-right:16px}.ca-route a:focus-visible,.ca-route summary:focus-visible{outline:3px solid #8f391e;outline-offset:3px}
@media(max-width:670px){.ca-hero,.ca-steps{grid-template-columns:1fr}.ca-route{padding:15px}.ca-hero h1{margin-top:.18em}.ca-route section{padding:20px 0}.ca-score{font-size:.82rem}}
'''


def render_carcassonne_rules(shell, u, asset):
    return shell(
        "カルカソンヌ21の遊び方｜道・街・修道院の得点",
        "地形をつなぎ、自分のコマを置くか決める。カルカソンヌ21の基本を、完成する道の図解と得点表で読む編集プレビュー。",
        f'''<article class="ca-route">
<header class="ca-hero"><div><p class="ca-note">中世の街道帖｜基本ゲーム</p><h1>カルカソンヌ21<span>の遊び方</span></h1>
<p>道をつなぐたびに地図が広がる。コマを置くか、次の好機まで残すか。その選択が得点を変えます。</p>
<p><strong>2〜5人</strong> ／ 約35分 ／ 7歳以上</p><p class="ca-note">日本語版「21」の基本ゲーム｜編集プレビュー</p></div>
<figure>{MAP}<figcaption>街道を描いたオリジナルの想像図。実際のタイル、配置例、商品ではありません。</figcaption></figure></header>
<nav class="ca-jump" aria-label="カルカソンヌ21の目次"><a href="#ca-prep">準備</a><a href="#ca-turn">手番</a><a href="#ca-example">道の完成図解</a><a href="#ca-win">得点と勝敗</a></nav>
<section id="ca-prep"><p class="ca-note">01｜地図の出発点</p><h2>最初は中央にタイル1枚</h2>
<p>スタートタイルを表に置き、ほかの基本地形タイルを裏向きに混ぜて山を作ります。各自は同じ色のコマを取り、1個を得点ボードの0へ。残る7個が手元のコマです。最年少の人から時計回り。まずは草原への配置を省き、川と修道院長も入れずに遊べます。</p></section>
<section id="ca-turn"><p class="ca-note">02｜1手の順番</p><h2>引いてつなぐ。置くか選ぶ。それから得点</h2>
<ol class="ca-steps"><li><strong>地形タイルを1枚引いて置く</strong><p>角だけでなく辺で接するように配置。回してかまいません。接する辺すべてで、道・街・草原をつなげます。</p></li>
<li><strong>置いたタイルにコマを置くか選ぶ</strong><p>手元から最大1個。道・街・修道院のうち場所を一つ選び、そのつながった地形に誰のコマもない場合だけ置けます。</p></li>
<li><strong>完成した地形を数える</strong><p>この配置で道・街・修道院が完成したら得点。完成した地形にいたコマは持ち主の手元へ戻ります。</p></li></ol>
<details><summary>他のタイルにあるコマでも、置けない？</summary><p>同じ道や街につながっていれば置けません。別々にコマを置いた地形が、あとでつながることはあります。その場合、完成時はコマが最多の人に得点。同数最多なら全員が満点を得ます。</p></details></section>
<section id="ca-example"><p class="ca-note">03｜手番の図解</p><h2>道を閉じると、3点とコマ1つが手元に戻る</h2>
<p>手番の前、表の道は2枚分で、片方の端だけが開いています。道にいるのは自分のコマ1個。ここで道が行き止まるタイルを置きます。</p>
<figure class="ca-example"><div class="ca-trace" aria-label="道の両端が閉じる3枚の位置関係"><span>道の始点</span><b aria-hidden="true">━</b><span>自分のコマ</span><b aria-hidden="true">━</b><span class="ca-cut">新しい終点</span></div>
<p><strong>数えるのは道を含むタイル3枚 → 3点。</strong> 道にコマを追加する必要はありません。自分のコマは得点して戻るので、次の手番以降にまた使えます。</p>
<figcaption>位置関係だけを示す独自の図。タイルの絵は公式素材を使っていません。</figcaption></figure></section>
<section id="ca-win"><p class="ca-note">04｜地図の完成と勝敗</p><h2>早く取る点と、最後に数える点</h2>
<table class="ca-score"><caption>基本ゲームの得点早見</caption><thead><tr><th scope="col">地形</th><th scope="col">途中で完成したとき</th><th scope="col">最後まで未完成なら</th></tr></thead><tbody>
<tr><th scope="row">道</th><td>道を含む1枚につき1点</td><td>同じく1枚1点</td></tr>
<tr><th scope="row">街</th><td>街を含む1枚・紋章1つにつき各2点</td><td>街の1枚・紋章1つにつき各1点</td></tr>
<tr><th scope="row">修道院</th><td>周囲8枚がそろえば自分の1枚も含めて9点</td><td>自分の1枚で1点＋周囲の1枚につき1点</td></tr>
</tbody></table>
<p>地形タイルが尽きたら残ったコマの得点を加え、合計が最も多い人が勝ち。草原を使うルールでは、つながった草原に接する完成した街の数を最後に数え、1街3点。草原に寝かせたコマは途中では戻りません。</p>
<details><summary>草原を遊ぶのはいつから？</summary><p>初回は道・街・修道院だけでも遊べます。慣れたら公式補足で、区切られた草原の見分け方、コマを置く条件、最後の最多判定を確認してください。川・修道院長はこのガイドの範囲外です。</p></details></section>
<footer class="ca-sources"><p>基本ゲームの解説。メビウスゲームズの日本語版情報と原出版社の第3版資料を照合。同梱の日本語説明書は未照合のため、編集用のプレビューです。</p>
<a href="{u('games/carcassonne/')}">カルカソンヌの作品情報へ</a><a href="{JP}">日本販売元の「21」</a><a href="{BASE}">原出版社の基本説明書</a><a href="{SUPPLEMENT}">原出版社の草原補足（英語PDF）</a></footer>
</article>''',
        PATH, extra=f'<meta name="robots" content="noindex, nofollow"><style>{CSS}</style>',
    )
