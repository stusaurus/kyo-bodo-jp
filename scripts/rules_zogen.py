"""Zogen Oink Games edition. The illustrated lab is editorial, not component art."""
PATH = "guides/rules/zogen/"
JP = "https://oinkgames.com/ja/games/analog/zogen/"
EN = "https://oinkgames.com/en/games/analog/zogen/"
EXAMPLES = {"center": {"ツブ","フワ"}, "add": {"ツブ","フワ","ヒカリ"}, "drop": {"ツブ"}, "swap": {"ツブ","ヒカリ"}}

def render_zogen_rules(shell,u,asset):
    return shell("ゾーゲンの遊び方｜入れ替えは、数が同じでも2つの変化",
    "オインクゲームズ版『ゾーゲン』を、増える・減る・入れ替わる三つの図で紹介。呼び名、指摘、手札3枚で終わるまで。",
    f"""
<style>
.zg-guide{{--night:#11343b;--text:#192f2e;--ground:#eaf1e9;max-width:69rem;margin-inline:auto;color:var(--text);background:var(--ground);border:1px solid #9ab9a8}}
.zg-guide a{{color:#215b54;text-underline-offset:.23em;text-decoration:underline}}.zg-guide a:focus-visible{{outline:3px solid #814a22;outline-offset:3px}}
.zg-cover{{background:#102f37;color:#eaf5e6;padding:clamp(.95rem,4vw,3.4rem) clamp(.9rem,5vw,3.5rem) .8rem;display:grid;grid-template-columns:1fr minmax(16rem,.62fr);gap:.55rem 2.9rem;align-items:end}}
.zg-eyebrow{{color:#b0d9bb;font-size:.79rem;font-weight:850;letter-spacing:.10em;margin:0}}
.zg-guide .zg-cover h1{{color:#f1f9e9;font-size:clamp(2rem,7vw,4.6rem);line-height:1.08;letter-spacing:-.045em;margin:.44rem 0 .3rem}}
.zg-cover h1 small{{display:block;font-size:.35em;letter-spacing:.11em;margin-top:.42rem;color:#cce6cc}}
.zg-intro{{font-size:1rem;margin:0 0 .15rem;line-height:1.75}}.zg-facts{{display:flex;gap:.4rem 1rem;flex-wrap:wrap;font-size:.84rem;color:#ddecbe;margin:.56rem 0 0;grid-column:1/-1;border-top:1px solid #638a7d;padding:.66rem 0 0}}
.zg-figure{{margin:0;background:#102f37}}.zg-figure img{{display:block;width:100%;height:auto;aspect-ratio:27/13}}.zg-figure figcaption{{padding:.47rem .8rem;font-size:.79rem;color:#eff7df}}
.zg-nav{{display:flex;gap:0 1.15rem;flex-wrap:wrap;background:#d5e9dc;padding:0 clamp(.8rem,3vw,2.1rem);border-bottom:1px solid #9ebaa8}}
.zg-guide .zg-nav a,.zg-guide .zg-sources a{{display:inline-flex;align-items:center;min-height:46px;line-height:1.45;padding-block:.1rem}}
.zg-body{{max-width:59rem;margin:auto;padding:clamp(.8rem,4vw,2.8rem)}}
.zg-body section{{scroll-margin-top:126px;padding-bottom:1.24rem;margin-bottom:1.54rem;border-bottom:1px solid #9ebaa8}}
.zg-body h2{{color:#143f45;font-size:clamp(1.2rem,4vw,1.95rem);line-height:1.38;margin:.22rem 0 .7rem}}
.zg-body p,.zg-body li{{line-height:1.76;font-size:1rem}}
.zg-cases{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.6rem;margin:.75rem 0}}
.zg-cases section{{min-width:0;background:#f8fbf5;border:1px solid #8eaa96;border-top:4px solid #36776e;padding:.6rem .65rem;margin:0}}
.zg-cases section:last-child{{background:#faf0e6;border-color:#986f53}}
.zg-cases h3{{font-size:1rem;color:#204b43;margin:.12rem 0 .4rem}}
.zg-organisms{{display:flex;flex-wrap:wrap;gap:.38rem 0.58rem;list-style:none;padding:0;margin:.5rem 0}}
.zg-organisms li{{padding:.14rem .5rem;border:1px solid #849f8b;border-radius:.25rem;background:#e7f0e2;line-height:1.4;color:#18342b}}
.zg-start{{border-left:4px solid #ab7c40;background:#fcf7e7;padding:.45rem .78rem;margin:.75rem 0}}
.zg-start p{{margin:.2rem 0}}.zg-cases p{{margin:.4rem 0}}
.zg-sources{{display:flex;gap:0 1rem;flex-wrap:wrap}}
@media(max-width:660px){{.zg-cover{{grid-template-columns:1fr}}}}
@media(max-width:605px){{.zg-cases{{grid-template-columns:1fr}}}}
</style>
<article class="zg-guide">
<header class="zg-cover">
<div><p class="zg-eyebrow">顕微鏡の観察室 / 瞬間の見比べ</p><h1>ゾーゲン<small>遊び方ガイド</small></h1></div>
<p class="zg-intro">見つけたと思った瞬間に、机の真ん中はもう次の札。数を数えるより、何が変わったかを見るゲームです。</p>
<p class="zg-facts"><span>2〜6人</span><span>約20分</span><span>6歳以上</span></p>
</header>
<figure class="zg-figure"><img class="zg-micro-art" src="{asset('rules/zogen-microscope-register.svg')}" width="1080" height="520" decoding="async" alt="光が差す二つの顕微鏡の視野をイメージしたオリジナル挿絵。実物のカードや商品画像ではありません。"><figcaption>見る基準は、いま中央にある一枚。製品のカードとは異なる観察室のイラストです。</figcaption></figure>
<nav class="zg-nav" aria-label="遊び方の目次"><a href="#zg-setup">準備</a><a href="#zg-diff">一手の見分け</a><a href="#zg-call">指摘</a><a href="#zg-finish">終了</a><a href="#rule-discovery">ほかの入口</a></nav>
<div class="zg-body">
<section id="zg-setup"><h2>各自16枚。中央の表向きの一枚から始める</h2><p>札には4種類の微生物のうち、何種類かが描かれています。何も描かれていない札もあります。各自が16枚を持ち、スタートプレイヤーが中央へ一枚を表向きに。開始後は、自分の札をいつでも見て探せます。</p><p>順番を待つゲームではありません。中央と比べて、一種類だけ加わった札か、一種類だけいなくなった札を探します。変わった種類の名前を言いながら出します。</p></section>
<section id="zg-diff"><h2>入れ替えは、数が同じでも2つの変化</h2>
<p>下の呼び名は説明用。実際の微生物の絵ではありません。</p>
<div class="zg-start"><p><strong>中央の一枚：</strong> ツブ ＋ フワ</p></div>
<div class="zg-cases">
<section data-zg-case="add"><h3>加わったのは「ヒカリ」だけ</h3><ul class="zg-organisms"><li>ツブ</li><li>フワ</li><li>ヒカリ</li></ul><p>「ヒカリ」と言って出せます。</p></section>
<section data-zg-case="drop"><h3>消えたのは「フワ」だけ</h3><ul class="zg-organisms"><li>ツブ</li></ul><p>いなくなった名前の「フワ」を言います。</p></section>
<section data-zg-case="swap"><h3>フワが消えて、ヒカリが加わった</h3><ul class="zg-organisms"><li>ツブ</li><li>ヒカリ</li></ul><p>札の見た目は二つのままでも、変わった種類は二つ。この出し方は正しくありません。</p></section>
</div>
<p>誰かが「ツブ・フワ・ヒカリ」を出したら、それが次の基準。そこから「フワ・ヒカリ」へ出すなら「ツブ」です。さっきの中央を見て選んだ札を、そのまま出せるとは限りません。</p></section>
<section id="zg-call"><h2>名前が違ったときも、指摘の出番</h2><p>中央との差が一種類だけではない札や、名前を言い違えた出し方には、ほかの人が「ゾーゲン！」と指摘できます。間違いを指摘された人にはペナルティ。誰も指摘しなければ、間違った出し方でもそのまま進みます。</p></section>
<section id="zg-finish"><h2>最初に残り3枚になった人が勝ち</h2><p>札を全部出し切る必要はありません。誰かの手札が3枚まで減ったところで終わり、ほかの人の順位はその時点の残り枚数で決まります。初めて遊ぶなら、開始前に4種類の名前を全員で一度呼び合わせておくと迷いにくくなります。</p></section>
<section><h2>照合した資料</h2><p>基本仕様と遊び方は、国内版元が公表した説明を日本語・英語で照合しています。</p><div class="zg-sources"><a href="{JP}">オインクゲームズの日本語版説明</a><a href="{EN}">同社の英語版説明</a><a href="{u('games/zogen/')}">作品情報を見る</a></div></section>
</div></article>""",PATH)
