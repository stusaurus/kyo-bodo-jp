"""Original editorial explanation for the 2023 Japanese base game only."""
PATH="guides/rules/challengers/"
JP="https://hobbyjapan.games/challengers/"
RULEBOOK="https://images.zmangames.com/filer_public/a7/84/a784788d-d081-440c-be7f-edbc6b5b7c99/challengers_rulebook.pdf"
MATCH_EXAMPLE=(5,(2,3),3)
def render_challengers_rules(shell,u,asset):
    return shell("チャレンジャーズ！の遊び方｜同点で旗が移る理由",
    "基本セットの日本語版。山札づくり、旗を奪う条件、6席のベンチ、7ラウンドと決勝の流れをオリジナル図で。",
    f"""
<style>
.ch-game{{--ink:#172735;--night:#142a3d;--sand:#f7f0dd;background:var(--sand);color:var(--ink);max-width:71rem;margin:auto}}
.ch-game a{{color:#14536a;text-decoration:underline;text-underline-offset:.18em}}.ch-game a:focus-visible{{outline:3px solid #b1492a;outline-offset:3px}}
.ch-open{{background:var(--night);color:#ffefca;display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);align-items:center}}
.ch-lead{{padding:clamp(.85rem,4vw,3rem);min-width:0}}.ch-lead .ch-label{{color:#ffce81;letter-spacing:.14em;font-size:.77rem;font-weight:850;margin:0}}
.ch-game .ch-lead h1{{font-size:clamp(1.75rem,4.8vw,3.8rem);line-height:1.08;margin:.6rem 0;color:#fff4d9;letter-spacing:-.06em}}
.ch-lead p{{line-height:1.65;margin:.65rem 0}}.ch-spec{{display:flex;gap:.35rem .78rem;flex-wrap:wrap;padding-top:.48rem;border-top:1px solid #547080;color:#ffce81;font-weight:800}}
.ch-picture{{margin:0;min-width:0}}.ch-picture img{{width:100%;height:auto;display:block;aspect-ratio:56/25}}.ch-picture figcaption{{font-size:.82rem;padding:.36rem .68rem;color:#e5e7d9}}
.ch-index{{display:flex;flex-wrap:wrap;padding:.05rem clamp(.66rem,3vw,1.55rem);gap:0 1.06rem;border-block:1px solid #9ba9a6;background:#e5ece4}}
.ch-game .ch-index a,.ch-game .ch-source a{{display:inline-flex;align-items:center;min-height:46px;font-weight:700}}
.ch-main{{max-width:57rem;margin:auto;padding:clamp(.85rem,4vw,2.7rem)}}.ch-main>section{{padding:0 0 1.15rem;margin:0 0 1.3rem;border-bottom:1px solid #d2b793;scroll-margin-top:112px}}
.ch-main h2{{line-height:1.35;color:#1c3f4c;font-size:clamp(1.18rem,4vw,1.72rem);margin:.12rem 0 .65rem}}
.ch-main p,.ch-main li{{line-height:1.72;font-size:1rem}}.ch-phases{{display:grid;grid-template-columns:1fr 1fr;gap:.65rem}}
.ch-phases p{{min-width:0;background:#e5ebe1;border-left:4px solid #417577;padding:.66rem .72rem;margin:.15rem 0}}
.ch-score{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.65rem;margin:.7rem 0;background:#142b3e;color:#fff3d1;padding:.63rem;border:1px solid #35556d}}
.ch-board{{min-width:0;background:#203d4f;border:1px solid #587789;padding:.65rem}}.ch-board h3{{margin:0;font-size:.99rem;color:#ffe4a0;line-height:1.4}}
.ch-board p{{margin:.42rem 0}}.ch-numbers{{display:flex;min-width:0;gap:.25rem;flex-wrap:wrap;align-items:center;font-weight:850}}
.ch-numbers b{{display:inline-grid;place-items:center;min-width:1.78rem;min-height:1.8rem;background:#d8ede6;color:#1b3646;border-radius:14%}}
.ch-board[data-ch='take'] .ch-numbers b:last-child,.ch-board[data-ch='next'] .ch-numbers b:first-child{{background:#ffc274;color:#392625}}
.ch-alert{{margin:.62rem 0;padding:.63rem .7rem;background:#fff0c6;border-left:4px solid #a7512f}}
.ch-source{{display:flex;flex-wrap:wrap;column-gap:1.1rem}}
@media(max-width:700px){{.ch-open{{grid-template-columns:1fr}}.ch-lead{{padding-bottom:.65rem}}}}
@media(max-width:610px){{.ch-score,.ch-phases{{grid-template-columns:1fr}}}}
</style>
<article class="ch-game">
<header class="ch-open"><div class="ch-lead"><p class="ch-label">ナイトゲーム / フラッグバトル</p><h1>チャレンジャーズ！</h1>
<p>旗を奪った最後の1枚が、今度は守る側になる。試合の前に山札をつくり、開幕したら1枚ずつめくって勝負します。</p>
<p class="ch-spec"><span>1〜8人</span><span>約45分</span><span>8歳以上</span><span>基本セット・日本語版</span></p></div>
<figure class="ch-picture"><img class="ch-arena" src="{asset('rules/challengers-arena-lights.svg')}" width="1120" height="500" decoding="async" alt="照明に照らされた競技場で、オレンジの旗が中央になびく。オリジナルイラスト。公式のカードや盤ではありません。"><figcaption>旗はひとつ。開幕直前の大会を描いたオリジナルイラストです。</figcaption></figure></header>
<nav class="ch-index" aria-label="遊び方の目次"><a href="#ch-setup">準備</a><a href="#ch-round">1ラウンド</a><a href="#ch-tie">同点の図</a><a href="#ch-bench">ベンチ</a><a href="#ch-modes">人数別の勝敗</a></nav>
<div class="ch-main">
<section id="ch-setup"><h2>大会予定表で、次の対戦場所を確認</h2><p>1〜2人につきパークを1枚用意。各パークに旗と、第1ラウンドが上になるようにまとめたトロフィーを置きます。各自、大会予定表と対応する初期デッキ6枚を受け取ります。基本の街セットは必ず入れ、追加の6セットから5組を選びます。使う札をレベルA・B・Cの山に分けます。奇数人数なら、空いた相手役にロボットが入ります。</p></section>
<section id="ch-round"><h2>先に山札を組む。試合が始まったらめくる</h2>
<div class="ch-phases"><p><strong>デッキフェイズ</strong><br>予定表の席へ。指定のレベルから5枚を引き、予定表の指示に従って取る札を選びます。たとえばAなら2枚。取らなかった札は同じレベルの捨て札へ。不要な札は試合前に山札から除けます。</p>
<p><strong>マッチフェイズ</strong><br>山札を混ぜ、先攻が初めの1枚に旗を置きます。対戦中は効果の指示がなければ並び替えず、その順番でめくります。</p></div>
<p>先攻は最初のラウンドでは旗を使ってランダムに決定。第2ラウンド以降は、二人のうちより後の回のトロフィーを持つ側が先攻です。同条件ならランダムに決めます。</p></section>
<section id="ch-tie"><h2>守りが5。攻めの2＋3でも旗を取れる</h2><p>効果・ボーナスがない例です。数字は説明用で、実物のカードや商品画像ではありません。</p>
<div class="ch-score">
<div class="ch-board" data-ch="wait"><h3>まだ届かない</h3><p class="ch-numbers"><b>2</b><span>＜</span><b>5</b></p><p>1枚目の2では足りないので、次の札をめくります。</p></div>
<div class="ch-board" data-ch="take"><h3>同点で、すぐ交代</h3><p class="ch-numbers"><b>2</b><span>＋</span><b>3</b><span>＝ 5</span></p><p>同じ強さで奪えます。ここでめくるのを止め、最後の3に旗を置きます。</p></div>
<div class="ch-board" data-ch="next"><h3>次の守りは3</h3><p class="ch-numbers"><b>3</b><span>が守る</span></p><p>2は3の下へ。次の攻撃が比べるのは、前の攻撃の合計5ではなく、旗を持つ3です。</p></div>
</div><p class="ch-alert">攻めは公開した札の基本パワーと有効なボーナスを合計。守りは旗を持つ1枚のパワーと有効なボーナスです。国内版元の商品紹介には「上回る」とありますが、原版ルールブック本文は同点でも交代と明記しています。</p></section>
<section id="ch-bench"><h2>6席のベンチは、同名の札を1席に重ねる</h2><p>旗を失った札と、その下に重ねていた札を自分のベンチへ。同名札は同じ席です。6席が埋まった瞬間ではなく、置く必要のある別名札に席を用意できないときにその試合で負けます。攻める側が山札を使い切っても旗を奪えないときも負けです。</p></section>
<section id="ch-modes"><h2>予選7ラウンドと決勝。2人・1人は別の結末</h2><ul>
<li><strong>3〜8人：</strong>各試合の勝者はその回のトロフィーを獲得。第7ラウンド後、トロフィー裏のファンと別途得たファンを合計し、上位2名が決勝へ。同点はトロフィーの数、それも同じならより後の回のトロフィーで比較します。決勝前の補充はなく、不要な札は除けます。決勝に勝った人が優勝。ロボットが勝った予選のトロフィーは箱に戻します。</li>
<li><strong>2人：</strong>決勝なし。7ラウンド後にファンが多い人の勝ちです。途中でも、試合終了時に11ファン以上リードすれば即勝利します。</li>
<li><strong>1人：</strong>ロボットとの2人用の勝敗を適用。対人の奇数人数戦と異なり、ソロではロボットも勝ったトロフィーを取ります。</li></ul></section>
<section><h2>確認した資料</h2><div class="ch-source"><a href="{JP}">ホビージャパンの日本語版・正誤表</a><a href="{RULEBOOK}">Z-Man Gamesの原版ルール（PDF）</a><a href="{u('games/challengers/')}">作品情報を見る</a></div></section>
</div></article>""",PATH)
