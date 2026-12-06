"""Original editorial diagrams for the Japanese second-edition Hanabi guide."""
from math import cos, pi, sin

PATH = "guides/rules/hanabi/"
PUBLISHER = "https://hobbyjapan.games/hanabi/"
EDITION = "https://www.hobbyjapanstore.com/SHOP/4981932027180.html"
BASE_RULES = "https://www.cocktailgames.com/wp-content/uploads/2016/03/Hanabi_regles_BD.pdf"


def fireworks():
    """Draw our own festival poster, not the game's cards, logo, or box."""
    bursts = []
    for x,y,r,c,spokes,phase in [(295,92,69,"#ffd28e",31,.08),(159,172,42,"#fa957e",21,.3),
                                  (433,161,52,"#a4ddcf",25,.17),(368,216,27,"#cac5fc",17,.4)]:
        rays, stars = [], []
        for i in range(spokes):
            a=(i+phase)*2*pi/spokes
            inner=r*(.35+((i*13)%9)/40)
            outer=r*(.78+((i*7)%13)/58)
            rays.append(f"M{x+cos(a)*inner:.1f} {y+sin(a)*inner:.1f}Q{x+cos(a)*outer*.79:.1f} {y+sin(a)*outer*.77:.1f} {x+cos(a)*outer:.1f} {y+sin(a)*outer+2:.1f}")
            if i%2:
                stars.append(f'<circle cx="{x+cos(a)*(outer+8):.1f}" cy="{y+sin(a)*(outer+8)+3:.1f}" r="1.1"/>')
        bursts.append(f'<g fill="{c}" stroke="{c}"><path d="{"".join(rays)}" fill="none" stroke-width="1.5" stroke-linecap="round"/>{"".join(stars)}</g>')
    stars = "".join(f'<circle cx="{(29+i*73)%510}" cy="{(17+i*31)%236}" r="{.5+(i%3)*.2}"/>' for i in range(48))
    return f'''<svg class="hn-night" viewBox="0 0 510 310" role="img" aria-labelledby="hn-art-title hn-art-desc" xmlns="http://www.w3.org/2000/svg"><title id="hn-art-title">川面から見上げる花火</title><desc id="hn-art-desc">川の向こうにひらく金、朱、青緑、薄紫の光。仕組みを伝えるためのオリジナル絵で、商品画像ではありません。</desc>
<defs><linearGradient id="hn-sky" x2="0" y2="1"><stop stop-color="#141a37"/><stop offset="1" stop-color="#3a3158"/></linearGradient><linearGradient id="hn-river" x2="0" y2="1"><stop stop-color="#282945"/><stop offset="1" stop-color="#13192f"/></linearGradient><radialGradient id="hn-halo"><stop stop-color="#fbc68e" stop-opacity=".26"/><stop offset="1" stop-color="#e9a365" stop-opacity="0"/></radialGradient></defs>
<path d="M0 0h510v310H0z" fill="url(#hn-sky)"/><ellipse cx="295" cy="100" rx="113" ry="94" fill="url(#hn-halo)"/><g fill="#e8dbd4" opacity=".62">{stars}</g>{''.join(bursts)}
<path d="M0 244l67-22 41 10 49-17 54 22 58-22 67 7 51-20 52 19 71-14v103H0z" fill="#181e34"/><path d="M0 254h510v56H0z" fill="url(#hn-river)"/><path d="M15 265h67m14 14h42m-2 10h78m29-26h72m-54 8h27m-47 28h87m20-25h53m-34 12h87m-1-24h39" stroke="#c89e9f" stroke-width="1.2" opacity=".55"/>
<path d="M0 254h510M31 298h459" stroke="#e7b993" stroke-opacity=".4"/></svg>'''


CSS = """
.hn{max-width:1060px;margin:19px auto 60px;padding:0 clamp(9px,3vw,28px);color:#272137;line-height:1.68}
.hn *{box-sizing:border-box}.hn :is(h1,h2,h3,p,figure,ol){margin:0}.hn a{color:#633f66;text-underline-offset:.22em}.hn a:focus-visible{outline:3px solid #a85057;outline-offset:3px}
.hn-banner{background:#151a33;color:#fff0dc;display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);align-items:center;border-radius:6px 6px 22px 22px;overflow:hidden;border:1px solid #534764}
.hn-copy{padding:clamp(17px,4vw,43px)}.hn small{font-weight:750;letter-spacing:.065em}.hn-copy small{color:#f7c793}.hn h1{font-size:clamp(27px,5vw,58px);line-height:1.12;margin:9px 0 11px;letter-spacing:-.05em}.hn-meta{font-size:.85rem;margin-top:12px!important;color:#eee0d9}.hn-night{display:block;width:100%;height:auto;aspect-ratio:510/310}
.hn nav{display:flex;flex-wrap:wrap;gap:4px 12px;margin:10px 0 0;border-bottom:1px solid #bea7bf}.hn nav a,.hn footer a{display:inline-flex;align-items:center;min-height:44px;font-weight:700}
.hn section{padding:13px 0;margin:15px 0;scroll-margin-top:14px}.hn section>small{color:#704667}.hn h2{font-size:clamp(21px,4vw,37px);line-height:1.32;margin:5px 0 10px}
.hn-split{background:#ede8f2;border-top:3px solid #756795;margin:11px 0!important;padding:12px;border-radius:2px 2px 9px 9px}.hn-side strong{font-size:.9rem}.hn-side{display:grid;grid-template-columns:1fr 1fr;gap:10px}.hn-panel{min-width:0;background:#fff8f3;padding:9px;border-radius:6px}.hn-tiles{display:flex;gap:6px;flex-wrap:wrap;margin:7px 0}.hn-tiles b{display:grid;place-items:center;border-radius:50%;width:29px;height:29px;border:1px solid #6a496d;background:#eee8f8;color:#452951}.hn-tiles .marked{background:#f6c4ae;border:2px solid #7b4545;color:#633737}.hn-tiles .none{background:#373353;color:#fff}
.hn-no-wrap{white-space:nowrap}.hn-tiles b{white-space:nowrap;font-size:11px}.hn figcaption{font-size:.87rem;margin-top:9px}.hn-choices,.hn-end{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;margin:10px 0!important}.hn-choices li,.hn-end li{background:#f7ede4;border-left:3px solid #a57678;padding:10px 10px 12px;border-radius:2px 8px 8px 2px;min-width:0}.hn-choices li:nth-child(2){border-color:#658a80;background:#e6eeea}.hn-choices li:nth-child(3){border-color:#71658e;background:#ebe7f3}.hn-choices strong,.hn-end strong{display:block;margin-bottom:4px}
.hn-seq{display:flex;align-items:center;flex-wrap:wrap;gap:5px;margin:9px 0}.hn-seq b{border:1px solid #8b5d52;border-radius:50%;color:#603838;background:#fff3e8;width:36px;height:36px;display:grid;place-items:center}.hn-seq b:nth-of-type(3){background:#643b54;color:#fff2df}
.hn-score{margin:16px 0 0!important;background:#1a1a34;color:#fff0db;border-top:2px solid #ac805e;border-radius:5px 5px 13px 13px;padding:clamp(10px,2.8vw,24px)}
.hn-score h3{font-size:clamp(17px,3vw,23px);line-height:1.3;letter-spacing:.015em}
.hn-score ol{list-style:none;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(4px,1.4vw,12px);margin-top:12px}
.hn-score li{--spark:#ffc0a4;min-width:0;display:grid;justify-items:center;gap:2px;padding:5px 0;background:#27243f;border-radius:4px}
.hn-score .blue{--spark:#b5d9fb}.hn-score .green{--spark:#a9e4bc}.hn-score .yellow{--spark:#ffe19a}.hn-score .white{--spark:#f8eddb}
.hn-stack{display:flex;flex-direction:column-reverse;gap:2px;width:100%;max-width:42px;padding:0 3px}
.hn-stack span{display:grid;place-items:center;min-height:21px;border:1px solid #71647b;border-radius:3px;font:700 13px/1 system-ui}
.hn-stack .dark{color:#b7a8c3;background:#221e35;border-style:dashed}.hn-stack .lit{color:var(--spark);border-color:var(--spark)}
.hn-stack .tip{background:var(--spark);color:#29223a;border-color:var(--spark);font-weight:900}
.hn-score b{margin-top:3px;color:var(--spark)}.hn-score .hn-points{color:#fff7e9;font-size:19px;font-weight:850;font-variant-numeric:tabular-nums}
.hn-score figcaption{display:grid;gap:4px;color:#eee0da}.hn-score-math{color:#fff0d2;font-weight:750;font-size:clamp(14px,3vw,19px)}
.hn footer{border-top:1px solid #bda4b7;padding-top:12px;font-size:.87rem}.hn footer a{margin-right:13px}
@media(max-width:630px){.hn-banner{grid-template-columns:1fr}.hn-copy{padding-bottom:10px}.hn-night{max-height:180px}.hn-choices,.hn-end{grid-template-columns:1fr}.hn nav{gap:0 13px}.hn-panel{padding:7px}.hn-tiles{gap:4px}.hn-tiles b{width:25px;height:25px}}
"""


def score_example():
    # Editorial example, not a card reproduction or a recreation of the manual's example.
    rows = [("赤", 3, "red"), ("青", 0, "blue"), ("緑", 2, "green"),
            ("黄", 4, "yellow"), ("白", 1, "white")]
    cols = []
    for label, points, ink in rows:
        steps = "".join(f'<span class="{"tip" if n == points else "lit" if n < points else "dark"}">{n if n <= points else "·"}</span>'
                        for n in range(1, 6))
        cols.append(f'<li class="{ink}" aria-label="{label}は{points}点">'
                    f'<span class="hn-stack" aria-hidden="true">{steps}</span>'
                    f'<b>{label}</b><strong class="hn-points">{points}</strong></li>')
    total = sum(points for _, points, _ in rows)
    formula = " ＋ ".join(str(points) for _, points, _ in rows)
    return f'''<figure class="hn-score" aria-labelledby="hn-score-title">
<h3 id="hn-score-title">得点の例：5色の打ち上げ記録</h3>
<ol aria-label="色ごとの得点">{''.join(cols)}</ol>
<figcaption><span class="hn-score-math">{formula} ＝ <strong>{total}点</strong></span>
<span>いちばん上の札だけを数えます。赤は1＋2＋3ではなく3点。点線は未完成の段。青は空なので0点です。</span></figcaption>
</figure>'''

def render_hanabi_rules(shell,u,asset):
    return shell("花火/HANABI 第二版の遊び方｜見えない手札とヒントを図解",
        "花火/HANABIの準備、ヒント・捨てる・出すの違いと終了条件を、花火大会のオリジナル図解で整理。",
        f'''<article class="hn"><header class="hn-banner"><div class="hn-copy"><small>夜空をそろえる / 日本語第二版</small>
<h1>花火の遊び方</h1><p>仲間の札は見える。自分の札だけ見えない。限られたヒントで、5色をそれぞれ<strong class="hn-no-wrap">1から5まで</strong>つなげます。</p><p class="hn-meta">2〜5人・約30分・10歳以上</p></div>{fireworks()}</header>
<nav aria-label="このページの目次"><a href="#hn-prepare">準備</a><a href="#hn-turn">手番</a><a href="#hn-clue">ヒントの例</a><a href="#hn-win">終了と得点</a></nav>
<section id="hn-prepare"><small>01 / 準備</small><h2>札の表は、仲間に向ける</h2><p>2〜3人なら1人5枚、4〜5人なら1人4枚。受け取った札を自分で見ず、数字と色が仲間に見える向きに持ちます。残りは伏せて山札にし、ヒントを出すためのトークン8枚を用意します。</p></section>
<section id="hn-turn"><small>02 / 1回の手番</small><h2>伝えるか、捨てるか、出すか</h2><ol class="hn-choices"><li><strong>ヒントを出す</strong>トークンを1枚消費し、一人に「1色」か「1つの数字」を伝えます。</li><li><strong>1枚捨てる</strong>手札1枚を表向きに捨てて、使ったトークンを1枚戻します。8枚すべて使える状態ではこの行動を選べません。</li><li><strong>1枚出す</strong>同じ色の次の数字なら場に置けます。順番が合わなければ捨て札になり、失敗が1回増えます。</li></ol><p>捨てるか出したときだけ、山札があれば補充します。引いた札も自分で表を見ません。同じ色の5を出して一列完成したときは、使ったヒントがあれば1枚戻せます。</p></section>
<section id="hn-clue"><small>03 / 一つのヒント</small><h2>赤は2枚。両方を指す</h2>
<figure class="hn-split"><div class="hn-side"><div class="hn-panel"><strong>伝える仲間から</strong><div class="hn-tiles" aria-label="左から赤1、青2、赤3、緑2"><b class="marked">赤1</b><b>青2</b><b class="marked">赤3</b><b>緑2</b></div></div><div class="hn-panel"><strong>手札の持ち主から</strong><div class="hn-tiles" aria-label="数字は不明。1枚目と3枚目の色だけ赤と聞いた"><b class="marked">赤</b><b class="none">？</b><b class="marked">赤</b><b class="none">？</b></div></div></div>
<figcaption>この例では1枚目と3枚目を指します。「赤の3」や「これを出して」のように、指定した色や数字以外を足しません。丸印は説明用の図で、実際の商品ではありません。</figcaption></figure>
<p>赤の場が2まで進んでいれば、次に置ける赤は3。赤を教えてもらうだけでは、自分のどの赤が3かまではわかりません。</p><div class="hn-seq" aria-label="赤の1と2に、赤の3を続ける"><b>赤1</b><span>→</span><b>赤2</b><span>→</span><b>赤3</b></div></section>
<section id="hn-win"><small>04 / 終了</small><h2>上に見えている数字を合計する</h2><ol class="hn-end"><li><strong>全5色が完成</strong>すぐ終了。5点×5色で25点。</li><li><strong>3回目の失敗</strong>その場で終了し、チームは失敗。</li><li><strong>山札の最後を引く</strong>引いた人を含め、各自あと1手ずつ。列の一番上の数字を足します。空の列は0点です。</li></ol>{score_example()}</section>
<footer><p>日本語第二版（JAN 4981932027180）を対象に、共通の基本ルールを整理しました。使用する内容物と開始時の手順は、同梱ルールシートを優先してください。</p><a href="{u('games/hanabi/')}">花火の作品情報</a><a href="{PUBLISHER}">ホビージャパンの版案内</a><a href="{EDITION}">第二版の製品番号</a><a href="{BASE_RULES}">版元の基本ルール（仏語・旧版）</a></footer></article>''',
        PATH, extra=f"<style>{CSS}</style>")
