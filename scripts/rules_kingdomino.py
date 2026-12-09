"""An illustrated surveying notebook for the original Japanese Kingdomino."""
PATH = "guides/rules/kingdomino/"
JP = "https://tendaysgames.shop/?pid=128960191"
RULES = "https://blueorangegames.eu/wp-content/uploads/2023/04/Kingdomino-Rules-EN.pdf"
MULTILINGUAL = "https://blueorangegames.eu/wp-content/uploads/2017/04/KINGDOMINO_rules_ML.pdf"


def districts():
    squares = [("forest", 1, 1), ("forest", 2, 1), ("forest", 1, 2), ("forest", 2, 2),
               ("forest", 3, 3), ("castle", 2, 3), ("field", 0, 2), ("field", 0, 3)]
    colors = {"forest": "#367064", "castle": "#754f3b", "field": "#b7853a"}
    tile = []
    for kind, x, y in squares:
        u, v = 15 + x*50, 15 + y*50
        tile.append(f'<rect x="{u+2}" y="{v+2}" width="46" height="46" rx="4" fill="{colors[kind]}"/>')
        if kind == "forest":
            tile.append(f'<path transform="translate({u+12} {v+13})" d="M1 23 9 3l8 20H1m14 0 7-14 8 14Z" fill="#aed1ad" opacity=".81"/>')
        if kind == "field":
            tile.append(f'<path transform="translate({u+12} {v+15})" d="M0 20l17-17m-7 20L27 6m-6 18L33 12" stroke="#f3d696" stroke-width="1.8"/>')
        if kind == "castle":
            tile.append(f'<path transform="translate({u+12} {v+16})" d="M0 20V3h5v4h6V3h5v4h5V3h5v17Z" fill="#f2d5ac"/>')
    for x,y in ((1,1),(2,2),(0,3)):
        u,v=15+x*50+28,15+y*50+7
        tile.append(f'<path transform="translate({u} {v})" d="m0 1 5 4 5-6 4 6 5-4-2 10H2Z" fill="#ffe19a" stroke="#6d4625" stroke-width="1.3"/>')
    return f'''<svg class="kd-map" viewBox="0 0 280 280" role="img" aria-label="地形の模式図。つながった森4マスに王冠2個。斜めの森は別の1マスで王冠なし。畑2マスに王冠1個。">
    <defs><pattern id="kd-cell" x="15" y="15" width="50" height="50" patternUnits="userSpaceOnUse"><path d="M0 0h50v50" fill="none" stroke="#6b857f" stroke-width="1.25"/></pattern></defs>
    <rect x="15" y="15" width="250" height="250" rx="7" fill="#eceddd" stroke="#557974" stroke-width="2"/>
    <rect x="15" y="15" width="250" height="250" fill="url(#kd-cell)"/>
    {"".join(tile)}
    <path d="M64 66h102v102H64z" fill="none" stroke="#193b35" stroke-width="3" stroke-dasharray="6 4"/>
    <circle cx="189" cy="189" r="30" fill="none" stroke="#853d2f" stroke-width="2.4" stroke-dasharray="4 4"/>
    </svg>'''


def render_kingdomino_rules(shell, u, asset):
    return shell("キングドミノの遊び方｜次の順番と、王冠の得点",
        "テンデイズゲームズの日本語版。今の地形を取るか次を先に選ぶか、5×5の置き方と王冠の得点を独自の地図で読む。", f'''
<style>
.kd-guide{{--pine:#143e39;--ivory:#fbf6e7;--coal:#233b36;--amber:#f2cd83;--line:#cfc5a1;color:var(--coal);background:var(--ivory);max-width:66rem;border:1px solid var(--line);border-radius:1.15rem;margin:auto;overflow:hidden}}
.kd-intro{{padding:clamp(.95rem,3.5vw,2.65rem) clamp(.95rem,5.1vw,4rem);background:#163a35;color:#fff0c8}}.kd-intro h1{{color:#fff2d4;font-size:clamp(1.85rem,5vw,3.6rem);line-height:1.13;margin:.28rem 0 .65rem;letter-spacing:-.055em}}
.kd-trail,.kd-eyebrow{{font-size:.76rem;font-weight:800;letter-spacing:.105em;margin:0 0 .45rem}}.kd-intro a{{color:#fff0c8;text-underline-offset:.18em}}.kd-intro .kd-eyebrow{{color:var(--amber)}}.kd-dek{{font-size:clamp(.96rem,2.2vw,1.3rem);line-height:1.55;margin:.32rem 0}}.kd-meta{{color:#f7dc9b;font-weight:800;font-size:.86rem;margin:.62rem 0 0}}
.kd-map-art{{display:block;width:100%;height:auto;aspect-ratio:1120/416;object-fit:cover}}.kd-index{{display:flex;flex-wrap:wrap;gap:0 1rem;padding:.25rem clamp(.9rem,5.1vw,4rem);background:#e7eadb}}
.kd-guide .kd-index a,.kd-guide footer a{{display:inline-flex;align-items:center;min-height:44px;color:#20584e;text-decoration:underline;text-underline-offset:.18em;font-weight:750}}.kd-guide a:focus-visible{{outline:3px solid #a65e32;outline-offset:3px}}
.kd-notes{{padding:clamp(.9rem,4.1vw,3.35rem);display:grid;gap:1.25rem}}.kd-notes section,.kd-notes footer{{min-width:0;scroll-margin-top:110px;border-top:1px solid #9c9e79;padding-top:.83rem}}.kd-eyebrow{{color:#517568}}.kd-notes h2{{color:#1f4d43;line-height:1.22;margin:.25rem 0 .65rem}}.kd-notes p,.kd-notes li,.kd-notes dd{{line-height:1.66}}
.kd-roster{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.65rem;margin:.6rem 0}}.kd-roster div{{background:#e9eddf;padding:.62rem;border-top:3px solid #466e5f}}.kd-roster dt{{font-weight:800}}.kd-roster dd{{margin:0;font-size:.86rem}}.kd-turn{{padding-left:1.3rem}}
.kd-choice{{padding:.7rem .85rem;background:#f1e4bf;border-left:4px solid #a27342}}.kd-scorecard{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);align-items:center;gap:.8rem;background:#e7ebdf;padding:clamp(.6rem,3vw,1.25rem);border:1px solid #b2bea7;border-radius:.65rem}}.kd-map{{display:block;width:100%;max-width:23rem;height:auto;margin:auto}}.kd-scorecard ol{{padding-left:1.3rem;margin:.4rem 0}}.kd-scorecard li+li{{margin-top:.3rem}}.kd-small{{font-size:.86rem;color:#4b5f54}}
.kd-source{{display:flex;flex-wrap:wrap;gap:0 1rem}}
@media(max-width:600px){{.kd-scorecard{{grid-template-columns:1fr}}.kd-roster{{gap:.35rem}}.kd-roster div{{padding:.4rem}}.kd-map{{max-width:19rem}}}}
</style>
<article class="kd-guide" aria-labelledby="kd-title">
<header class="kd-intro">
<p class="kd-trail"><a href="{u('games/kingdomino/')}">キングドミノの作品情報</a> ／ 遊び方</p>
<p class="kd-eyebrow">王国の測量帳 / テンデイズゲームズ 日本語版</p>
<h1 id="kd-title">キングドミノの遊び方</h1>
<p class="kd-dek">欲しい土地は目の前。でも、その一枚で次は何番目？</p>
<p class="kd-meta">2〜4人 ・ メーカー目安15分 ・ 8歳以上</p>
</header>
<img class="kd-map-art" src="{asset('rules/kingdomino-surveyor-map.webp')}" width="1120" height="416" decoding="async" alt="川に沿う畑と方位を示す測量図。製品・タイルとは異なるオリジナル挿絵。">
<nav class="kd-index" aria-label="遊び方の目次"><a href="#kd-setup">準備</a><a href="#kd-turn">手番と順番</a><a href="#kd-place">置き方</a><a href="#kd-score">王冠の得点</a><a href="#kd-end">勝敗</a></nav>
<div class="kd-notes">
<section id="kd-setup"><p class="kd-eyebrow">01 / 城から始める</p><h2>人数で、王様と土地の枚数が変わる</h2>
<p>各自の前にスタートタイルと城を置きます。土地タイルを混ぜ、人数に合った枚数を使用します。</p>
<dl class="kd-roster"><div><dt>2人</dt><dd>各自の王様2個<br>土地24枚 / 場4枚</dd></div><div><dt>3人</dt><dd>各自の王様1個<br>土地36枚 / 場3枚</dd></div><div><dt>4人</dt><dd>各自の王様1個<br>土地48枚 / 場4枚</dd></div></dl>
<p>場の列は番号の小さい順に並べ、地形の面を表にします。最初の列だけ王様をランダムな順に引いて、その色の人が空いた土地を一枚予約。全員が予約したら横に次の列を作ります。</p></section>
<section id="kd-turn"><p class="kd-eyebrow">02 / 次の一枚を予約</p><h2>いまの列を取って、次の列を選ぶ</h2>
<ol class="kd-turn"><li>いまの列で最小番号の土地に王様がいる人から。予約していたその土地を自分の王国に置きます。</li><li>その王様を次の列の空いている一枚に置き、次の土地を予約します。</li><li>いまの列を番号順に最後まで進めたら、さらに次の列を出します。2人でも王様ごとの番号順なので、必ず交互とは限りません。</li></ol>
<p class="kd-choice"><strong>今の王冠を取るか、次を早く選ぶか。</strong> 次の列で大きい番号を選ぶと、次回は小さい番号の人が先。欲しい地形に合うなら、王冠の少ない土地を取って先に動くのも手です。</p></section>
<section id="kd-place"><p class="kd-eyebrow">03 / 境界を見つける</p><h2>少なくとも一辺をつなぎ、5×5に収める</h2>
<p>土地タイルは2マス一体で回転できます。すでにある土地と少なくとも一辺で同じ地形が接するか、城のスタートタイルと辺で接すれば置けます。角だけでは不可。土地が増えても、城を含む全体が縦横5マス以内に収まることが条件です。城が中央である必要はありません。</p>
<p>どこにも置けなければ、その土地は捨てます。置けるときは置き、捨てた場合にも次の土地を予約します。</p></section>
<section id="kd-score"><p class="kd-eyebrow">04 / 測量帳の採点</p><h2>つながった土地の広さ × その中の王冠</h2>
<div class="kd-scorecard">{districts()}<div><ol><li><strong>つながった森4マス × 王冠2個 ＝ 8点。</strong></li><li>斜めの小さな森は別の領地。王冠がないので <strong>0点</strong>。</li><li>畑2マス × 王冠1個 ＝ <strong>2点</strong>。図の合計は <strong>10点</strong>。</li></ol>
<p class="kd-small">地形のつながりだけを示した模式図。実物のタイルや全体の配置例ではありません。</p></div></div></section>
<section id="kd-end"><p class="kd-eyebrow">05 / 領地ごとに合計</p><h2>最後の列を置き終えたら、得点を数える</h2>
<p>最後の列では土地を置くだけで、新たな予約はしません。すべての領地の得点を足し、最も高い人の勝ち。同点なら最大の領地のマス数、次に王冠の総数を比べ、それも同じなら勝利を分け合います。</p></section>
<footer>
<p class="kd-eyebrow">版と一次資料</p>
<p>このページは国内のテンデイズゲームズ版と原版基本ルールを対象にしています。3人用で使う枚数が異なる米国版や、2人用7×7の追加ルールは含めていません。</p>
<div class="kd-source"><a href="{JP}">テンデイズゲームズの製品情報</a><a href="{RULES}">Blue Orangeの原版説明書（PDF）</a><a href="{MULTILINGUAL}">原版の多言語説明書（PDF）</a><a href="{u('games/kingdomino/')}">作品情報へ戻る</a></div>
</footer></div></article>''', PATH)
