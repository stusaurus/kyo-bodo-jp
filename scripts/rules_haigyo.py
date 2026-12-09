"""Original static examples for the Möbius Japanese edition."""
from collections import Counter

PATH = "guides/rules/haigyo/"
MOEBIUS = "https://www.mobius-games.co.jp/mobiusgames/Hagetaka.html"
SHEET = "https://studiogiochi.com/files/studiogiochi.com/giochi/237/Hagetata%20-%20Japanese%20rules.pdf"


def sole_number(numbers, value):
    """Editorial validation of the worked figures, not an interactive game."""
    if value == 0:
        raise ValueError("未確認：公開日本語ルールに合計0を決める記述なし")
    counts = Counter(numbers)
    unique = [number for number, count in counts.items() if count == 1]
    if not unique:
        return None
    return (max if value > 0 else min)(unique)


def row(numbers, value):
    winner = sole_number(numbers, value)
    counts = Counter(numbers)
    return '<ol class="hg-number-line">' + ''.join(
        f'<li class="{"hg-tie" if counts[number] > 1 else "hg-hit" if number == winner else "hg-other"}"><span>{chr(65+i)}さん</span><b>{number}</b>'
        f'<small>{"同じ数で除外" if counts[number]>1 else "この人が取る" if number==winner else "今回は取らない"}</small></li>'
        for i, number in enumerate(numbers)
    ) + '</ol>'


def render_haigyo_rules(shell, u, asset):
    return shell("ハゲタカのえじきの遊び方｜バッティングと持ち越し",
        "ハゲタカのえじき日本語版。全員が同時に1枚を公開し、重なった数字を除外。正負で取り手が変わる一手を図で紹介。",
        f'''<style>
.hg-guide{{--hg-paper:#f8ead7;--hg-text:#332532;--hg-ember:#8e4123;--hg-mute:#644154;max-width:65rem;margin:auto;color:var(--hg-text);background:var(--hg-paper);border:1px solid #dec2a1;border-radius:1.35rem;overflow:hidden}}
.hg-mast{{position:relative;color:#fff1da;background:#502f42;padding:clamp(1rem,4vw,2.5rem) clamp(.95rem,5vw,3.4rem) 0}}
.hg-trail a,.hg-links a{{color:inherit;text-decoration:underline;text-underline-offset:4px}}
.hg-mast h1{{font-size:clamp(1.95rem,5.9vw,4rem);line-height:1.12;color:#fff1da;margin:.4rem 0;max-width:17ch}}
.hg-meta{{font-size:.86rem;color:#ffe1ba;font-weight:750}}.hg-kicker{{font-size:.78rem;letter-spacing:.095em;text-transform:uppercase;font-weight:750;color:var(--hg-ember);margin-bottom:.25rem}}
.hg-mast .hg-kicker{{color:#ffc78f}}.hg-lead{{font-weight:700;max-width:36ch;font-size:clamp(1.05rem,2.5vw,1.5rem)}}
.hg-cover{{display:block;width:100%;height:auto;margin:.8rem 0 0;border-radius:12px 12px 0 0}}
.hg-toc{{display:flex;flex-wrap:wrap;gap:.25rem .75rem;padding:.3rem clamp(.95rem,4vw,2.5rem);background:#f1dbc1;border-bottom:1px solid #dec2a1}}
.hg-toc a,.hg-links a{{display:inline-flex;align-items:center;min-height:44px;font-weight:700;color:#64312b;text-decoration:underline;text-underline-offset:4px}}
.hg-body{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(.65rem,2vw,1.5rem);padding:clamp(.85rem,4vw,2.5rem)}}
.hg-body section,.hg-body footer{{min-width:0;scroll-margin-top:110px;background:#fffbf5;border:1px solid #e3cdb1;border-radius:.95rem;padding:clamp(.85rem,2.6vw,1.6rem)}}
.hg-body h2,.hg-body h3{{line-height:1.3;color:#512e44;margin:.4rem 0 .64rem}}.hg-body p:not(.hg-kicker),.hg-body ul,.hg-body ol{{line-height:1.65}}
.hg-wide{{grid-column:1/-1}}.hg-compare{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}}
.hg-compare figure{{margin:0;min-width:0;border:1px solid #e3cdb1;padding:.65rem;border-radius:.65rem;background:#fbefdf}}
.hg-score{{color:#814527;font-weight:800;font-size:1.17rem}}
.hg-number-line{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.2rem;padding:0;list-style:none}}
.hg-number-line li{{display:grid;justify-items:center;text-align:center;line-height:1.24;padding:.38rem .08rem;min-width:0;background:#fffaf2;border:1px solid #d1b7ad;border-radius:7px}}
.hg-number-line li span,.hg-number-line li small{{font-size:.72rem;overflow-wrap:anywhere}}
.hg-number-line b{{font-size:1.35rem;font-variant-numeric:tabular-nums}}
.hg-number-line .hg-tie b{{text-decoration:line-through 2px}}.hg-number-line .hg-hit{{background:#f2d4a9;border:2px solid #874026}}
.hg-footnote{{color:#654354;font-size:.9rem}}.hg-links{{display:flex;gap:0 1.2rem;flex-wrap:wrap}}
@media(max-width:740px){{.hg-body,.hg-compare{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<article class="hg-guide" aria-labelledby="hg-title">
<header class="hg-mast"><p class="hg-trail"><a href="{u('games/haigyo/')}">ハゲタカのえじきの作品情報</a> ／ 遊び方</p>
<p class="hg-kicker">夕暮れの手札 / メビウスゲームズ日本語版</p>
<h1 id="hg-title">ハゲタカのえじきの遊び方</h1>
<p class="hg-lead">最大の札を出した。でも、同じ数がもう一枚。</p><p class="hg-meta">2〜6人 ・ 約20分 ・ 8歳以上</p>
<img class="hg-cover" src="{asset('rules/hagetaka-dusk-ridge.webp')}" width="1120" height="408" decoding="async" alt="地平線へ傾く日と、尾根を横切る二羽の影。製品やカードの絵ではありません。">
</header>
<nav class="hg-toc" aria-label="このページの目次"><a href="#hg-setup">準備</a><a href="#hg-turn">1回の流れ</a><a href="#hg-collision">重なったとき</a><a href="#hg-carry">持ち越し</a><a href="#hg-end">勝敗</a></nav>
<div class="hg-body">
<section id="hg-setup"><p class="hg-kicker">01 / 山をつくる</p><h2>数字札は一人に一色</h2><p>全員が同じ種類の数字、1〜15を1枚ずつ持ちます。使わない色の札は箱へ。点数を示すハゲタカカードは15枚（＋1〜＋10と−1〜−5）。混ぜて場の中央に伏せます。</p></section>
<section id="hg-turn"><p class="hg-kicker">02 / 伏せて、同時に返す</p><h2>先に見るのは場の点数だけ</h2><ol><li>点数札を1枚めくります。</li><li>全員が手札から1枚選び、伏せて出します。そろったら一斉に表へ。</li><li>点数札を受け取る人を決めます。出した数字札は裏返して自分の前に置き、手札に戻しません。</li></ol></section>
<section class="hg-wide" id="hg-collision"><p class="hg-kicker">03 / 一手を見比べる</p><h2>同じ数字を外す。残りの上下を見る。</h2>
<div class="hg-compare">
<figure><p class="hg-score">場が ＋8 点</p>{row((13,13,9,4),8)}<figcaption>13が2枚とも候補から外れる。残りのうち、単独で最も大きい9を出したCさんが＋8点を受け取ります。</figcaption></figure>
<figure><p class="hg-score">場が −4 点</p>{row((2,2,6,10),-4)}<figcaption>2が2枚とも候補から外れる。残りのうち、単独で最も小さい6を出したCさんが−4点を引き取ります。</figcaption></figure>
</div><p class="hg-footnote">別々の場面を比べた模式図です。重なって除外された数字札も、出した時点で使用済みです。</p></section>
<section id="hg-carry"><p class="hg-kicker">04 / 誰も取れなかったら</p><h2>場に残し、次の点数札と合わせる</h2><p>たとえば＋8点を誰も取れず、次に−3点が出たら、合わせて＋5点。次の公開で重なった数字を除き、残った最大の数字を出した人が2枚を受け取ります。合計が負なら、残った最小の数字を見る。</p><p class="hg-footnote">合計がちょうど0の扱いは、参照した公開の日本語説明書には明記がありません。手元の説明書を確認し、記載がなければ遊ぶ前に卓でそろえてください。</p></section>
<section id="hg-end"><p class="hg-kicker">05 / 最後の点数</p><h2>取った点数の合計が高い人の勝ち</h2><p>15枚の点数札がなくなったら終了。最後に誰も取れない札は誰の得点にもなりません。例えば＋8、＋5、−4を取った人の合計は9点。出した数字札は得点に入りません。</p><p>＋点には勝ちに行くか温存するか、−点には安全のために強い札を切るか。残る手札が少なくなるほど、同じ数字を出しそうな相手を読む意味が出ます。</p></section>
<footer class="hg-wide"><p class="hg-kicker">版と出典</p><p>人数は国内出版社の製品情報を採用。準備、終了、持ち越しは日本語ルールで確認。挿絵・局面図は独自制作で、公式カードや商品画像ではありません。</p>
<div class="hg-links"><a href="{MOEBIUS}">メビウスゲームズの製品情報</a><a href="{SHEET}">日本語ルールPDF</a><a href="{u('games/haigyo/')}">ハゲタカのえじきの作品情報へ</a></div></footer>
</div></article>''', PATH)
