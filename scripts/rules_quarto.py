"""Static illustrated guide to the standard four-by-four Quarto rules."""
from html import escape

PATH = "guides/rules/quarto/"
PUBLISHER = "https://en.gigamic.com/modern-classics/1049-quarto-3421271300410.html"
BOOK = "https://en.gigamic.com/index.php?controller=attachment&id_attachment=466"
DISTRIBUTOR = "https://cast-japan.com/common/pdf/2016PLAY_final.pdf#page=14"
# color, height, outline, top: each tuple represents a different legal piece.
SAMPLES = (("light", "tall", "round", "hollow"), ("light", "short", "square", "hollow"), ("light", "tall", "square", "solid"))
FINISH = ("light", "short", "round", "solid")
MISS = ("dark", "short", "round", "hollow")


def common(cells):
    return tuple(values[0] for values in zip(*cells) if len(set(values)) == 1)


def pin(x, y, value, key, scale=1):
    color, height, outline, top = value
    h = 48 if height == "tall" else 27
    body = f"url(#{key}-{color})"
    halo = "#eec48b" if color == "light" else "#a5795e"
    if outline == "round":
        shape = f'<path d="M-17 {-h}v{h}a17 8 0 0 0 34 0v{-h}Z" fill="{body}" stroke="#34231e"/><ellipse cy="{-h}" rx="17" ry="8" fill="{halo}" stroke="#613d29"/>'
    else:
        shape = f'<path d="M-18 {-h} 1 {-h-9} 18 {-h}v{h}L1 8-18 0Z" fill="{body}" stroke="#38251e"/><path d="M-18 {-h} 1 {-h-9} 18 {-h} 1 {-h+8}Z" fill="{halo}" stroke="#63412f"/><path d="M1 {-h+8}v{h}" stroke="#30221d" opacity=".46"/>'
    hole = f'<ellipse cy="{-h}" rx="6.2" ry="3.1" fill="#291e1b" stroke="#b38a67" stroke-width=".75"/>' if top=="hollow" else ""
    return f'<g transform="translate({x} {y}) scale({scale})"><ellipse cx="3" cy="3" rx="20" ry="8" fill="#281a1a" opacity=".28"/>{shape}{hole}<path d="M-11 {-h+7}v{h-13}" stroke="#fff2cb" opacity=".25" stroke-width="2"/></g>'


def inks(key):
    return f'''<defs>
<linearGradient id="{key}-light"><stop stop-color="#9b531f"/><stop offset=".27" stop-color="#e5b37a"/><stop offset=".60" stop-color="#bd8249"/><stop offset="1" stop-color="#744321"/></linearGradient>
<linearGradient id="{key}-dark"><stop stop-color="#351f1d"/><stop offset=".28" stop-color="#694439"/><stop offset=".54" stop-color="#533831"/><stop offset="1" stop-color="#251b1b"/></linearGradient>
</defs>'''


def exhibit():
    key = "qt-case"
    yset = (203, 193, 181, 169)
    row = "".join(pin(135+i*61,y,p,key,1.10) for i,(y,p) in enumerate(zip(yset,SAMPLES+(FINISH,))))
    woods = "".join(f'<path d="M{22+i*9} {37+i%4*17}q74-21 123-11t155 3" stroke="{("#9c6a49" if i%3==0 else "#7e503e")}" opacity="{.12 + (i%5)*.042:.2f}" stroke-width="{.5+i%3*.4}" fill="none"/>' for i in range(19))
    paths = "".join(f'<path d="M{80+i*63} {203-i*12}l65 45m{-65-i*6} {-5+i*2}l253-48" stroke="#e2ba84" stroke-width="1" opacity=".23" fill="none"/>' for i in range(5))
    return f'''<svg viewBox="0 0 470 267" role="img" aria-labelledby="qt-cover-art" focusable="false"><title id="qt-cover-art">木彫りの駒の標本。形や高さが違う明色の4個が列を作る概念図</title>
{inks(key)}<rect x="10" y="12" width="450" height="243" fill="#362825" rx="7"/><path d="M10 45h450M38 12v243M420 12v243" fill="none" stroke="#b78b62" opacity=".35"/>
{woods}<path d="M55 192 302 145 410 206 158 251 55 204Z" fill="#794d34" stroke="#f1c694" stroke-width="1.2"/>{paths}<path d="M115 218l244-43" stroke="#f4ca82" opacity=".65" fill="none" stroke-dasharray="3 4"/>{row}
<path d="M99 81h242m-242-5v10m242-10v10" stroke="#bb9475" fill="none" opacity=".58"/><text x="99" y="63" fill="#ead1a5" font-size="11" letter-spacing="2" font-family="sans-serif">TIMBER STUDY · 4 BY 4</text>
<circle cx="399" cy="80" r="25" fill="none" stroke="#cc9b70" stroke-width="1" opacity=".68"/><circle cx="399" cy="80" r="18" fill="none" stroke="#cc9b70" opacity=".64"/><path d="M383 80h32M399 64v32" stroke="#cc9b70" opacity=".64"/></svg>'''


def choice(name, title, fourth, desc):
    slug = f"qt-{name}"
    marks = "".join(pin(45+i*60,68,p,slug,.78) for i,p in enumerate(SAMPLES+(fourth,)))
    boxes = "".join(f'<rect x="{17+i*60}" y="22" width="55" height="62" rx="3" fill="{("#f3d69a" if i==3 else "#e3cbb1")}"/>' for i in range(4))
    return f'''<figure class="qt-example" data-qt-choice="{name}">
<svg viewBox="0 0 267 105" role="img" aria-labelledby="{slug}-title" focusable="false"><title id="{slug}-title">{escape(title+"。"+desc)}</title>{inks(slug)}{boxes}{marks}<path d="M30 95h207" stroke="#9c623b" stroke-width="1.2" stroke-dasharray="3 4"/></svg>
<figcaption><strong>{title}</strong><span>{desc}</span></figcaption>
</figure>'''


CSS = """
.qt{max-width:1090px;margin:18px auto 54px;padding:0 clamp(12px,3vw,25px);color:#332520;line-height:1.76}
.qt :is(h1,h2,h3,p,figure,ul,ol){margin:0}.qt a{color:#633d26;text-underline-offset:4px}.qt a:focus-visible,.qt summary:focus-visible{outline:3px solid #ad7433;outline-offset:2px}
.qt-museum{background:#392a24;color:#fff0dc;padding:clamp(17px,4vw,43px);display:grid;grid-template-columns:minmax(0,.94fr) minmax(0,1.06fr);gap:20px;align-items:center;border-bottom:5px solid #b38358}
.qt-museum a{color:#f6cd88;display:inline-flex;align-items:center;min-height:44px}.qt-museum h1{font-family:Georgia,"Yu Mincho",serif;font-size:clamp(31px,5.5vw,56px);line-height:1.15;margin:2px 0 14px}
.qt-museum strong{display:block;font-size:clamp(17px,2.65vw,26px);line-height:1.43;margin-bottom:5px}.qt svg{display:block;width:100%;height:auto}.qt-museum figcaption{color:#e7ccb4;font-size:.77rem;text-align:center}
.qt-index{display:flex;flex-wrap:wrap;gap:2px 16px;padding:3px 6px;border-bottom:1px solid #bca790}.qt-index a:nth-child(n),.qt-source a{display:inline-flex;align-items:center;min-height:44px;min-width:44px}
.qt section{padding:clamp(17px,3vw,28px) clamp(13px,2.5vw,25px);margin-top:14px;background:#fff9ef;border:1px solid #cdb7a1;scroll-margin-top:108px}
.qt section h2{font-size:clamp(20px,3vw,28px);line-height:1.35;margin-bottom:7px;color:#4e3123}.qt-label{font-weight:750;letter-spacing:.12em;font-size:.73rem;color:#7b4d33}
.qt-handoff{list-style:none;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:12px 0!important}
.qt-handoff li{border-top:4px solid #a7724c;background:#f2e5d1;padding:12px}.qt-handoff b,.qt-example strong,.qt-example span{display:block}.qt-handoff b{font-size:1.03rem}
.qt-compare{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:13px 0}.qt-example{border:1px solid #c7ad92;background:#f7ead7;padding:12px}.qt-example figcaption{padding:4px 4px 0;color:#40291f}.qt-example strong{font-size:1.08rem}
.qt-calls{margin:8px 0 11px!important;padding-left:23px}.qt-calls li{padding:4px 0}.qt-callout{background:#f4e7d4;border-left:4px solid #9a6946;padding:10px 12px}
.qt details{border-top:1px solid #cdb7a1;margin-top:10px}.qt summary{cursor:pointer;min-height:44px;padding:9px 1px;font-weight:740}.qt-source{display:flex;flex-wrap:wrap;gap:0 12px}
@media(max-width:680px){.qt-museum,.qt-compare{grid-template-columns:minmax(0,1fr)}.qt-museum{gap:8px}.qt-museum svg{max-height:160px}.qt-handoff{gap:5px}.qt-handoff li{padding:8px;font-size:.84rem}}
@media(max-width:365px){.qt-index{gap:0 11px}.qt-index a{font-size:.87rem}}
"""


def render_quarto_rules(shell,u,asset):
    a=choice("shared","明るい色が共通。宣言できる",FINISH,"背の高さも形も違います。明るい色だけは4個で同じです。")
    b=choice("broken","4個並ぶだけでは勝てない",MISS,"右端が暗い色です。他の特徴も4個全部には共通しません。")
    return shell("クアルトの遊び方｜相手から受け取った駒で4つ並べる","駒を渡す役と置く役の違い、共通する4特徴、宣言を見逃したときの扱いを、木彫り風の静的なオリジナル図で解説。",f'''
<article class="qt" aria-labelledby="qt-title"><header class="qt-museum"><div>
<a href="{u('games/quarto/')}">クアルトの作品情報</a><h1 id="qt-title">クアルトの遊び方</h1><strong>その駒を渡すと、相手の四つ目になる？</strong>
<p>置く駒は自分では選べません。自分の列を作るだけでなく、相手に渡す駒に勝ち筋がないか考える2人戦です。</p>
</div><figure>{exhibit()}<figcaption>駒の特徴を表したオリジナルの模型図。実際の商品写真ではありません。</figcaption></figure></header>
<nav class="qt-index" aria-label="遊び方の目次"><a href="#qt-first">手番の流れ</a><a href="#qt-see">共通点を探す</a><a href="#qt-call">宣言と勝敗</a></nav>
<section id="qt-first"><p class="qt-label">01 / 手番の引き継ぎ</p><h2>初手は「置く」のではなく、渡す。</h2>
<p>4×4の盤を空にし、16種類の駒を盤の横へ。先手を決めます。</p>
<ol class="qt-handoff"><li><b>Aが渡す</b>最初は駒を1つ選んでBへ。</li><li><b>Bが置く</b>もらった駒だけを空きマスへ。</li><li><b>Bが渡す</b>勝ちでなければ未使用の駒から1つ選び、Aへ。以降は逆の役で繰り返します。</li></ol></section>
<section id="qt-see"><p class="qt-label">02 / 盤を見る</p><h2>4個すべてに共通する特徴を1つ見つける。</h2>
<p>色（明・暗）、高さ（高・低）、形（丸・四角）、上面（穴あり・穴なし）の4軸。縦・横・斜めのどれでも、一直線の4個すべてに少なくとも1つの共通点があれば成立します。</p>
<div class="qt-compare">{a}{b}</div><p class="qt-callout">次の駒を渡す前に、3個並んだ列を探します。3個とも明るい色なら、明るい駒を渡すだけで相手に勝ち筋を渡すことがあります。</p></section>
<section id="qt-call"><p class="qt-label">03 / 宣言の瞬間</p><h2>並べたら、渡す前に「クアルト！」</h2>
<ol class="qt-calls"><li>自分が成立させたら、その場で宣言して列を示すと勝ち。残り3個をどちらが置いたかは関係ありません。</li><li>気づかず次の駒を渡した場合、受け取った相手がその場で宣言し、列を示すと相手の勝ちです。</li><li>両方が見逃して手番が進んだら、その列では勝てません。全部の駒を置いて勝者がいなければ引き分けです。</li></ol>
<details><summary>最初は色だけで遊ぶ</summary><p>導入では使う特徴を色など1〜3軸に絞る方法があります。2×2の正方形を認めるのは上級ルールで、基本ルールには含めません。</p></details></section>
<section><h2>照合した資料と版</h2><p>ギガミックのクアルト標準版の説明書を参照。国内旧版資料と現行メーカー表示では対象年齢の表記が異なります。購入時は手にする版の表示をご確認ください。</p>
<div class="qt-source"><a href="{PUBLISHER}">ギガミックの作品情報</a><a href="{BOOK}">公式の多言語説明書</a><a href="{DISTRIBUTOR}">国内の旧版資料</a></div><p><a href="{u('games/quarto/')}">作品情報に戻る</a></p></section></article>''',PATH,extra=f'<meta name="robots" content="noindex, nofollow"><style>{CSS}</style>')
