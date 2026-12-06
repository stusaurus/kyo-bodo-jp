"""Original, non-interactive rules explanation for standard Japanese 6 nimmt!."""

PATH = "guides/rules/6nimmt/"
MOBIUS = "https://www.mobius-games.co.jp/Amigo/6nimmt.htm"
AMIGO = "https://blog.amigo-spiele.de/content/ap/rule/04910-GB-AmigoRule.pdf"
FIELD = ((13, 19, 26, 37), (12, 31), (57,), (80,))


def heads(number):
    if number == 55:
        return 7
    if number % 11 == 0:
        return 5
    if number % 10 == 0:
        return 3
    if number % 5 == 0:
        return 2
    return 1


def row_for(rows, number):
    return max((i for i, row in enumerate(rows) if row[-1] < number),
               key=lambda index: rows[index][-1], default=None)


def strip(numbers, highlight=None, removed=False):
    attrs = ' data-swept="yes"' if removed else ""
    return f'<span class="sn-strip"{attrs}>' + "".join(
        f'<span class="sn-post{" sn-new" if number == highlight else ""}">{number:02}</span>'
        for number in numbers
    ) + "</span>"


ART = """<svg class="sn-field-art" viewBox="0 0 370 228" aria-hidden="true" focusable="false">
<defs><pattern id="sn-paper-hatch" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 7 7 0" stroke="#f6c989" stroke-width=".5" opacity=".24"/></pattern></defs>
<circle cx="238" cy="96" r="82" fill="#e29062" opacity=".17"/><circle cx="238" cy="96" r="58" fill="none" stroke="#eab480" opacity=".38"/>
<path d="M0 155 53 146l43 18 67-12 64 12 62-23 81 18v69H0Z" fill="#963e33"/>
<path d="M0 180 65 167l109 17 61-13 62 19 73-12v50H0Z" fill="url(#sn-paper-hatch)"/>
<g fill="none" stroke="#f4c487" stroke-width="2" opacity=".86">
<path d="M0 199 111 173l113 24 146-29M0 213l111-26 113 24 146-29M26 188v24m32-33v26m53-42v29m34-22v28m42-20v30m37-22v30m39-35v26m33-32v24m39-35v26"/>
</g>
<g fill="#f5ca8a" stroke="#3b2524" stroke-width="3" stroke-linejoin="round">
<path d="M185 84c-22-4-40-21-54-45-1 29 11 47 31 56-21 0-32 5-38 12l31 13 19-7 9 37 19 16 36-1 18-17 8-36 17 6 33-15c-9-6-19-10-41-10 24-13 34-29 35-55-15 24-31 40-53 46-22-8-48-8-70 0Z"/>
<path d="M188 137q32-14 64 0l-13 27h-36Z" fill="#bd684c"/>
</g>
<path d="M180 113l14 5m48 0 14-5m-50 35 7 2m16 0 7-2" stroke="#3b2524" stroke-width="4" stroke-linecap="round"/>
<path d="M54 50h44m-29 9h29m225 72h35m-25 8h25" stroke="#ebb57c" stroke-width="2" opacity=".7"/>
</svg>"""

CSS = """
.sn-guide{--sn-ink:#322925;--sn-red:#8a382c;--sn-cream:#fff9ec;max-width:1110px;margin:24px auto 62px;padding:0 clamp(12px,3.4vw,28px);color:var(--sn-ink);line-height:1.7}
.sn-guide *{box-sizing:border-box}.sn-guide :is(h1,h2,h3,p,figure,ol,ul){margin:0}
.sn-guide a{color:#733b31;text-underline-offset:.18em}.sn-guide a:focus-visible{outline:3px solid #ab4a32;outline-offset:3px}
.sn-mast{display:grid;grid-template-columns:1.1fr .9fr;align-items:center;overflow:hidden;border-radius:4px;background:#472a29;color:#fff2d8;border-bottom:6px solid #be6950}
.sn-mast-copy{padding:clamp(16px,4vw,45px)}.sn-mast svg{width:100%;height:auto;display:block}
.sn-mast h1{font-size:clamp(29px,6vw,66px);line-height:1.1;margin:.14em 0 .28em}.sn-mast p{max-width:29ch;font-weight:700;color:#ffe2b8}
.sn-label{display:block;color:#79382e;letter-spacing:.12em;font-size:.78rem;font-weight:850}.sn-mast .sn-label{color:#f3bb7e}
.sn-guide .sn-toc{display:flex;flex-wrap:wrap;gap:1px 16px;border-bottom:1px solid #c5a697;padding:4px 0}.sn-guide .sn-toc a{display:inline-flex;min-height:44px;align-items:center;font-size:.89rem;font-weight:750}
.sn-section{margin:26px 0 0;scroll-margin-top:22px}.sn-guide h2{font-size:clamp(22px,3.2vw,38px);line-height:1.32;margin:.16em 0 .47em}.sn-guide ol{padding-left:1.22em}.sn-guide li+li{margin-top:.35em}
.sn-basics{display:grid;grid-template-columns:1fr 1fr;gap:14px}.sn-basics section{padding:14px;background:#fbf3e5;border-top:2px solid #a9745b}
.sn-example{border:1px solid #c8a392;background:#fcf4e6;padding:clamp(11px,2.6vw,24px)}.sn-guide .sn-note{font-size:.85rem;color:#5d4b42;margin-top:7px}
.sn-field{margin-top:13px;background:#fffdf4;border-top:3px solid #815341;padding:10px}.sn-field h3{font-size:1rem}.sn-field-row{display:flex;gap:.6em;align-items:center;padding:5px 0;border-bottom:1px solid #e5d5c5}
.sn-field-row>span:first-child{min-width:4em;font-size:.83rem;font-weight:750}.sn-strip{display:inline-flex;flex-wrap:nowrap;gap:3px;vertical-align:middle}
.sn-post{display:inline-grid;place-items:center;min-width:26px;height:28px;padding:0 3px;border:1px solid #b18c75;border-radius:3px;background:#fff8e5;color:#403226;font:800 .87rem/1 ui-monospace,monospace;font-variant-numeric:tabular-nums}
.sn-new{background:#84382c;color:#fff6e5;border-color:#84382c}.sn-strip[data-swept] .sn-post{background:#f3d6c7;border-style:dashed}
.sn-branches{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:12px}.sn-branch{padding:12px;background:#fffdf4;border-top:3px solid #9a5541;min-width:0}.sn-branch h3{font-size:1rem;line-height:1.32;margin-bottom:.5em}.sn-branch p+p{margin-top:.6em}
#sn-sixth{scroll-margin-top:95px}
.sn-ledger{display:grid;gap:5px;margin:9px 0 0;padding:0;list-style:none}
.sn-ledger li{display:grid;grid-template-columns:1.45rem 1fr;gap:3px 7px;padding:7px 8px 8px;border:1px solid #dcc3a7;background:#fff8ea;margin:0}
.sn-ledger li+li{margin-top:0}
.sn-ledger .sn-count{display:grid;place-items:center;align-self:start;width:1.4rem;height:1.4rem;border-radius:50%;background:#62392d;color:#fff8e8;font-weight:800;font-size:.77rem}
.sn-ledger strong,.sn-ledger small{display:block;line-height:1.42}.sn-ledger small{margin:.16rem 0 .28rem;color:#514537}
.sn-ledger .sn-strip{display:flex;flex-wrap:wrap;gap:2px}.sn-ledger .sn-post{min-width:23px;height:25px;padding:0 2px}
.sn-guide .sn-ledger{padding-left:0}
.sn-footer{margin-top:24px;padding-top:10px;border-top:1px solid #cfac9a}.sn-footer p+p{margin-top:.4em;font-size:.9rem}
@media(max-width:720px){.sn-branches{grid-template-columns:1fr}.sn-basics{grid-template-columns:1fr;gap:0}}
@media(max-width:510px){.sn-mast{grid-template-columns:1fr}.sn-mast svg{height:131px}}
"""


def render_six_nimmt_rules(shell, u, asset):
    with_46 = (FIELD[0] + (46,), *FIELD[1:])
    assert row_for(FIELD, 46) == row_for(FIELD, 48) == row_for(with_46, 48) == 0
    assert row_for(FIELD, 7) is None
    cost = sum(map(heads, with_46[0]))
    cheapest = sum(map(heads, FIELD[2]))
    field = "".join(
        f'<div class="sn-field-row"><span>{name}列・{len(row)}枚</span>{strip(row)}</div>'
        for name, row in zip("ABCD", FIELD)
    )
    content = f"""
<article class="sn-guide" aria-labelledby="sn-title">
<header class="sn-mast"><div class="sn-mast-copy">
<span class="sn-label">4つの列・6枚目の引き取り / 通常版</span><h1 id="sn-title">ニムトの遊び方</h1>
<p>2〜10人・8歳以上・国内案内 約30分</p><p>自分では5枚目のつもり。誰かが先に1枚置くと、同じカードが失点になる。</p>
</div>{ART}</header>
<nav class="sn-toc" aria-label="このガイドの目次"><a href="#sn-setup">準備</a><a href="#sn-turn">置き方</a><a href="#sn-example">3つの図解</a><a href="#sn-end">失点と勝敗</a></nav>
<div class="sn-basics">
<section id="sn-setup" class="sn-section"><span class="sn-label">01 / SETUP</span><h2>手札10枚、場は4列</h2>
<p>1〜104のカードを混ぜて、1人に10枚ずつ配ります。残りから4枚を表にし、各1枚を4つの列の先頭に。余ったカードはこのラウンドでは使いません。</p></section>
<section id="sn-turn" class="sn-section"><span class="sn-label">02 / REVEAL</span><h2>同時に公開、小さい順に置く</h2>
<ol><li>全員が手札1枚を伏せて選び、そろったら同時に公開します。</li><li>出た数字の小さい順に、1人ずつ処理。置く先は、自分の数字より小さい列末尾のうち、いちばん近い数字の右です。</li><li>先に置かれたカードで、列の末尾や枚数が変わります。</li></ol></section>
</div>
<section id="sn-example" class="sn-example sn-section"><span class="sn-label">03 / WORKED EXAMPLE</span><h2>48を出す。5枚目とは限らない</h2>
<p>下の同じ場から、別々の3パターンを比べます。数字の札と放牧柵は説明用のオリジナル図で、実際のカードではありません。</p>
<div class="sn-field"><h3>この手を公開する前の場</h3>{field}</div>
<div class="sn-branches">
<section class="sn-branch"><h3>① 48がそのまま置ける</h3>
<p>先にA列を変える札がなければ、48より小さい末尾は37と31。近いのは37なので、A列の5枚目に置きます。</p>
<p><strong>失点なし</strong>　{strip(FIELD[0] + (48,),48)}</p></section>
<section id="sn-sixth" class="sn-branch"><h3>② 相手の46が先に入る</h3>
<p>自分の48は、次に置くと6枚目。出した順ではなく、公開した数字の順で処理するので避けられません。</p>
<ol class="sn-ledger" aria-label="46と48を小さい順に置いた結果">
<li><span class="sn-count" aria-hidden="true">1</span><div><strong>相手の46が5枚目</strong><small>A列の末尾は37から46に。</small>{strip(with_46[0],46)}</div></li>
<li><span class="sn-count" aria-hidden="true">2</span><div><strong>48を出した人が最初の5枚を引き取る</strong><small>牛は合計{cost}頭。失点{cost}。</small>{strip(with_46[0],removed=True)}</div></li>
<li><span class="sn-count" aria-hidden="true">3</span><div><strong>48だけがA列に残る</strong><small>この列の先頭になり、失点には数えません。</small>{strip((48,),48)}</div></li>
</ol></section>
<section class="sn-branch"><h3>③ 代わりに7を出す</h3>
<p>この場では7より小さい末尾がありません。このときだけ、自分で4列から1列を選んで、現在あるカードを全部引き取ります。</p>
<p>たとえば牛が1頭だけのC列（57）を選べば、<strong>失点{cheapest}</strong>。7が新しいC列の先頭です。　{strip((7,),7)}</p></section>
</div>
<p class="sn-note">引き取った札は失点用に手元へ。手札には戻しません。6枚目のときは列を選べず、引き取るのは追加前の5枚です。</p>
</section>
<section id="sn-end" class="sn-section"><span class="sn-label">04 / SCORE</span><h2>牛1頭で失点1。少ない人が勝ち</h2>
<p>10枚を出し切ったら、引き取った札に描かれた牛の頭を数えます。カードの数字そのものは得点ではありません。</p>
<p>基本ルールはラウンドを重ね、ラウンド終了時に誰かの累計失点が66以上なら終了。累計失点が最少の人が勝ちで、同点なら勝利を分け合います。</p>
</section>
<div class="sn-footer"><p><a href="{u('games/6nimmt/')}">ニムトの商品情報に戻る</a></p>
<p>確認資料：<a href="{MOBIUS}">国内版元メビウスゲームズのニムト紹介</a> ／ <a href="{AMIGO}">AMIGOの通常版公式ルール（英語・PDF）</a>。記念版や特別ルールは対象外です。</p></div>
</article>
"""
    return shell(
        "ニムトの遊び方｜置き方・6枚目・失点を図解",
        "ニムト通常版の遊び方。準備、数字順の配置、6枚目と小さすぎるカードの処理、失点をオリジナル図で解説。",
        content, PATH, extra=f"<style>{CSS}</style>",
    )
