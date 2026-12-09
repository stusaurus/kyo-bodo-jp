"""NMBR 9 normal edition. Abstract support diagrams only; no product art or play."""
from html import escape
PATH = "guides/rules/nmbr9/"
JP = "https://www.mobius-games.co.jp/ProductList/Abacus/NMBR9/NMBR9.html"
RULES = "https://abacusspiele.de/wp-content/uploads/2021/01/NMBR9_Regel_GB.pdf"
PRODUCT = "https://abacusspiele.de/produkt/nmbr-9/"
# The mini cutaways explain only support; their geometry is not a game tile.
SUPPORT_CASES = (
    ("split", "またいで支える", ("A","A","B","B"), "置ける", "下のA・Bの両方に乗り、4マスすべてに支えがあります。"),
    ("single", "1枚だけに乗る", ("A","A","A","A"), "置けない", "全部が支えられても、下にあるタイルが1枚だけでは置けません。"),
    ("gap", "すき間をまたぐ", ("A","A",None,"B"), "置けない", "2枚にかかっていても、1マスでも宙に浮いたら置けません。"),
)
SCORE_SAMPLE = ((7,0),(4,1),(8,2))

def support_card(case):
    key, title, blocks, result, explanation = case
    mini = []
    for i, mark in enumerate(blocks):
        xx = 26 + i*47
        fill = {None:"url(#void-"+key+")","A":"#326965","B":"#824c40"}[mark]
        mini.append(f'<rect x="{xx}" y="78" width="47" height="29" fill="{fill}" stroke="#f4ead7" stroke-width="1.2"/>')
        if i==0 or mark!=blocks[i-1]:
            mini.append(f'<text x="{xx+23.5}" y="98" fill="#fff8e8" text-anchor="middle" font-size="15" font-weight="bold">{mark or "空"}</text>')
    ok = key == "split"
    return f'''<figure class="nm-test" data-nm-case="{key}">
    <div class="nm-case-line"><span>{title}</span><b class="{'nm-yes' if ok else 'nm-no'}">{result}</b></div>
    <svg viewBox="0 0 240 126" role="img" aria-label="{escape(explanation)}">
      <defs><pattern id="void-{key}" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#693f3a"/><path d="M0 9 9 0" stroke="#e7ab90" stroke-width="1.4"/></pattern></defs>
      <path d="M22 110h196" stroke="#614a40" stroke-width="1.6"/>
      <rect x="26" y="36" rx="5" width="188" height="24" fill="#c48855" stroke="#69452e" stroke-width="1.4"/>
      <text x="120" y="52" text-anchor="middle" fill="#30201a" font-size="14" font-weight="bold">置きたいタイル</text>
      <path d="M49.5 62v10m47-10v10m47-10v10m47-10v10" stroke="#776754" stroke-width="1.25" stroke-dasharray="3 3"/>
      {''.join(mini)}
    </svg>
    <figcaption>{explanation}</figcaption></figure>'''

def render_nmbr9_rules(shell,u,asset):
    diagrams="".join(map(support_card,SUPPORT_CASES))
    return shell(
        "ナンバーナインの遊び方｜2枚の土台で、上の階へ",
        "ナンバーナイン通常版の準備、同じ階で辺をつなぐ条件、上の階を支える2枚、0階から数える得点を独自図解で紹介。",
        f"""
<style>
.nm-guide{{--ink:#192f31;--paper:#f5f0e4;--brick:#7a4437;max-width:73rem;margin:auto;background:var(--paper);color:var(--ink);border:1px solid #cfc5ae}}
.nm-guide a{{color:#164b48;text-decoration:underline;text-underline-offset:.24em}}
.nm-guide a:focus-visible{{outline:3px solid #ad5737;outline-offset:3px}}
.nm-mast{{position:relative;min-height:26rem;background:#1c343a;color:#fff3da;display:grid;grid-template-columns:minmax(15rem,.82fr) minmax(0,1.18fr);border-bottom:4px solid #b46d52}}
.nm-intro{{padding:clamp(1.05rem,4.3vw,3rem);align-self:center;z-index:1}}
.nm-kicker{{color:#efba8b;letter-spacing:.12em;font-size:.8rem;font-weight:850}}
.nm-guide .nm-intro h1{{font-size:clamp(1.65rem,4.6vw,3.7rem);line-height:1.08;letter-spacing:-.05em;margin:.45rem 0 1.15rem;color:#fff6e0;word-break:keep-all}}
.nm-intro h1 small{{display:block;font-size:.52em;color:#f5d1a6;font-weight:650;line-height:1.25;padding-top:.55rem;letter-spacing:.035em}}
.nm-intro p{{line-height:1.72}}
.nm-facts{{display:flex;flex-wrap:wrap;gap:.38rem;color:#fff0d6}}
.nm-facts span,.nm-facts b{{font-size:.83rem;display:inline-block;padding:.28rem .47rem;border:1px solid #d7bc93;white-space:nowrap}}
.nm-cover{{margin:0;min-width:0;align-self:stretch;display:flex;flex-direction:column;justify-content:center;background:#203d40}}
.nm-cover img{{width:100%;height:auto;display:block;aspect-ratio:3/2;object-fit:cover}}
.nm-cover figcaption{{color:#f4e5c6;padding:.44rem .68rem;font-size:.74rem;line-height:1.45}}
.nm-rail{{display:flex;align-items:center;flex-wrap:wrap;gap:0 .82rem;background:#e9dcc5;padding:0 clamp(.85rem,4vw,1.7rem);border-bottom:1px solid #c9b597}}
.nm-guide .nm-rail a,.nm-guide .nm-refs a{{display:inline-flex;align-items:center;min-height:44px}}
.nm-read{{max-width:60rem;margin:auto;padding:clamp(.82rem,3.8vw,2.25rem)}}
.nm-read section{{scroll-margin-top:112px;border-bottom:1px solid #cbbca2;padding:.35rem 0 1.12rem;margin:0 0 .85rem}}
.nm-read h2{{font-size:clamp(1.28rem,3.6vw,2.05rem);line-height:1.35;margin:.23rem 0 .68rem;color:#203d39}}
.nm-read p,.nm-read li{{font-size:1rem;line-height:1.75;margin:.38rem 0}}
.nm-guided{{list-style:none;padding:0;counter-reset:nm;display:grid;gap:.5rem}}
.nm-guided li{{counter-increment:nm;display:grid;grid-template-columns:2rem minmax(0,1fr);align-items:start;gap:.6rem}}
.nm-guided li:before{{content:counter(nm,decimal-leading-zero);color:#74473b;background:#ede1ce;padding:.1rem .32rem;font-variant-numeric:tabular-nums}}
.nm-note{{border-left:3px solid #96624c;padding:.44rem .63rem;background:#ece0cb}}
.nm-sheet{{margin:.7rem 0 1rem;padding:clamp(.67rem,2.4vw,1.1rem);background:#e5dbc7;border:1px solid #bfb09a}}
.nm-cuts{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.61rem}}
.nm-test{{margin:0;min-width:0;background:#fbf5e8;border:1px solid #c8b79d;padding:.45rem .55rem}}
.nm-case-line{{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:.22rem;font-weight:780}}
.nm-case-line b{{font-size:.73rem;line-height:1.3;padding:.29rem .33rem;color:white;white-space:nowrap}}
.nm-yes{{background:#2b6159}} .nm-no{{background:#8a4438}}
.nm-test svg{{width:100%;height:auto;display:block;margin:auto;max-width:20rem}}
.nm-test figcaption{{font-size:.9rem;line-height:1.5;margin:0 0 .28rem}}
.nm-steps{{display:grid;gap:.34rem;max-width:36rem;margin:.85rem 0}}
.nm-steps div{{display:grid;grid-template-columns:minmax(0,1fr) auto;color:#233434;background:#eee4d3;border-left:5px solid #b56d50;padding:.39rem .65rem}}
.nm-steps div:nth-child(2){{border-left-color:#8d6755}}
.nm-steps div:nth-child(3){{border-left-color:#43756e}}
.nm-steps div:last-child{{background:#294743;color:#fff6e3;border-left-color:#deaa6a}}
.nm-steps dt,.nm-steps dd{{margin:0}} .nm-steps dd{{font-weight:800;white-space:nowrap}}
.nm-refs{{display:flex;flex-wrap:wrap;gap:0 .82rem}}
@media(max-width:760px){{.nm-mast{{min-height:0;grid-template-columns:1fr}}.nm-cover img{{aspect-ratio:1.76;object-fit:cover}}.nm-cuts{{grid-template-columns:1fr}}.nm-test{{padding:.52rem .63rem}}.nm-test svg{{max-width:17rem}}}}
@media(max-width:360px){{.nm-rail{{column-gap:.58rem}}.nm-rail a{{font-size:.87rem}}.nm-guide .nm-intro h1{{letter-spacing:-.06em}}}}
</style>
<article class="nm-guide">
<header class="nm-mast">
<div class="nm-intro"><div class="nm-kicker">積層の設計室 / NUMBER &amp; FLOOR</div>
<h1>ナンバーナイン<small>遊び方ガイド</small></h1>
<p>引いた数字は、みんな同じ。大きな数字を上へ運ぶには、先に図形のすき間を埋めて、次の階を支える場所を作ります。</p>
<p class="nm-facts" aria-label="通常版の仕様"><b>1〜4人</b><span>20分</span><span>8歳以上</span></p></div>
<figure class="nm-cover"><img class="nm-hero-art" src="{asset('rules/nmbr9-strata-pavilion.svg')}" width="1080" height="720" decoding="async" alt="夜明けの光の中で、青緑の土台に赤い焼き物の層を重ねた建物。実物のタイルや商品画像ではありません。"><figcaption>高さを重ねる感覚を描いたオリジナル挿絵。実物のタイルや商品画像ではありません。</figcaption></figure>
</header>
<nav class="nm-rail" aria-label="遊び方の目次"><a href="#nm-start">準備・進め方</a><a href="#nm-support">土台の図解</a><a href="#nm-score">得点と終了</a><a href="#rule-discovery">ほかの入口</a></nav>
<div class="nm-read">
<section id="nm-start"><div class="nm-kicker" style="color:#784938">01 / 同じ数字から始める</div>
<h2>めくるのは1枚、置くのは全員</h2>
<ol class="nm-guided"><li><div><strong>カードを山にする。</strong>0〜9の数字カードが各2枚、全部で20枚。混ぜて裏向きにします。数字タイルは箱に数字ごとに整理しておきます。</div></li>
<li><div><strong>全員が同じ数字を受け取る。</strong>誰かが1枚めくって数字を読み上げます。全員がその数字のタイルを1枚ずつ取り、自分の前に置きます。</div></li>
<li><div><strong>数字の面を上にして、向きを決める。</strong>回転は自由。裏返しはできません。置く向きや場所を試せるのはその一枚だけで、置き場所を決めたら動かしません。全員が置いたら次へ進みます。</div></li></ol>
</section>
<section id="nm-support"><div class="nm-kicker" style="color:#784938">02 / 下から支える</div>
<h2>上へ置くなら、土台は2枚以上</h2>
<p>上の階に置くときは、<strong>真下の階ですべてのマスが支えられていて、少なくとも別々の2枚にまたがる</strong>必要があります。</p>
<div class="nm-sheet"><div class="nm-cuts">{diagrams}</div><p>図は支え方だけを簡略化した断面。A・Bは別々の土台を示し、実物の形や色ではありません。</p></div>
<p class="nm-note"><strong>同じ階にも条件があります。</strong>その階に先に置いたタイルがあるなら、少なくとも1マスの辺をそろえて接します。角だけではつながりません。その階の1枚目は辺の接触が不要ですが、上の階なら土台の条件は必要です。</p>
<p>置ける高さは選べます。あえて0階の穴を埋めると、次に大きな数字を載せる場所が作れることも。</p>
</section>
<section id="nm-score"><div class="nm-kicker" style="color:#784938">03 / 高さを数える</div>
<h2>テーブルに触れるのは、0階</h2>
<p>20枚目を全員が置いたら終了。上から順に取り外しながら、<strong>各タイルの数字×置いた階</strong>を足します。下の数字が大きくても、0階なら0点です。</p>
<dl class="nm-steps"><div><dt>2階に置いた8</dt><dd>8 × 2 ＝ 16点</dd></div><div><dt>1階に置いた4</dt><dd>4 × 1 ＝ 4点</dd></div><div><dt>0階に置いた7</dt><dd>7 × 0 ＝ 0点</dd></div><div><dt>この3枚の小計</dt><dd>20点</dd></div></dl>
<p>最高得点の人が勝ち。同点なら勝利を分けます。1人では同じルールで自己ベストを目指します。</p>
</section>
<section><h2>確認したルール</h2><div class="nm-refs"><a href="{JP}">メビウスゲームズの日本語解説</a><a href="{RULES}">ABACUSSPIELEの通常版ルール（PDF）</a><a href="{PRODUCT}">原版の製品情報</a></div></section>
<div class="nm-refs"><a href="{u('games/nmbr9/')}">作品情報に戻る</a></div>
</div></article>
""",
        PATH,
    )
