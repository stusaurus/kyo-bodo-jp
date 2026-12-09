"""Japanese Bomb Busters rules guide: abstract static information diagrams only."""
PATH = "guides/rules/bomb-busters/"
JP = "https://www.engames-s.com/product/3642"
RULES = "https://www.cocktailgames.com/wp-content/uploads/2023/10/BombBusters_rules_EN.pdf"
STANDS = {2: (2,2), 3: (2,1,1), 4: (1,1,1,1), 5: (1,1,1,1,1)}
EXAMPLE = {"caller_blue": 5, "left_clue": 3, "right_clue": 8, "match": 5, "miss": 7}

def render_bomb_busters_rules(shell,u,asset):
    return shell(
      "ボムバスターズの遊び方｜数字を伏せたまま、仲間とそろえる",
      "日本語版ボムバスターズ。準備、仲間の青い5を推理する一手、ペアが外れたときの情報、2人用のスタンド数を静的な独自図解で紹介。",
      f"""
<style>
.bb-guide{{--ink:#182f47;--paper:#f1f2e9;--mint:#d4ece1;--line:#a8b8b3;max-width:71rem;margin:auto;background:var(--paper);color:var(--ink);border:1px solid var(--line)}}
.bb-guide a{{color:#14455e;text-decoration:underline;text-underline-offset:.19em}}
.bb-guide a:focus-visible{{outline:3px solid #a14625;outline-offset:3px}}
.bb-plate{{position:relative;margin:0;background:#14293f;color:#f2f5e6;display:grid;grid-template-columns:minmax(0,1fr) minmax(15rem,.58fr);align-items:stretch}}
.bb-plate figure{{margin:0;display:grid;align-content:center;min-width:0;background:#203c58}}
.bb-plate img{{width:100%;height:auto;aspect-ratio:106/68;object-fit:cover;display:block}}
.bb-plate figcaption{{padding:.42rem .7rem;color:#e4e8d9;font-size:.74rem;line-height:1.35}}
.bb-mast{{grid-area:1/2;padding:clamp(1rem,3.5vw,2.45rem);align-self:center;border-left:1px solid #79aaa7}}
.bb-kicker{{letter-spacing:.14em;font-weight:850;font-size:.79rem;line-height:1.5;color:#a8d5cc}}
.bb-guide .bb-mast h1{{margin:.42rem 0 .75rem;color:#fff4dc;line-height:1.13;font-size:clamp(1.72rem,4vw,3.05rem);letter-spacing:-.055em;overflow-wrap:anywhere}}
.bb-mast h1 small{{display:block;font-size:.50em;font-weight:550;letter-spacing:.06em;margin-top:.35rem;color:#b2dcd5}}
.bb-mast p{{line-height:1.68;margin:0 0 .85rem}}
.bb-facts{{display:flex;flex-wrap:wrap;gap:.42rem;margin:0}}
.bb-facts span{{font-size:.83rem;padding:.28rem .40rem;background:#293f53;border-bottom:2px solid #91bfb5;white-space:nowrap}}
.bb-nav{{display:flex;flex-wrap:wrap;gap:0 .82rem;background:#dceae2;padding:0 clamp(.8rem,4vw,1.9rem);border-bottom:1px solid var(--line)}}
.bb-guide .bb-nav a,.bb-guide .bb-sources a{{display:inline-flex;align-items:center;min-height:44px}}
.bb-body{{max-width:61rem;margin:auto;padding:clamp(.85rem,4.5vw,2.2rem)}}
.bb-body section{{scroll-margin-top:112px;border-bottom:1px solid var(--line);padding:.33rem 0 1.05rem;margin:0 0 1rem}}
.bb-body h2{{color:#113651;font-size:clamp(1.28rem,3.55vw,2.05rem);line-height:1.42;margin:.16rem 0 .54rem}}
.bb-body h3{{color:#153c56;font-size:1.02rem;line-height:1.35;margin:.3rem 0}}
.bb-body p,.bb-body li{{line-height:1.75;font-size:1rem;margin:.48rem 0}}
.bb-tag{{font:700 .75rem/1.4 ui-monospace,monospace;color:#215965;letter-spacing:.12em}}
.bb-radar{{background:#19374d;color:#f4f4e9;border:1px solid #315b66;padding:clamp(.62rem,2vw,1rem);margin:.8rem 0}}
.bb-radar h3{{color:#d7f6df}}
.bb-board{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:.57rem}}
.bb-board>div{{background:#244659;padding:.58rem .64rem;min-width:0;border:1px solid #6b9293}}
.bb-radar .bb-label{{font-size:.84rem;color:#d9f0e9;margin:0 0 .35rem}}
.bb-numbers{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.35rem;max-width:24rem}}
.bb-tiles{{display:grid;place-items:center;min-height:3.3rem;background:#dae9de;color:#153249;font:800 1.64rem/1 ui-monospace,monospace;border-bottom:4px solid #8aa99f}}
.bb-tiles.bb-ask{{background:#253f51;color:#fff3c9;outline:2px dashed #ddc98c;outline-offset:-4px;border-color:#d8c68c}}
.bb-one{{max-width:5rem}} .bb-radar p.bb-caption{{color:#eaf0dd;font-size:.91rem;margin:.53rem 0 0}}
.bb-outcomes{{display:grid;grid-template-columns:1fr 1fr;gap:.65rem;margin:.65rem 0}}
.bb-outcomes figure{{margin:0;padding:.68rem .74rem;background:#fbf9ee;border:1px solid #a4b8af;border-top:4px solid #307062;min-width:0}}
.bb-outcomes figure:last-child{{border-top-color:#985232}}
.bb-signal{{display:inline-flex;align-items:center;gap:.44rem;padding:.29rem .48rem;margin:.26rem 0;background:#d4ece1;color:#183d4c;font-size:.91rem;font-weight:800}}
.bb-outcomes figure:last-child .bb-signal{{background:#f4e1cd;color:#572d24}}
.bb-outcomes figcaption{{color:#254253;font-size:.93rem;line-height:1.55}}
.bb-mode{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.6rem}}
.bb-mode>div{{padding:.6rem .72rem;background:#e5ece4;border-left:3px solid #45847c;min-width:0}}
.bb-mode>div:last-child{{border-color:#9c573c;background:#efe7db}}
.bb-sources{{display:flex;flex-wrap:wrap;column-gap:1rem}}
@media(max-width:690px){{.bb-plate{{display:flex;flex-direction:column}}.bb-mast{{order:-1;align-self:stretch;border-left:0;border-bottom:1px solid #79aaa7}}.bb-plate img{{aspect-ratio:1.9}}.bb-nav{{column-gap:.65rem}}}}
@media(max-width:440px){{.bb-outcomes,.bb-mode{{grid-template-columns:1fr}}.bb-tiles{{min-height:2.5rem;font-size:1.32rem}}.bb-board>div{{padding:.46rem .35rem}}}}
</style>
<article class="bb-guide">
<header class="bb-plate">
 <figure><img class="bb-hero-art" src="{asset('rules/bomb-busters-signal-archive.svg')}" width="1060" height="680" decoding="async" alt="青い光の差す観測室で、3と8のあいだに伏せた記録片を置いた編集イラスト。実物のタイルや商品画像ではありません。"><figcaption>手がかりが一つずつつながる感覚を描いた独自イラスト。</figcaption></figure>
 <div class="bb-mast"><div class="bb-kicker">番号の観測室 / FIELD NOTES 05</div>
 <h1>ボムバスターズ<small>遊び方ガイド</small></h1>
 <p>自分の数字は見える。仲間の数字は見えない。並び順と残された手がかりから、同じ数字のタイルを見つけ、全員でスタンドを空にします。</p>
 <p class="bb-facts" aria-label="日本語版の基本仕様"><span>2〜5人</span><span>30分</span><span>10歳以上</span></p></div>
</header>
<nav class="bb-nav" aria-label="遊び方の目次"><a href="#bb-setup">準備</a><a href="#bb-match">一手の図解</a><a href="#bb-talk">相談と勝敗</a><a href="#rule-discovery">ほかの入口</a></nav>
<div class="bb-body">
<section id="bb-setup"><span class="bb-tag">01 / 最初の任務</span>
<h2>みんなで一つのミッションを選ぶ</h2>
<ol><li><strong>初めてなら練習の1から。</strong>キャプテンを決め、ミッションカードの準備と特別ルールを確認。使うタイル、装備、ダイヤルの開始位置もそれに従います。</li>
<li><strong>自分にだけ見える向きで、小さい順に並べる。</strong>人数に応じたスタンドに裏向きで配ります。2人は各2台、3人はキャプテンだけ2台、4〜5人は各1台。2台ある人も台ごとに配って並べ、プレイ上は2台を一人の手札として扱います。</li>
<li><strong>最初の手がかりは一人一つ。</strong>キャプテンから順に、自分の青タイル1枚を選び、実際の数字を示す情報トークンをその前に置きます。2台持っていても一人1枚。以降、キャプテンから時計回りに手番を回します。</li></ol>
</section>
<section id="bb-match"><span class="bb-tag">02 / どこに同じ数がある？</span>
<h2>青い5を、仲間の台から探す一手</h2>
<p>自分に青い5があるとき、仲間の伏せたタイルを一つ指して「ここは5？」と宣言します。自分の5の場所は、先に明かしません。</p>
<div class="bb-radar" role="group" aria-label="自分の5と仲間の伏せた中央タイルを比べる静的図解">
 <h3>宣言前に見えている情報</h3>
 <div class="bb-board"><div><p class="bb-label">自分だけが見える</p><span class="bb-tiles bb-one">5</span></div>
 <div><p class="bb-label">仲間の台・公開された手がかり</p><div class="bb-numbers"><span class="bb-tiles">3</span><span class="bb-tiles bb-ask" aria-label="中央の伏せたタイル">?</span><span class="bb-tiles">8</span></div></div></div>
 <p class="bb-caption">3と8は情報トークンでわかっている数字。同じ数字が並ぶこともあるので、これだけでは中央を5と断定できません。</p>
</div>
<div class="bb-outcomes">
 <figure data-bb-outcome="match"><h3>一致した場合</h3><p class="bb-signal">5 ＋ 5 ／ 2枚を解除</p><figcaption>仲間が指された5を、自分も対応する5を公開します。どちらも元の位置の前に置くので、並びの手がかりが残ります。</figcaption></figure>
 <figure data-bb-outcome="miss"><h3>中央が青い7だった場合</h3><p class="bb-signal">解除なし ／ ダイヤル＋1</p><figcaption>自分の5は伏せたまま。指されたタイルに仲間が「7」の情報トークンを置き、ダイヤルが1マス進みます。赤を指して切ろうとした場合は通常の一枚指定では即失敗です。</figcaption></figure>
</div>
<p>図の番号配置は仕組みだけを示す架空の局面です。実物のタイルや装置は再現していません。</p>
</section>
<section id="bb-talk"><span class="bb-tag">03 / 言わない協力</span>
<h2>自分の数字は伏せたまま、全員の台を空にする</h2>
<div class="bb-mode"><div><h3>相談してよいこと</h3><p>装備を使うか、一般的な方針を確認すること。効果や使いどころは装備カードの指示に従います。</p></div>
<div><h3>相談しないこと</h3><p>自分のタイルの数字やそのほのめかし、推測の口外、過去の手番の情報の言い直し。通常の手番の正式な数字宣言や情報トークンとは別です。</p></div></div>
<p><strong>自分だけで解除できる場合。</strong>同じ青の数字の残りが全て自分の手札にあると確定していれば、残り2枚か4枚を自分で解除できます。自分の未解除タイルが赤だけなら、切らずに全て表にできます。黄色は並べる時だけ印刷上の数値を使い、照合は黄色同士。使う色や例外はミッションに従います。</p>
<p><strong>ミッション成功。</strong>誰か一人でなく、全員のスタンドが空になったら成功。通常の一枚指定で赤を切ろうとしたり、ダイヤルが終端に達したりしたら失敗で、キャプテンを替えて再挑戦します。</p>
</section>
<section><h2>照合したルール</h2><div class="bb-sources"><a href="{JP}">Engamesの日本語版</a><a href="{RULES}">Cocktail Gamesの基本ルール（PDF）</a></div></section>
<div class="bb-sources"><a href="{u('games/bomb-busters/')}">作品情報に戻る</a></div>
</div>
</article>""", PATH)
