"""Japanese Mandala base-game guide; static editorial evidence, not official parts."""
PATH = "guides/rules/mandala/"
JP = "https://hobbyjapan.games/mandala/"
RULES = "https://www.lookout-spiele.de/upload/en_mandala.html_Rules_Mandala_EN.pdf"
EXAMPLE = {"mountain":{"紫":2,"黄":1,"黒":1}, "own":{"赤":2,"橙":1}, "other":{"緑":1}, "river_purple":4, "next_river":5}

def render_mandala_rules(shell,u,asset):
    return shell(
      "マンダラの遊び方｜どの色を先に選ぶ？ 二人で読む一手",
      "ホビージャパン日本語版マンダラの準備・3つの手番・6色がそろう一手を図解。紫2枚の得点を例に、山・野・川・器の違いを紹介。",
      f"""
<style>
.md-guide{{--paper:#fcf5e8;--brown:#322521;--line:#c8ab8d;--dark:#462825;max-width:67rem;margin-inline:auto;color:var(--brown);background:var(--paper);border:1px solid var(--line)}}
.md-guide a{{color:#753729;text-decoration:underline;text-underline-offset:.21em}}
.md-guide a:focus-visible{{outline:3px solid #38656e;outline-offset:3px}}
.md-top{{background:#492a30;color:#f8ebd9;padding:clamp(1rem,4vw,3.1rem) clamp(.95rem,5vw,3.5rem) 0}}
.md-title{{display:grid;grid-template-columns:minmax(0,1fr) minmax(16rem,.68fr);gap:.55rem 2rem;align-items:end}}
.md-rubric{{color:#f3bc95;font-size:.76rem;letter-spacing:.17em;font-weight:800;margin:0}}
.md-guide .md-top h1{{color:#fff4dc;font-size:clamp(2rem,6vw,4.15rem);line-height:1.06;letter-spacing:-.065em;margin:.38rem 0 .65rem}}
.md-top h1 small{{font-size:.39em;display:block;letter-spacing:.085em;margin-top:.55rem}}
.md-hook{{font-size:1.03rem;line-height:1.78;margin:0 0 .65rem;max-width:27rem}}
.md-facts{{display:flex;flex-wrap:wrap;gap:.4rem .95rem;border-top:1px solid #bd9079;padding:.62rem 0;margin:0;font-size:.87rem;color:#ffdfb0}}
.md-landscape{{margin:0;background:#442c33}}
.md-landscape img{{width:100%;height:auto;display:block;aspect-ratio:27/13;object-fit:cover}}
.md-landscape figcaption{{padding:.45rem .85rem;color:#fae2c9;background:#4c3035;font-size:.78rem}}
.md-menu{{display:flex;flex-wrap:wrap;gap:0 .9rem;border-bottom:1px solid var(--line);padding:0 clamp(.76rem,4vw,2rem);background:#f1dfc5}}
.md-guide .md-menu a,.md-guide .md-source a{{display:inline-flex;align-items:center;min-height:46px;padding-block:.16rem;line-height:1.5}}
.md-body{{padding:clamp(.8rem,4vw,2.65rem);max-width:57rem;margin:auto}}
.md-body section{{padding:.2rem 0 1.15rem;margin-bottom:1.55rem;border-bottom:1px solid var(--line);scroll-margin-top:120px}}
.md-body h2{{color:#522e31;font-size:clamp(1.22rem,3.55vw,1.95rem);line-height:1.43;margin:.3rem 0 .65rem}}
.md-body h3{{color:#532c31;font-size:1.06rem;line-height:1.45;margin:.24rem 0}}
.md-body p,.md-body li,.md-body dd{{font-size:1rem;line-height:1.76}}
.md-choices{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.65rem;margin:.75rem 0}}
.md-choices>div{{min-width:0;border-top:4px solid #aa6738;padding:.5rem .62rem;background:#f2e5d2}}
.md-choices>div:nth-child(2){{border-color:#6a4267}}.md-choices>div:nth-child(3){{border-color:#477276}}
.md-choices p{{margin:.3rem 0}}
.md-zones{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border:1px solid #ac8976;margin:.7rem 0}}
.md-zone{{margin:0;padding:.62rem .66rem;min-width:0;background:#f6e5cd;border-left:1px solid #bd9b85}}
.md-zone:first-child{{border:0}}
.md-zone[data-md-zone="mountain"]{{background:#edd2b8}}
.md-zone dt{{font-size:.85rem;font-weight:850;color:#592f33}}
.md-zone dd{{margin:.22rem 0 0}}
.md-swatches{{display:flex;flex-wrap:wrap;gap:.28rem}}
.md-swatches b{{padding:.13rem .43rem;font-size:.83rem;color:#351f28;border-radius:20px;outline:1px solid #927368;background:#f9eee1;white-space:nowrap}}
.md-swatches .purple{{background:#e5ccee}}.md-swatches .yellow{{background:#f7df9c}}.md-swatches .black{{background:#ded8d5}}
.md-swatches .red{{background:#f2c6bc}}.md-swatches .orange{{background:#f2cda3}}.md-swatches .green{{background:#cde4c9}}
.md-ledgers{{display:grid;grid-template-columns:1fr 1fr;gap:.72rem;margin:.8rem 0}}
.md-ledgers>div{{border:1px solid #bc9984;min-width:0;padding:.58rem .7rem;background:#fef9ed}}
.md-ledgers b{{color:#6c3658}}
.md-ledgers p{{margin:.34rem 0}}
.md-source{{display:flex;flex-wrap:wrap;gap:0 1rem}}
@media(max-width:650px){{.md-title{{grid-template-columns:1fr;gap:.15rem}}.md-hook{{max-width:38rem}}}}
@media(max-width:500px){{.md-choices,.md-ledgers,.md-zones{{grid-template-columns:1fr}}.md-zone{{border-left:0;border-top:1px solid #bd9b85}}}}
</style>
<article class="md-guide">
<header class="md-top">
<p class="md-rubric">色砂のアトリエ / 色を選ぶ二人戦</p>
<div class="md-title"><h1>マンダラ<small>遊び方ガイド</small></h1><p class="md-hook">先に欲しかった紫が、一番高い色とは限らない。どの場所に置くかで取る順番が変わり、取った順番で色の点数が育ちます。</p></div>
<p class="md-facts" aria-label="ホビージャパン日本語版の基本仕様"><span>2人専用</span><span>約20分</span><span>7歳以上</span></p>
</header>
<figure class="md-landscape"><img class="md-sand-art" src="{asset('rules/mandala-pigment-delta.svg')}" width="1080" height="520" decoding="async" alt="紙上の色砂が窓の光を受けて細い流れになる、オリジナルの挿絵。実物のカードや商品画像ではありません。"><figcaption>色が置かれた場所から、取り分と価値が変わっていく感覚を描いた挿絵。</figcaption></figure>
<nav class="md-menu" aria-label="遊び方の目次"><a href="#md-prepare">準備</a><a href="#md-turn">手番</a><a href="#md-six">6色の一手</a><a href="#md-end">終了・得点</a><a href="#rule-discovery">ほかの入口</a></nav>
<div class="md-body">
<section id="md-prepare"><h2>二つのマンダラ。手札と「器」は相手に見せない</h2>
<p>布マットを二人の間に置きます。それぞれのマンダラの中央（山）に、山札から表向きに2枚。各自は手札を6枚、器に裏向きで2枚取ります。川は空で開始。手札と自分の器は自分だけ確認できます。先手を決めたら交互に1手ずつ。</p>
<p>一つのマンダラは中央の「山」と二人の「野」に分かれます。<strong>同じマンダラの中では、同じ色は三つの場所のうち一か所だけ。</strong>すでに赤が自分の野にあればそこに足せますが、同じマンダラの山や相手の野には移せません。もう一方のマンダラには別に適用します。</p></section>
<section id="md-turn"><h2>山で手札を増やすか、野で取る順番を奪うか</h2>
<div class="md-choices"><div><h3>山に1枚置く</h3><p>中央に1枚置き、上限の8枚まで最大3枚引きます。山の札は完成時に取り合います。</p></div>
<div><h3>自分の野に同色を置く</h3><p>同じ色を1枚以上。手札は最低1枚残し、この手番では補充しません。野の枚数は先に取れるかに関わります。</p></div>
<div><h3>同色を捨てて引き直す</h3><p>手札から同色を1枚以上捨て、同じ枚数引きます。この手番は山にも野にも置きません。</p></div></div>
</section>
<section id="md-six"><h2>6色目を置いた相手ではなく、枚数の多い自分が先</h2>
<p>相手が相手側の野に緑1枚を置いたところ。中央と両方の野を合わせて赤・橙・黄・緑・紫・黒がそろい、そのマンダラを精算します。</p>
<dl class="md-zones" aria-label="完成したマンダラ一つの架空の色分け">
<div class="md-zone" data-md-zone="mine"><dt>自分の野｜合計3枚</dt><dd class="md-swatches"><b class="red">赤 2枚</b><b class="orange">橙 1枚</b></dd></div>
<div class="md-zone" data-md-zone="mountain"><dt>山｜ここから取る</dt><dd class="md-swatches"><b class="purple">紫 2枚</b><b class="yellow">黄 1枚</b><b class="black">黒 1枚</b></dd></div>
<div class="md-zone" data-md-zone="theirs"><dt>相手の野｜合計1枚</dt><dd class="md-swatches"><b class="green">緑 1枚</b></dd></div></dl>
<p>野が3対1なので、自分から山の一色を選びます。<strong>選んだ色は山から全部。</strong>次は相手。取る色がなくなるまで交代します。野は枚数が同じなら、最後に置かなかった人から。野が空だった人も選びますが、取った札は川や器に入れず捨てます。</p>
<div class="md-ledgers">
<div data-md-choice="purple"><h3>紫を取るなら</h3><p>川の4番に紫があるので、紫を丸ごと器へ。終了時に<b>紫2枚 × 4点 ＝ 8点</b>になります。</p></div>
<div data-md-choice="yellow"><h3>黄を取るなら</h3><p>川にまだ黄がなく、次の空きが5番なら、黄1枚を川へ。<b>この1枚は0点</b>ですが、今後器に入る黄は1枚5点になります。</p></div>
</div>
<p>終わったマンダラの両方の野は捨て札へ。ゲームが続くなら、その空いた山に新しく2枚置きます。図の色や枚数は、ルールを理解するために作った一例です。</p>
</section>
<section id="md-end"><h2>川は値札。得点に数えるのは器の札だけ</h2>
<p>新しい色を取ったら1枚を川の左から順に並べ、残りを器へ。川の順は変えません。既にある色は全部器へ。器のうち、川にない色は0点です。高得点の人が勝ち、同点なら器の札が少ない人が勝ちます。</p>
<p>初めて山札がなくなったら捨て札を混ぜて山札を作り、次にマンダラが完成して山の取り分を精算したところで終了。どちらかの川に6色目が入ったときも、そのマンダラの山をすべて取り分けてから終わります。</p>
</section>
<section><h2>照合した資料</h2><p>人数・時間・対象年齢は国内日本語版の表示。細則は原版の出版元の説明書で照合しました。</p><div class="md-source"><a href="{JP}">ホビージャパンの日本語版</a><a href="{RULES}">Lookout Gamesの基本ルール（PDF）</a></div></section>
<div class="md-source"><a href="{u('games/mandala/')}">作品情報に戻る</a></div>
</div>
</article>""", PATH)
