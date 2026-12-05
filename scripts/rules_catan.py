"""Opt-in, unindexed editorial teaching proof for CATAN. Original chart, no playable UI."""
PATH = "guides/rules/catan/"
JP = "https://gp-inc.biz/items/catan-standard/"
FAQ = "https://gp-inc.biz/catan-faq/"
EN = "https://www.catan.com/sites/default/files/2025-03/CN3081%20CATAN%E2%80%93The%20Game%20Rulebook%20secure%20%281%29.pdf"

CSS = """
.ct{--ocean:#122e34;--ink:#242d29;--pap:#f5edd8;--rust:#8c3f24;max-width:1160px;margin:14px auto 55px;padding:0 clamp(11px,3.4vw,31px);color:var(--ink);line-height:1.64}
.ct *{box-sizing:border-box}.ct :is(h1,h2,h3,p,figure){margin:0}.ct a{color:#174b43;text-underline-offset:.21em}.ct a:focus-visible,.ct summary:focus-visible{outline:3px solid #ac6038;outline-offset:3px}
.ct-cover{display:grid;grid-template-columns:minmax(0,.94fr) minmax(0,1.06fr);background:#f4e7c9;border:1px solid #b9a779;border-radius:6px 18px 6px 6px;overflow:hidden;min-height:360px;box-shadow:0 10px 32px #3e482625}.ct-copy{align-self:center;padding:clamp(17px,4vw,45px)}
.ct-kicker{font-weight:850;letter-spacing:.12em;font-size:.79rem;color:#83452a}.ct-cover h1{font-size:clamp(33px,5.8vw,70px);letter-spacing:-.041em;line-height:1.07;margin:7px 0 17px}.ct-cover h1 span{display:block;font-size:.5em;letter-spacing:-.03em;font-weight:720;margin-top:7px}
.ct-deck{font-size:clamp(.96rem,1.5vw,1.17rem);max-width:23em}.ct-edition{font-size:.82rem;color:#533d2a;margin-top:12px!important}.ct-cover figure{background:var(--ocean);display:flex;flex-direction:column;justify-content:center;padding:15px 14px 11px;color:#f6e6b4}.ct-map{display:block;width:100%;height:auto}.ct-cover figcaption{font-size:.78rem;text-align:right;line-height:1.35;color:#f0e2b7}
.ct-meta{display:flex;flex-wrap:wrap;gap:5px 8px;margin-top:12px}.ct-meta span{display:inline-block;padding:2px 7px;border:1px solid #9c8a62;background:#fffaea;font-size:.83rem;font-weight:850}
.ct-toc{display:grid;grid-template-columns:repeat(4,1fr);gap:5px;margin:10px 0 4px;background:#e4dbbf;padding:5px;border-radius:4px}.ct .ct-toc a{display:grid;place-items:center;text-align:center;min-height:46px;padding:3px;font-size:.9rem;color:#154a3e;background:#faf4e3;font-weight:750}
.ct-section{margin-top:clamp(23px,5.7vw,54px);scroll-margin-top:18px}.ct h2{font-size:clamp(25px,4vw,42px);line-height:1.22;margin:4px 0 12px;letter-spacing:-.02em}
.ct-start,.ct-turn{list-style:none;margin:10px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px}.ct-start li,.ct-turn li{background:#f4eddb;padding:11px 12px;border-top:3px solid #9e7950}.ct-turn li{border-color:#396052;background:#ecf0e7}.ct li strong{display:block}
.ct-exchange{background:#153139;color:#faf2d7;padding:clamp(9px,3.4vw,28px);border-radius:9px;border:1px solid #335c59;margin-top:14px!important}.ct-exchange .ct-bay{padding:clamp(9px,2vw,17px);border:1px solid #79948c;background:#1b3a40}.ct-exchange .ct-bay+.ct-bay{margin-top:9px}.ct-bay h3{font-size:1.04rem;margin-bottom:5px}.ct-bay p{font-size:.91rem;color:#e2e9d8}.ct-tiles{display:flex;flex-wrap:wrap;gap:4px 6px;margin:7px 0}.ct-tiles span{display:inline-flex;align-items:center;justify-content:center;border:1px solid #e3ce98;padding:3px 7px;border-radius:4px;min-height:33px;background:#f3e4b6;color:#21322e;font-weight:800;font-size:.87rem}.ct-tiles .wool{background:#d9d6a1}.ct-tiles .brick{background:#e1a77d}.ct-tiles .wood{background:#cad6aa}.ct-tiles .grain{background:#edd08a}
.ct-build{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;align-items:center}.ct-build svg{max-width:100%;height:auto;display:block}.ct figcaption.ct-note{font-size:.83rem;color:#e5e5d0;border-top:1px solid #76998c;margin-top:11px;padding-top:8px}
.ct-points{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;margin:10px 0}.ct-points div{background:#ede4c7;border-bottom:2px solid #a27a42;padding:10px}.ct-points strong{font-size:1.15rem;display:block}
.ct details{margin-top:12px;padding:0 10px;background:#f5ebd3;border-block:1px solid #bca783}.ct summary{cursor:pointer;min-height:46px;padding:10px 0;font-weight:800}.ct details p{padding-bottom:10px}.ct-sources{border-block:1px solid #af9d78;padding:12px 0;margin-top:27px;font-size:.86rem}.ct-sources a{display:inline-flex;align-items:center;min-height:44px;margin-right:15px}
@media(max-width:650px){.ct-cover{display:flex;flex-direction:column;min-height:0}.ct-cover figure{padding:6px 11px 7px}.ct-map{max-height:195px}.ct-copy{padding:14px}.ct-cover h1{margin:5px 0 8px}.ct-meta{margin-top:7px}.ct-edition{margin-top:6px!important}.ct-toc{grid-template-columns:repeat(2,1fr)}.ct-start,.ct-turn,.ct-build{grid-template-columns:1fr}.ct-points{gap:4px}.ct-points div{padding:7px;font-size:.84rem}}
"""

# Original coastal field-journal, not the official map or pieces.
CHART = '''
<svg class="ct-map" viewBox="0 0 660 410" role="img" aria-labelledby="ct-chart-title">
<title id="ct-chart-title">海図を開く。沿岸の集落から緑の丘へ交易路がのびる創作イラスト</title>
<defs><radialGradient id="ctSea"><stop stop-color="#426a69"/><stop offset="1" stop-color="#173238"/></radialGradient>
<linearGradient id="ctLand" y2="1" x2=".72"><stop stop-color="#e4bc70"/><stop offset=".44" stop-color="#b59f55"/><stop offset="1" stop-color="#527249"/></linearGradient>
<pattern id="ctGrid" width="27" height="27" patternUnits="userSpaceOnUse"><path d="M0 27V0h27" stroke="#a9bfad" opacity=".13" fill="none"/></pattern>
<pattern id="ctRidges" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-31)"><path d="M0 0v8" stroke="#4e5a30" opacity=".35"/></pattern></defs>
<rect x="0" y="0" width="660" height="410" rx="13" fill="url(#ctSea)"/><rect x="15" y="15" width="630" height="380" rx="4" fill="url(#ctGrid)" stroke="#ddba78"/>
<g fill="none" stroke="#b3d0bb" opacity=".33" stroke-width="1.4">
<path d="M41 260q46-11 88 4t85 4m-149 31q37-14 77 0m-89 23q41-11 84 1m365-118q70-19 104-9m-95 27q60-12 92-7m-76 21q40-10 76-8M40 127q38-16 78-11m-56 31q38-12 57-6"/>
<path d="M94 240c9-33-4-55 22-72s64-10 71-50 35-46 83-37 63-32 111-34 51 13 86 27 54-1 71 16 7 35-14 51-18 32 6 38 42 17 45 40-39 41-72 38-49 25-69 38-42-4-71 6-42 38-62 47-65-26-96-15-81 7-96-16-5-45-15-55z"/>
</g>
<path d="M112 239c11-28-3-52 20-60s61-12 69-48 35-44 78-29 61-34 100-36 52 24 83 29 62-6 62 14-41 41-26 59 54 7 55 44-19 34-49 24-49 24-71 41-35-7-67 5-50 39-65 41-60-26-86-12-70 11-82-10 1-47-21-62z" fill="url(#ctLand)" stroke="#f4d48a" stroke-width="3"/>
<g fill="none" stroke="#f5d987" stroke-opacity=".38" stroke-width="1.2"><path d="M146 193q88-41 145-31t87-28 91 2m-317 66q90-42 151-31t83-32 72 6m-256 121q44-27 92-22t96-11q40-35 106-26m-255 66q44-22 62-18t62-6 64-29"/><ellipse cx="388" cy="170" rx="35" ry="17"/><ellipse cx="388" cy="170" rx="24" ry="11"/></g>
<path d="M135 204q26-8 57-31t57 22 47 42-50 43-97-12z" fill="url(#ctRidges)"/>
<g fill="#466244" stroke="#b8ad64" stroke-width="2"><path d="m270 190 43-69 29 47 27-25 40 48z"/><path d="m328 214 38-63 22 28 29-17 44 51z"/><path d="m337 137 13-18 21 23-16-8z" fill="#eece87"/></g>
<path d="m163 295q23-26 40-23t53-21 41-6 40-21 46-7 52-38 38-12" stroke="#182d28" stroke-width="6" stroke-linecap="round" fill="none"/><path d="m163 295q23-26 40-23t53-21 41-6 40-21 46-7 52-38 38-12" stroke="#f8d596" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round" fill="none"/>
<g stroke="#442e26" stroke-width="3" fill="#f8e4ae"><path d="m239 224 14-12 14 12v18h-28z"/><path d="m435 167 14-12 14 12v18h-28z"/><path d="m160 278 17-14 17 14v21h-34z"/></g>
<g transform="translate(77 76)" stroke="#edc888" fill="none"><circle r="36"/><circle r="27"/><path d="M0-36v72m-36-36h72M0-29l7 22 22 7-22 7L0 29l-7-22L-29 0l22-7z" fill="#d4ab63"/><circle r="4" fill="#234047"/></g>
<g transform="translate(526 326)" stroke="#e8cb94" stroke-width="2.3" fill="none"><path d="M-32 20q37-11 87 1M-22 26q28-6 62 1"/><path d="m-13 10 29 1-4 8h-19z" fill="#8d5131"/><path d="M0 10V-35l19 42H0" fill="#f2d99b"/><path d="M-2-27-15 6H-2" fill="#c5965e"/></g>
</svg>
'''

BUILD_MAP = '''
<svg viewBox="0 0 365 177" role="img" aria-labelledby="ct-road-title" class="ct-road">
<title id="ct-road-title">現在の開拓地から街道が二つ先までつながる。古い開拓地のすぐ隣には建てず、二つ先の空き交点に建てる</title>
<path d="M34 105 182 83l148 22" fill="none" stroke="#d7c994" stroke-width="9" stroke-linecap="round"/>
<path d="M34 105l148-22 148 22" fill="none" stroke="#518566" stroke-width="3" stroke-linecap="round"/>
<circle cx="182" cy="83" r="12" fill="#1b3a40" stroke="#f1b889" stroke-width="3"/><path d="m175 76 14 14m0-14-14 14" stroke="#f1b889" stroke-width="2.5"/>
<circle cx="330" cy="105" r="14" fill="#e6c17c"/>
<path d="m20 93 14-11 14 11v22H20zm295 0 15-11 15 11v22h-30z" fill="#e6c17c" stroke="#342917" stroke-width="2.5"/>
<text x="34" y="144" text-anchor="middle" font-size="17" fill="#fff2cc">今の拠点</text>
<text x="180" y="49" text-anchor="middle" font-size="17" fill="#ffcfaa">隣は不可</text>
<text x="313" y="146" text-anchor="middle" font-size="17" fill="#fff2cc">新しい開拓地</text>
</svg>
'''

def render_catan_rules(shell, u, asset):
    return shell("カタンの遊び方｜資源交換から開拓地まで",
        "カタンの基本の準備、資源の受け取り、交換、建設、10点までを、独自の海図と手順例で説明する編集用プレビューです。",
        f'''<article class="ct">
<header class="ct-cover"><div class="ct-copy"><p class="ct-kicker">港から先へ｜開拓の手引き</p><h1>カタン<span>の遊び方</span></h1>
<p class="ct-deck">欲しい資源が、自分の土地からは出ない。誰かと交換して道をのばし、空いている場所に新しい開拓地を建てます。</p>
<div class="ct-meta" aria-label="ジーピーの新しいスタンダード版の商品仕様"><span>3〜4人</span><span>約60分</span><span>8歳以上</span></div>
<p class="ct-edition">新スタンダード版の仕様｜編集プレビュー</p></div><figure>{CHART}<figcaption>創作の海図。実際の盤面・商品画像ではありません。</figcaption></figure></header>
<nav class="ct-toc" aria-label="カタンの遊び方の目次"><a href="#ct-start">準備</a><a href="#ct-turn">手番</a><a href="#ct-example">交換の図解</a><a href="#ct-win">勝ち方</a></nav>
<section class="ct-section" id="ct-start"><p class="ct-kicker">島に着いたら</p><h2>二つの開拓地から始める</h2>
<ol class="ct-start"><li><strong>地形をならべる</strong>初めてなら箱の基本配置図を使い、地形と数字、砂漠の盗賊を用意。</li><li><strong>自分の色を決める</strong>各自、開拓地2つと、それぞれに接する街道を初期配置に置きます。</li><li><strong>最初の資源を持つ</strong>2つ目の開拓地に接する、資源が出る地形から受け取ります。</li></ol></section>
<section class="ct-section" id="ct-turn"><p class="ct-kicker">集める・交わす・建てる</p><h2>手番ではまず、誰の土地が実ったかを見る</h2>
<ol class="ct-turn"><li><strong>ダイスを2個振る</strong>合計が地形の数字と一致すれば産出。手番の人に限らず、その土地に面した開拓地は1枚、都市は2枚。</li><li><strong>足りない資源を交換</strong>手番の人が、相手の同意を得て交換できます。相手が見つからなければ、通常は同じ資源4枚と好きな資源1枚を交換する方法も。</li><li><strong>資源を払って建てる</strong>街道は道をつなぎます。開拓地は空いた交点に。都市は、すでにある自分の開拓地と入れ替えます。</li></ol>
<details><summary>ダイスの合計が「7」のときは？</summary><p>資源は出ません。資源カードを8枚以上持つ人は半分（端数は切り捨て）を戻します。手番の人は盗賊を別の土地へ動かし、隣接する相手1人から資源を1枚、見ないで引きます。盗賊がいる土地は、数字が出ても資源を生みません。</p></details>
</section>
<section class="ct-section" id="ct-example"><p class="ct-kicker">一手を読む｜交換と建設</p><h2>足りないレンガを手に入れ、開拓地を一つ増やす</h2>
<p>木材・羊毛2枚・小麦はある。でもレンガがない。ここで、羊毛を欲しがる相手がレンガを持っていました。</p>
<figure class="ct-exchange">
<div class="ct-bay"><h3>交換前｜レンガが足りない</h3><div class="ct-tiles" aria-label="交換前、木材1、羊毛2、小麦1"><span class="wood">木材 1</span><span class="wool">羊毛 2</span><span class="grain">小麦 1</span></div><p>手番の自分が羊毛1枚を出し、相手のレンガ1枚を受け取ります。</p></div>
<div class="ct-bay ct-build"><div><h3>交換後｜4種類を1枚ずつ払う</h3><div class="ct-tiles" aria-label="開拓地の費用：木材、レンガ、羊毛、小麦を1枚ずつ"><span class="wood">木材 1</span><span class="brick">レンガ 1</span><span class="wool">羊毛 1</span><span class="grain">小麦 1</span></div><p>自分の街道がつながる空き交点へ。隣の交点に建物があれば建てられません。</p></div>{BUILD_MAP}</div>
<figcaption class="ct-note">交換と建設の創作例。既存の街道を2辺分持つ状況で、盤面・資源カードの図柄は再現していません。</figcaption></figure>
</section>
<section class="ct-section" id="ct-win"><p class="ct-kicker">次に何を作るか</p><h2>自分の手番で、10点に届いたら勝ち</h2>
<div class="ct-points"><div><strong>1点</strong>開拓地</div><div><strong>2点</strong>都市</div><div><strong>0点</strong>街道そのもの</div></div><p>開拓地を都市に替えると、拠点の点数は1点から2点になります。条件を満たした最長交易路や最大騎士力、勝利点の発展カードでも点が加わります。</p></section>
<footer class="ct-sources"><p>日本で販売される新スタンダード版（JAN 4543471004512）の案内と、原出版社の英語基本ルールに基づく確認用ページです。最新版の日本語基本説明書の現物は未照合。大会限定の手順はここに含めていません。</p>
<a href="{u('games/catan/')}">カタンの作品情報</a><a href="{JP}">日本出版社の版情報</a><a href="{FAQ}">日本出版社のFAQ</a><a href="{EN}">原出版社の基本ルール（英語PDF）</a></footer>
</article>''', PATH, extra=f'<meta name="robots" content="noindex, nofollow"><style>{CSS}</style>')
