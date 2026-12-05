"""Static, independently illustrated guide to Mattel Japan's basic BJV44 edition."""
PATH = "guides/rules/blokus/"
PUBLISHER = "https://mattel.co.jp/toys/mattel_games/mattel_games-11132/"
RULEBOOK = "https://mattel.co.jp/wp-content/uploads/2022/07/blokus.pdf"
CATALOG = "https://mattel.co.jp/wp-content/uploads/2025/01/25spring_UNOGAME.pdf#page=5"
OLD = ((1,1),(2,1),(2,2))
# Independent schematic examples, not a photographed or reproduced game set.
CASES = (
    ("corner","置ける：同じ色の角","角だけが接します。同じ色のピースとは、どの辺も接していません。",((3,3),(4,3),(4,4)),"purple",(3,3)),
    ("own-edge","置けない：同じ色の辺","横に並んで辺が接しています。別の角が接していても、この配置はできません。",((3,2),(4,2),(4,3)),"purple",(3,2.5)),
    ("other-edge","置ける：違う色の辺","紫は自分の紫と角で接し、黄とは辺で接しています。違う色の辺は問題ありません。",((3,3),(4,3),(4,4)),"purple",(4.5,3)),
)
def puzzle_shape(cells, unit=28, fill="#574c8b"):
    return "".join(f'<rect x="{x*unit+.3}" y="{y*unit+.3}" width="{unit-.6}" height="{unit-.6}" rx=".7" fill="{fill}" stroke="#383645" stroke-width="1.2"/>' for x,y in cells)

def plot(case):
    key,title,desc,cells,color,spot=case
    xx,yy=(i*28 for i in spot)
    cells2=((3,2),(4,2),(4,1)) if key=="other-edge" else ()
    return f'''<li data-bk-case="{key}"><div><h3>{title}</h3><p>{desc}</p></div>
<svg viewBox="0 0 140 140" role="img" aria-labelledby="bk-{key}-art" focusable="false"><title id="bk-{key}-art">{title}。{desc}</title>
<path d="M0 0h140v140H0Z" fill="#f5e9d7"/><path d="M28 0v140M56 0v140M84 0v140M112 0v140M0 28h140M0 56h140M0 84h140M0 112h140" stroke="#b9a990" stroke-width=".8"/>
{puzzle_shape(OLD,fill="#574c8b")}{puzzle_shape(cells2,fill="#c68a30")}{puzzle_shape(cells,fill="#8474af")}
<circle cx="{xx}" cy="{yy}" r="6.8" stroke="#253943" stroke-width="2.4" fill="#fff1bf"/></svg></li>'''
HERO = '''<svg class="bk-paper-art" viewBox="0 0 440 262" role="img" aria-labelledby="bk-art-label" focusable="false">
<title id="bk-art-label">色紙のかけらを升目の上で斜めにつないだ、配置の概念図。</title>
<defs><pattern id="bk-ink" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M34 0H0v34" fill="none" stroke="#786d86" stroke-width="1"/></pattern>
<linearGradient id="bk-indigo" y2="1"><stop stop-color="#46365e"/><stop offset="1" stop-color="#251f39"/></linearGradient>
<linearGradient id="bk-sun" y2="1"><stop stop-color="#f2ac63"/><stop offset="1" stop-color="#bd7c41"/></linearGradient></defs>
<path d="M17 12h406v238H17z" fill="url(#bk-indigo)" stroke="#8b7f9a" stroke-width="2"/>
<path d="M17 12h406v238H17z" fill="url(#bk-ink)" opacity=".66"/>
<path d="M55 47h98v34H88v32H55Z" fill="#251e32" stroke="#251e32" stroke-width="8" opacity=".6"/>
<path d="M51 43h98v34H84v32H51Z" fill="#baa8cc"/><path d="M51 43h98v34M84 43v34h-33m33 0v32" fill="none" stroke="#f3d6d9" stroke-opacity=".65"/>
<path d="M152 80h68v65h-34v-33h-34Z" fill="#4e3d71" stroke="#a789c1" stroke-width="2"/>
<path d="M220 145h33v33h67v34h-100Z" fill="url(#bk-sun)" stroke="#f0cf83" stroke-width="2"/>
<path d="M254 178v34m34-34v34m-68-34h34" stroke="#eac372" opacity=".75"/>
<path d="M320 145h66v33h-66Z" fill="#5eb187" stroke="#99cdb5"/>
<path d="M222 145q49-25 105 16" fill="none" stroke="#f3d5a7" stroke-width="1.4" stroke-dasharray="5 6"/>
<circle cx="151" cy="79" r="5.4" fill="#fff7d2"/><circle cx="220" cy="145" r="5.4" fill="#fff7d2"/>
<g fill="#f5b779" opacity=".74"><circle cx="321" cy="53" r="2"/><circle cx="349" cy="76" r="1.6"/><circle cx="371" cy="47" r="1.4"/><circle cx="127" cy="171" r="1.7"/><circle cx="65" cy="172" r="1.9"/><circle cx="84" cy="211" r="1.8"/></g></svg>'''
CSS = '''
.bk{max-width:1080px;margin:15px auto 54px;padding:0 clamp(12px,3vw,26px);color:#282335;line-height:1.65}
.bk *{box-sizing:border-box}.bk :is(p,figure,h1,h2,h3,ul,ol){margin:0}
.bk a{color:#4a3972;text-underline-offset:4px}.bk a:focus-visible,.bk summary:focus-visible{outline:3px solid #97602a;outline-offset:2px}
.bk-cover{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);gap:18px;align-items:center;padding:clamp(16px,3.5vw,39px);border:2px solid #4b405b;background:#28223a;color:#fff0da;border-radius:0 21px 0 21px}
.bk-cover h1{font-size:clamp(27px,5vw,56px);letter-spacing:-.04em;line-height:1.15;margin:8px 0 12px}.bk-cover h1 span{font-size:.66em;white-space:nowrap}.bk-cover a{color:#ffd5a4}.bk-cover strong{display:block;font-size:clamp(20px,2.65vw,28px);line-height:1.34;margin-bottom:8px}
.bk-cover svg{display:block;width:100%;max-height:265px}.bk-cover figcaption{font-size:.75rem;color:#dbcbd8;text-align:center}
.bk-k{font-size:.77rem;font-weight:800;letter-spacing:.09em}
.bk-nav{display:flex;flex-wrap:wrap;gap:0 18px;border-bottom:1px solid #b9aeaa}.bk-nav a:nth-child(n),.bk-source a{display:inline-flex;align-items:center;min-height:44px;min-width:44px}
.bk section{scroll-margin-top:105px;padding:clamp(21px,4vw,38px) 0;border-bottom:1px solid #b9aeaa}.bk h2{font-size:clamp(23px,3.7vw,36px);line-height:1.26;margin:4px 0 13px}.bk h3{font-size:1rem;line-height:1.42}
.bk-first{display:grid;grid-template-columns:minmax(0,1.42fr) minmax(0,.58fr);gap:16px;align-items:center}.bk-first figure{padding:10px;background:#e6d5c5;border:1px solid #ba9e91}.bk-first svg{display:block;width:100%;height:auto;max-height:128px}.bk-first figcaption{font-size:.82rem;text-align:center}
.bk-cases{list-style:none;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:11px;margin-top:13px!important}
.bk-cases li{display:grid;grid-template-rows:auto 1fr;gap:10px;background:#f8eddf;border:1px solid #b8a68f;padding:13px;border-top:4px solid #655686}
.bk-cases li[data-bk-case=own-edge]{border-top-color:#99533c}.bk-cases li[data-bk-case=other-edge]{border-top-color:#927037}
.bk-cases p{font-size:.9rem;margin-top:5px}.bk-cases svg{display:block;width:100%;height:auto;max-height:155px;align-self:end}
.bk-score{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:11px;margin:12px 0!important}.bk-score div{padding:12px 14px;border:1px solid #b9a997;background:#f3e2cb}.bk-score div:last-child{border-top:4px solid #5e547f;background:#e5dff0}.bk-score b{display:block;font-size:1.12rem}.bk details{margin:14px 0 0;border:1px solid #b9aeaa;padding:0 12px}.bk summary{cursor:pointer;min-height:44px;line-height:44px;font-weight:750}.bk details p{margin:2px 0 12px}.bk-source{display:flex;flex-wrap:wrap;gap:0 16px}
@media(max-width:650px){.bk-cover{grid-template-columns:minmax(0,1fr);gap:9px}.bk-cover svg{max-height:139px}.bk-cover h1{line-height:1.15}.bk-first{grid-template-columns:minmax(0,1fr)}.bk-cases{grid-template-columns:minmax(0,1fr)}.bk-cases li{grid-template-columns:minmax(0,1fr) minmax(94px,.76fr);grid-template-rows:auto;align-items:center;padding:10px}.bk-cases p{font-size:.84rem}.bk section{scroll-margin-top:92px}}
'''
def render_blokus_rules(shell,u,asset):
    cards="".join(plot(case) for case in CASES)
    first=puzzle_shape(((0,0),(1,0),(1,1)),unit=24)
    return shell("ブロックスの遊び方｜角と辺の違いを静かな図解で","マテルの通常版BJV44。隅から始める最初の一手、同じ色と違う色の接し方、残ったマスの数による勝敗を図解。",f'''
<article class="bk" aria-labelledby="bk-title"><header class="bk-cover"><div>
<p class="bk-k"><a href="{u('games/blokus/')}">ブロックスの作品情報</a> ／ 遊び方</p>
<h1 id="bk-title">ブロックス<span>の遊び方</span></h1>
<strong>次につながる「角」を、どこに残す？</strong>
<p>同じ色は斜めの角でつなぎます。今の一枚を広げるほど後の置き場所が変わる、盤の余白を取り合うゲームです。</p></div>
<figure>{HERO}<figcaption>配置を表したオリジナルの色紙図。商品写真ではありません。</figcaption></figure></header>
<nav class="bk-nav" aria-label="遊び方の目次"><a href="#bk-start">最初の一手</a><a href="#bk-example">置ける例・置けない例</a><a href="#bk-score">勝敗</a></nav>
<section id="bk-start"><p class="bk-k">01　四人で始める</p><h2>最初の一枚で、自分の隅を埋める。</h2>
<div class="bk-first"><p>20×20マスの盤を使います。4人なら1人1色、各21ピース。先手から時計回りに、毎回1ピースずつ。自分の初手だけは、担当の隅のマスを必ず覆います。</p>
<figure><svg viewBox="0 0 96 96" role="img" aria-labelledby="bk-corner-art"><title id="bk-corner-art">盤の左上隅を覆う初手の例</title><path d="M0 0h96v96H0z" fill="#f8efda"/><path d="M24 0v96M48 0v96M72 0v96M0 24h96M0 48h96M0 72h96" stroke="#a89985"/>{first}<path d="M1 17V1h17" stroke="#ba6734" stroke-width="4" fill="none"/></svg><figcaption>太い線が盤の隅です。</figcaption></figure></div></section>
<section id="bk-example"><p class="bk-k">02　二手目から</p><h2>同色は角。別の色は辺でも。</h2><p>濃い紫は先に置いたピース、薄い紫はこれから置くもの。丸印を見ると、角と辺の違いを比べられます。置いたピースは動かせません。</p>
<ol class="bk-cases">{cards}</ol></section>
<section id="bk-score"><p class="bk-k">03　残ったマスが少ないほう</p><h2>ピースの個数でなく、マスの合計。</h2><p>置けない人はその時点で終わり。他の人は置ける間は続け、全員が置けなくなったら、手元に残ったピースのマスを数えます。</p>
<div class="bk-score"><div><b>A：残り9マス</b>5マス＋4マス（2ピース）</div><div><b>B：残り6マスで勝ち</b>3マス＋2マス＋1マス（3ピース）</div></div>
<details><summary>得点をつけて数回遊ぶ場合</summary><p>残り1マスにつき−1点。全部置けたら＋15点、最後に1マスのピースを置いて完了したときはさらに＋5点。合計点が高いほうが勝ちます。</p></details>
<details><summary>2人・3人で遊ぶ場合</summary><p>2人は各自2色で、同じ人の開始位置は対角。最後に担当する2色の点を合算します。3人は1人1色を持ち、余った色は3人が交代で置きます。その色は得点に含めません。</p></details></section>
<section><h2>確認した版</h2><p>マテルの通常版 BJV44（商品コード 0746775363840、2〜4人、7歳から、15〜20分目安）。デュオ、トライゴン、シャッフルなどは別製品です。このページの絵は遊び方を表すための図です。</p>
<div class="bk-source"><a href="{PUBLISHER}">マテルの通常版案内</a><a href="{RULEBOOK}">通常版の日本語説明書（PDF）</a><a href="{CATALOG}">品番・人数・所要時間（メーカー資料PDF）</a></div><p><a href="{u('games/blokus/')}">作品情報に戻る</a></p></section>
</article>''',PATH,extra=f'<style>{CSS}</style>')
