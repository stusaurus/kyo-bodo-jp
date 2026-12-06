"""Nine Tiles standard edition: static diagrams, original teaching symbols."""

from html import escape

PATH = "guides/rules/nine-tiles/"
OFFICIAL = "https://oinkgames.com/ja/games/analog/nine-tiles/"
DESIGN = "https://note.com/oinkgames/n/n2745a263dd47"
PUBLISHER_LISTING = "https://gamemarket.jp/game/14605"
OFFICIAL_CONTENTS = "https://oinkgames.com/ja/news/2TrpsI4fmqJiF8XS7F5liz/"
VIDEO = "https://www.youtube.com/watch?v=NgQOYDlHL8k"

SYMBOLS = {
    "leaf": ("葉", "#23674d", '<path d="M5 22c-1-9 5-15 16-17 1 11-5 18-15 17Zm1 0 11-11"/>'),
    "seed": ("種", "#a24a30", '<path d="M15 4c5 4 7 9 4 14s-9 6-12 1S8 9 15 4Zm-5 15 5-8"/>'),
    "fern": ("シダ", "#504487", '<path d="M11 24c4-7 5-13 3-21m-1 14-7-3m9-2 6-5m-6 0-5-3m3 16 7-2"/>'),
    "drop": ("しずく", "#215d7a", '<path d="M14 4c3 5 8 9 8 14a8 8 0 1 1-16 0c0-5 5-9 8-14Zm-4 14c0 2 1 3 3 4"/>'),
    "stem": ("芽", "#875218", '<path d="M14 24V13m0 5C7 18 4 13 5 8c6 0 9 3 9 9m0-3c0-7 4-10 9-10 0 7-3 10-9 10Z"/>'),
    "stone": ("石", "#565a64", '<path d="m4 18 4-10 9-2 7 11-3 5H7Zm4-10 5 7 11 2"/>'),
}

INITIAL = ("leaf", "leaf", "drop", "seed", "stem", "fern", "drop", "stone", "stem")
GOAL = ("stem", *INITIAL[1:4], "seed", *INITIAL[5:])
BACK = {0: "seed", 1: "fern"}
HIGHLIGHTS = {0, 4}
CHECK_MARKS = {1, 2}
CHECK_SWAP = (GOAL[0], GOAL[2], GOAL[1], *GOAL[3:])

CSS = """
.nt-guide{max-width:1120px;margin:22px auto 60px;padding:0 clamp(10px,3vw,26px);color:#252e26;line-height:1.72}
.nt-guide *{box-sizing:border-box}.nt-guide :is(h1,h2,h3,p,figure,ul,ol){margin:0}
.nt-guide a{color:#205a47;text-underline-offset:.2em}.nt-guide a:focus-visible{outline:3px solid #c05121;outline-offset:3px}
.nt-mast{display:grid;grid-template-columns:1.2fr .8fr;gap:16px;align-items:center;padding:clamp(15px,4vw,46px);background:#e9efdd;border:1px solid #b3c2a0;border-top:7px solid #244e3e;border-radius:3px}
.nt-mast h1{font-size:clamp(27px,5.4vw,64px);line-height:1.18;letter-spacing:-.035em;margin:.16em 0 .28em}.nt-mast .nt-hook{max-width:31ch;color:#314839;font-weight:750}
.nt-kicker{display:block;font:800 .76rem/1.3 ui-monospace,monospace;letter-spacing:.14em;color:#315b49}
.nt-mast-art{border-radius:3px;background-color:#d9e5d2;background-image:linear-gradient(#69896c38 1px,transparent 1px),linear-gradient(90deg,#69896c38 1px,transparent 1px);background-size:16px 16px;padding:8px}
.nt-mast-art svg{display:block;width:100%;height:auto;max-height:180px}
.nt-guide .nt-toc{display:flex;flex-wrap:wrap;gap:1px 14px;padding:6px 2px;border-bottom:1px solid #bac8b8}
.nt-guide .nt-toc a{display:inline-flex;align-items:center;min-height:44px;font-size:.85rem;font-weight:750}
.nt-guide .nt-section{margin-top:28px;scroll-margin-top:96px}.nt-guide h2{font-size:clamp(21px,3vw,35px);line-height:1.26;margin:.15em 0 .5em}
.nt-overview{display:grid;grid-template-columns:1fr 1fr;gap:12px}.nt-overview>section,.nt-finish>div{padding:clamp(12px,3vw,22px);background:#f6f6ec;border-top:2px solid #61826b}
.nt-guide ol,.nt-guide ul{padding-left:1.35em}.nt-guide li+li{margin-top:.42em}
.nt-example{border:1px solid #b6c7b6;background:#f2f5eb;padding:clamp(12px,3vw,25px)}
.nt-guide .nt-caption{font-size:.84rem;color:#435449;margin:.35em 0 .9em}
.nt-boards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(8px,2vw,24px)}
.nt-board{padding:clamp(7px,2vw,14px);background:#fefdf6;border:1px solid #b5c4b3;border-radius:4px;min-width:0}
.nt-board h3{font-size:1rem;line-height:1.4}.nt-count{color:#385746;font-weight:750;font-size:.8rem}
.nt-cells{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;margin-top:6px}.nt-piece{display:grid;place-items:center;aspect-ratio:1;background:#e6eadb;border:1px solid #98a58d;border-bottom:3px solid #a1ac94;border-radius:4px;line-height:1}
.nt-piece svg{width:min(72%,40px);height:auto}.nt-piece.nt-focus{outline:2px solid #b85327;outline-offset:-2px;background:#fff4d9}
.nt-twins{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:14px 0}.nt-twins>div{padding:10px;background:#fcfbf1;border-left:3px solid #6f8269}.nt-twins b{display:block}.nt-twins svg{width:24px;height:24px;vertical-align:middle}.nt-twins span{font-size:.88rem}
.nt-moves{padding-top:12px;border-top:1px dashed #93a28e}.nt-finish{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px}
.nt-position{padding:clamp(12px,3vw,24px);border-top:3px solid #746344;background:#f8f3e5}
.nt-check-pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(7px,2vw,17px);max-width:610px;margin-block:12px}
.nt-position .nt-check-note{background:#fdfaf1;padding:8px 10px;border-left:3px solid #746344}
.nt-check-pair .nt-board,.nt-check-pair .nt-board:first-child{grid-column:auto;display:grid;grid-template-columns:minmax(0,1fr);grid-template-rows:1fr auto;align-items:stretch;gap:0}
.nt-check-pair .nt-board .nt-cells{margin:6px 0 0}
@media(max-width:360px){.nt-check-pair .nt-board{padding:6px}.nt-check-pair .nt-cells{gap:3px}.nt-check-pair .nt-count{font-size:.75rem}}
.nt-guide footer{margin-top:27px;padding-top:11px;border-top:1px solid #b3c2ae;font-size:.88rem}
@media(max-width:580px){.nt-mast{grid-template-columns:1fr;gap:10px}.nt-mast-art svg{max-height:110px}.nt-overview{grid-template-columns:1fr}.nt-boards{grid-template-columns:repeat(2,minmax(0,1fr))}.nt-board:first-child{grid-column:1/-1;display:grid;grid-template-columns:1fr minmax(94px,1fr);align-items:center;gap:8px}.nt-board:first-child .nt-cells{margin:0}.nt-guide .nt-toc a{flex:0 0 auto}}
"""


def icon(key):
    label, color, path = SYMBOLS[key]
    return (
        f'<svg viewBox="0 0 28 28" aria-hidden="true" focusable="false" '
        f'fill="none" stroke="{color}" stroke-width="2.15" stroke-linecap="round" '
        f'stroke-linejoin="round">{path}</svg>'
    )


def board(title, status, faces, marked=()):
    pieces = "".join(
        f'<span class="nt-piece{" nt-focus" if i in marked else ""}">{icon(face)}</span>'
        for i, face in enumerate(faces)
    )
    aria = "。".join(
        "・".join(SYMBOLS[key][0] for key in faces[start:start + 3])
        for start in (0, 3, 6)
    )
    return f"""<section class="nt-board">
<div><h3>{title}</h3><p class="nt-count">{status}</p></div>
<div class="nt-cells" role="img" aria-label="{escape(aria)}">{pieces}</div></section>"""


COVER = """<svg viewBox="0 0 305 130" aria-hidden="true" focusable="false">
<path d="M12 108H293M39 17v100m223-100v100" fill="none" stroke="#75947c" stroke-dasharray="3 5"/>
<g transform="translate(35 28) rotate(-12 37 37)">
  <rect x="0" y="5" width="75" height="75" rx="9" fill="#758d69"/>
  <rect width="75" height="75" rx="9" fill="#f7f7e8" stroke="#335a42"/>
  <path d="M16 58C15 33 31 21 56 17c1 25-14 43-37 42m-3 3 29-30" stroke="#23674d" stroke-width="4" stroke-linecap="round" fill="none"/>
</g>
<path d="M115 48c15-21 48-23 66-6l-1-14m1 14-14 2M188 81c-16 21-48 23-66 6l1 14m-1-14 14-2" fill="none" stroke="#ac572f" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(197 25) rotate(11 37 37)">
  <rect x="0" y="5" width="75" height="75" rx="9" fill="#956d52"/>
  <rect width="75" height="75" rx="9" fill="#fff1df" stroke="#894c29"/>
  <path d="M42 15c12 10 18 23 10 36s-23 15-30 3c-6-11 4-25 20-39ZM30 54l10-21" fill="none" stroke="#a24a30" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
</g>
</svg>"""


def render_nine_tiles_rules(shell, u, asset):
    product = u("games/nine-tiles/")
    assert sum(a == b for a, b in zip(INITIAL, GOAL)) == 7
    assert INITIAL[4] == GOAL[0] and BACK[0] == GOAL[4] and BACK[1] != GOAL[4]
    assert sorted(GOAL) == sorted(CHECK_SWAP)
    assert {i for i, (a, b) in enumerate(zip(GOAL, CHECK_SWAP)) if a != b} == CHECK_MARKS
    body = f"""
<article class="nt-guide" aria-labelledby="nt-title">
<header class="nt-mast"><div>
<span class="nt-kicker">PATTERN STUDIO / 3 × 3</span>
<h1 id="nt-title">ナインタイルの遊び方</h1>
<p class="nt-hook">表が同じでも、裏はちがう。9枚を入れ替え、裏返して、お題と同じ3×3をいち早くつくる。</p>
</div><div class="nt-mast-art">{COVER}</div></header>
<nav class="nt-toc" aria-label="このガイドの目次"><a href="#nt-setup">準備</a><a href="#nt-round">1ラウンド</a><a href="#nt-example">図解で見る</a><a href="#nt-result">完成の見分け方</a></nav>
<div class="nt-overview">
<section class="nt-section" id="nt-setup"><span class="nt-kicker">01 / SET UP</span><h2>自分の9枚を用意</h2>
<p>手元に1人9枚のタイルを用意します。通常版1箱はタイル36枚、お題カード30枚で、2〜4人用です。</p></section>
<section class="nt-section" id="nt-round"><span class="nt-kicker">02 / RACE</span><h2>めくったら全員同時</h2>
<ol><li>お題を1枚表にして、全員で確認。</li><li>手元のタイルを動かしたり裏返したりして、お題と同じ模様・配置の3×3をつくります。</li><li>完成したと思ったら、お題と自分の並びを見くらべ、9か所の模様と位置が合っているか確かめます。</li></ol></section>
</div>
<section class="nt-example nt-section" id="nt-example"><span class="nt-kicker">03 / TWO FACES</span><h2>同じ葉でも、どちらを使う？</h2>
<p>お題の中央には「種」。いま上の列に見える「葉」は2枚あります。どちらをひっくり返すかで、結果が変わります。</p>
<p class="nt-caption">練習用のオリジナル図です。実際の製品のタイルやお題ではありません。</p>
<div class="nt-boards">
{board("お題", "合わせる9か所", GOAL)}
{board("入れ替える前", "7／9か所一致", INITIAL, HIGHLIGHTS)}
{board("移動・反転のあと", "9／9か所一致", GOAL, HIGHLIGHTS)}
</div>
<div class="nt-twins" aria-label="上の列の葉が描かれた2枚のタイルの裏面">
<div><b>左上の葉</b><span>{icon("leaf")} 葉 → {icon("seed")} 種</span></div>
<div><b>上段中央の葉</b><span>{icon("leaf")} 葉 → {icon("fern")} シダ</span></div>
</div>
<ol class="nt-moves"><li>左上の「葉」と中央の「芽」を入れ替えます。</li><li>中央に移った「葉」を裏返すと「種」に。上段中央の「葉」は動かさず、9か所が一致します。</li></ol>
</section>
<section class="nt-section nt-position" id="nt-result"><span class="nt-kicker">04 / FINAL CHECK</span><h2>模様の数も、置く場所も</h2>
<p>同じ模様が同じ枚数あっても、位置が入れ替わっていれば未完成。お題と並べたタイルを、同じマス同士で見くらべます。</p>
<div class="nt-check-pair">
{board("お題の配置", "比較する位置：上段中央と右端", GOAL, CHECK_MARKS)}
{board("模様は同じ、位置が逆", "7／9か所一致・まだ未完成", CHECK_SWAP, CHECK_MARKS)}
</div>
<p class="nt-check-note"><strong>見つけ方：</strong>上段中央は「葉」、右端は「しずく」が正しい位置。2枚の場所を入れ替えると、9か所が一致します。</p>
<p class="nt-caption">カードの取り方、得点やペナルティなどの詳しい取り決めは、お手元の通常版に同梱の説明書でご確認ください。</p>
</section>
<footer><p><a href="{product}">ナインタイルの商品情報に戻る</a></p>
<p>出典：<a href="{OFFICIAL}">オインクゲームズの通常版紹介</a>・<a href="{VIDEO}">公式紹介動画</a>・<a href="{DESIGN}">公式の作品解説</a>・<a href="{OFFICIAL_CONTENTS}">メーカーの製品仕様</a>・<a href="{PUBLISHER_LISTING}">メーカーによるゲームマーケット掲載</a>。</p></footer>
</article>
"""
    return shell(
        "ナインタイルの遊び方｜準備・3×3の図解・完成の見分け方",
        "ナインタイル通常版の遊び方。9枚のタイルの裏表、3×3をそろえる手順、完成の判定をオリジナル図で解説。",
        body,
        PATH,
        extra=f"<style>{CSS}</style>",
    )
