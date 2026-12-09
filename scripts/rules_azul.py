"""Illustrated guide to the basic Japanese edition, using original editorial graphics."""
PATH = "guides/rules/azul/"
JP = "https://hobbyjapan.games/azul/"
RULES = "https://cdn.svc.asmodee.net/production-nextmove/uploads/sites/4/2024/06/EN-Azul-Rules-Next-Move-web.pdf"


def intersections():
    # Abstract neutral installed tiles; source patterns and full board layout are not reproduced.
    parts = []
    for x, y in ((0,1),(1,1),(2,1),(1,0)):
        x0,y0=41+x*55,25+y*54
        center=(x,y)==(1,1)
        parts.append(f'<rect x="{x0}" y="{y0}" width="50" height="49" rx="5" fill="{"#c17340" if center else "#2f7183"}" stroke="#173944" stroke-width="1.2"/>')
        if center:
            parts.append(f'<path d="M{x0+25} {y0+12}l11 12-11 12-11-12Z" fill="#fff0c8" stroke="#6b492b"/>')
        else:
            parts.append(f'<path d="M{x0+9} {y0+34}q15-25 32-19" stroke="#afced1" stroke-width="2" fill="none"/>')
    return f'''<svg class="az-tiles" viewBox="0 0 259 170" role="img" aria-label="中央に新しいタイルを置く。横3枚、縦2枚。交差する新しい1枚も両方に含めた合計5点。">
      <rect width="259" height="170" rx="11" fill="#dfebe6"/>
      {"".join(parts)}
      <path d="M42 144v-9m0 9h161m0 0v-9" fill="none" stroke="#266579" stroke-width="2.5"/>
      <path d="M26 24h8m-8 0v105m0 0h8" fill="none" stroke="#886331" stroke-width="2.5"/>
      <text x="121" y="162" text-anchor="middle" font-size="16" font-weight="800" fill="#224d5c">横3枚</text>
      <text transform="translate(18 78) rotate(-90)" text-anchor="middle" font-size="13" font-weight="800" fill="#70552e">縦2枚</text>
    </svg>'''


def render_azul_rules(shell,u,asset):
    return shell("アズールの遊び方｜同じ色を取り、壁の交差で5点",
        "ホビージャパン日本語版。工房で同色を全部取る理由、図案ライン、横と縦の得点を、オリジナル挿絵と図で説明。",f'''
<style>
.az-book{{--ultra:#164d63;--ink:#243c3e;--paper:#f6f1e3;--edge:#becbc1;margin:auto;max-width:69rem;color:var(--ink);background:var(--paper);border:1px solid var(--edge);border-radius:1rem;overflow:hidden}}
.az-book a{{color:#1c576c;text-underline-offset:.17em}}.az-book a:focus-visible{{outline:3px solid #a75f30;outline-offset:3px}}
.az-banner{{position:relative;background:#0e3342;color:#fff3cf;padding:clamp(1rem,4vw,3.4rem) clamp(1rem,7vw,5rem)}}.az-banner h1{{color:#fff3cf;font-size:clamp(2rem,5.5vw,4rem);line-height:1.05;letter-spacing:-.057em;margin:.35rem 0 .6rem}}.az-banner a{{color:#f5e2b5}}.az-banner .az-kicker{{color:#e9c17b}}
.az-kicker{{font-weight:850;font-size:.73rem;letter-spacing:.11em;margin:0 0 .4rem;color:#3f6470}}.az-trail{{font-size:.82rem;margin:0 0 .8rem}}.az-lede{{margin:.25rem 0;line-height:1.63}}.az-meta{{font-size:.87rem;font-weight:800;color:#f6d99a;margin:.7rem 0 0}}
.az-art{{display:block;width:100%;height:auto;aspect-ratio:1120/438;object-fit:cover}}.az-nav{{background:#e1ebe5;padding:.28rem clamp(.9rem,5vw,3.5rem);display:flex;gap:0 1.25rem;flex-wrap:wrap}}.az-nav a,.az-sources a{{display:inline-flex;min-height:44px;align-items:center;font-weight:750}}
.az-body{{padding:clamp(1rem,5vw,3.7rem);display:grid;gap:1.6rem}}.az-body section,.az-body footer{{min-width:0;border-top:1px solid var(--edge);padding-top:.8rem;scroll-margin-top:104px}}.az-body h2{{color:#174656;margin:.28rem 0 .7rem;line-height:1.2}}.az-body p,.az-body li{{line-height:1.62}}.az-body ol,.az-body ul{{padding-left:1.3rem}}.az-twoparts{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.7rem}}
.az-twoparts div{{border-top:4px solid #386c7b;background:#e4ebe4;padding:.7rem .8rem}}.az-twoparts div+div{{border-top-color:#a27445;background:#f1e4c8}}.az-twoparts p{{margin:.35rem 0 0;font-size:.92rem}}.az-scoring{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:1.12rem;align-items:center;padding:.82rem;background:#e5ece4;border:1px solid #bbc9bc;border-radius:.65rem}}.az-tiles{{width:100%;height:auto;max-width:25rem;margin:auto;display:block}}.az-small{{font-size:.84rem;color:#395957}}.az-sources{{display:flex;gap:0 1rem;flex-wrap:wrap}}.az-caution{{border-left:3px solid #a16f3b;background:#f0e5cc;padding:.65rem .8rem}}
@media(max-width:580px){{.az-scoring{{grid-template-columns:1fr}}.az-twoparts div{{padding:.54rem}}.az-art{{min-height:120px}}}}
</style>
<article class="az-book" aria-labelledby="az-title">
<header class="az-banner"><p class="az-trail"><a href="{u('games/azul/')}">アズールの作品情報</a> ／ 遊び方</p>
<p class="az-kicker">窯出しから壁貼りへ / タイル職人の手帖</p><h1 id="az-title">アズールの遊び方</h1>
<p class="az-lede">欲しい色が3枚。2つしか空いていなくても、全部取る？</p><p class="az-meta">ホビージャパン日本語版 / 2〜4人 / 約30〜45分 / 8歳以上</p></header>
<img class="az-art" src="{asset('rules/azul-glazed-atelier.webp')}" width="1120" height="438" decoding="async" alt="釉薬のかかった陶片と、青緑の陶板が並ぶ職人の工房。製品・タイルとは異なるオリジナル挿絵。">
<nav class="az-nav" aria-label="遊び方の目次"><a href="#az-setup">準備</a><a href="#az-pick">タイルを取る</a><a href="#az-wall">壁に貼る</a><a href="#az-cross">得点の例</a><a href="#az-end">勝敗</a></nav>
<div class="az-body">
<section id="az-setup"><p class="az-kicker">01 / 工房から</p><h2>2人は5枚、3人は7枚、4人は9枚の工房</h2><p>各自のプレイヤーボードは色のある面を使い、得点を0に。袋でタイルを混ぜて、人数に応じた工房展示ボードに4枚ずつ置きます。先手マーカーはテーブル中央に置きます。</p></section>
<section id="az-pick"><p class="az-kicker">02 / 取る色はひとつ</p><h2>選んだ場所の同じ色を、まとめて全部取る</h2>
<div class="az-twoparts"><div><strong>工房から取る</strong><p>工房を1つ選び、同色をすべて取る。その工房の残りはテーブル中央へ。</p></div><div><strong>中央から取る</strong><p>中央の同色をすべて取る。そのラウンドで最初なら、先手マーカーも床列に置く。</p></div></div>
<p>取ったタイルは左側の図案ラインの<strong>1段だけ</strong>に、右から詰めます。すでにある色と同じ色しか足せません。その段に対応する壁の列に、すでに同色を貼っていれば置けません。</p>
<p class="az-caution"><strong>2つしか空いていない段に、3枚取ったら。</strong> 2枚でその段を埋め、残りの1枚は床列へ。ほかの段には分けられません。今の得点と引き換えに失点が出るので、別の色や別の段も見て決めます。</p></section>
<section id="az-wall"><p class="az-kicker">03 / 壁貼り</p><h2>場が空になったら、完成した段から1枚ずつ</h2><p>工房と中央のタイルがなくなったら、図案ラインを上から順に見ます。埋まった段は一番右の1枚を、壁の同じ高さにある同色の指定位置へ移して、その場で得点。段の残りは箱のふたへ。埋まっていない段にはタイルを残します。</p><p>最後に床列を左から数え、印刷された減点を引きます。得点は0点未満になりません。次のラウンドがあるときは、先手マーカーを取った人が工房を補充して先に取ります。</p></section>
<section id="az-cross"><p class="az-kicker">04 / 一手の得点</p><h2>縦にも横にもつながると、両方で点になる</h2>
<div class="az-scoring">{intersections()}<div><p><strong>横3枚 ＋ 縦2枚 ＝ 5点。</strong> オレンジのひし形が今回置く1枚です。横と縦の両方につながるなら、その新しい1枚も両方に含めて数えます。</p><p class="az-small">隣がまったくなければ1点。片方にだけつながるなら、その方向だけを数えます。斜めや隙間の先はつながりません。図は得点だけを示す模式図です。</p></div></div></section>
<section id="az-end"><p class="az-kicker">05 / 窯じまい</p><h2>壁に横一列5枚がそろったラウンドで終了</h2>
<p>誰かが横一列を完成させたラウンドの壁貼りと減点を全員が終えたら、完成した横列は各2点、縦列は各7点、同じ色を5枚貼った色は各10点を加えます。総得点が最も高い人が勝ち。同点なら完成した横列の多い人、それも同じなら勝利を分け合います。</p></section>
<footer><p class="az-kicker">版と一次資料</p><p>初代日本語版の基本ルール。灰色面、デュエル、サマーパビリオン等は含めません。</p><div class="az-sources"><a href="{JP}">ホビージャパンの製品情報</a><a href="{RULES}">Next Moveの基本説明書（PDF）</a><a href="{u('games/azul/')}">作品情報へ戻る</a></div></footer>
</div></article>''',PATH)
