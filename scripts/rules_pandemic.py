"""The Japanese base game, explained with an original abstract tactics diagram."""
PATH = "guides/rules/pandemic/"
JP = "https://hobbyjapan.games/pandemic_new/"
RULEBOOK = "https://images-cdn.zmangames.com/us-east-1/filer_public/25/12/251252dd-1338-4f78-b90d-afe073c72363/zm7101_pandemic_rules.pdf"
NETWORK = ((3, 3, 1, 0), (3, 3, 2, 1), ((0, 1), (0, 2), (1, 3)), (0, 1))


def render_pandemic_rules(shell, u, asset):
    return shell("パンデミック：新たなる試練の遊び方｜4個目を置かない理由",
        "日本語版の基本セット。1手番の流れ、同じ色のコマが3個ある都市、4つの治療薬と根絶の違いをオリジナル図で解説。",
        f"""
<style>
.pd-guide{{--ink:#152b34;--soft:#f4f2e9;--line:#bccbc3;--signal:#06595e;background:var(--soft);color:var(--ink);max-width:70rem;margin:auto;overflow-wrap:anywhere}}
.pd-guide a{{color:var(--signal);text-decoration:underline;text-underline-offset:.16em}}.pd-guide a:focus-visible{{outline:3px solid #974522;outline-offset:3px;border-radius:3px}}
.pd-cover{{margin:0;position:relative;color:#fff4d9;background:#102e3d;border-top:5px solid #d8aa65}}
.pd-cover img{{width:100%;height:auto;display:block;aspect-ratio:1100/400;object-fit:cover}}
.pd-cover figcaption{{font-size:.77rem;padding:.38rem clamp(.75rem,4vw,2.25rem);color:#dfece7}}
.pd-intro{{padding:clamp(.85rem,4vw,2.1rem);margin-inline:auto;max-width:58rem}}
.pd-intro .pd-eyebrow{{font-size:.79rem;color:#30545c;font-weight:850;letter-spacing:.14em;margin:0 0 .25rem}}
.pd-guide .pd-intro h1{{font-size:clamp(1.5rem,4.5vw,3.05rem);letter-spacing:-.045em;line-height:1.23;color:#153441;margin:.15rem 0 .52rem}}
.pd-intro p{{line-height:1.62;margin:.4rem 0}}.pd-meta{{display:flex;flex-wrap:wrap;gap:.25rem .7rem;color:#145662;font-weight:780;font-size:.9rem}}
.pd-nav{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));background:#dbe9e4;padding:0 .7rem;border-block:1px solid #a6bfb6}}
.pd-guide .pd-nav a,.pd-guide .pd-foot a{{display:inline-flex;align-items:center;min-height:46px;font-weight:720}}
.pd-nav a{{padding:.35rem .42rem}}.pd-body{{max-width:58rem;margin:auto;padding:.65rem clamp(.75rem,4vw,2.2rem) 1.15rem}}
.pd-body section{{scroll-margin-top:115px;padding:.85rem 0 1.1rem;border-bottom:1px solid var(--line)}}
.pd-body h2{{color:#16434a;font-size:clamp(1.18rem,3.3vw,1.75rem);line-height:1.35;margin:.12rem 0 .65rem}}
.pd-body p,.pd-body li{{line-height:1.72;margin:.42rem 0}}
.pd-route{{display:flex;flex-wrap:wrap;list-style:none;padding:0;gap:.3rem}}
.pd-route li{{background:#e2ebe0;border-left:3px solid #267477;padding:.35rem .54rem;font-weight:730}}
.pd-charts{{margin:.8rem 0 .4rem;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.58rem}}
.pd-layout{{background:#123746;color:#f0f4e8;border:1px solid #406b72;padding:.66rem .74rem;min-width:0}}
.pd-layout h3{{font-size:1rem;color:#ffda99;margin:0;line-height:1.4}}
.pd-layout dl{{display:grid;grid-template-columns:1fr 1fr;gap:.3rem .5rem;margin:.48rem 0}}
.pd-layout dl div{{display:flex;align-items:center;gap:.38rem;justify-content:space-between;min-width:0;background:#234952;border:1px solid #5c7980;padding:.23rem .36rem}}
.pd-layout dd{{font-weight:820;font-variant-numeric:tabular-nums;color:#fff1c9;margin:0}}
.pd-layout .pd-new dd{{background:#ffda99;color:#342a28;padding:.01rem .22rem;border-radius:2px}}
.pd-layout p{{font-size:.9rem;line-height:1.48;margin:.32rem 0 0}}.pd-call{{padding:.56rem .68rem;border-left:4px solid #3e797b;background:#e7eee5}}.pd-foot{{display:flex;flex-wrap:wrap;gap:0 .9rem}}
@media(max-width:560px){{.pd-nav{{grid-template-columns:repeat(2,minmax(0,1fr))}}.pd-charts{{grid-template-columns:1fr}}}}
</style>
<article class="pd-guide">
<figure class="pd-cover"><img class="pd-oproom" src="{asset('rules/pandemic-night-operations.svg')}" width="1100" height="400" decoding="async" alt="夜の作戦室。灯りの下に、4色の印と架空の都市を結ぶ線を描いたオリジナルイラスト。公式の盤やカードではありません。"><figcaption>夜明け前の作戦卓。作品のために描いたイメージで、実際の商品やゲーム盤ではありません。</figcaption></figure>
<header class="pd-intro"><p class="pd-eyebrow">作戦記録 / 計画をつなぐ協力ゲーム</p><h1>パンデミック：新たなる試練</h1>
<p>目の前の都市を助けるか、仲間に札を渡して治療薬に近づくか。違う役割の仲間と、今やることと次の人に任せることを決めます。</p>
<p class="pd-meta"><span>2〜4人</span><span>約45分</span><span>8歳以上</span><span>日本語版・基本セット</span></p></header>
<nav class="pd-nav" aria-label="遊び方の目次"><a href="#pd-setup">最初の準備</a><a href="#pd-turn">1手番の流れ</a><a href="#pd-chain">4個目の図解</a><a href="#pd-finish">勝ちと負け</a></nav>
<div class="pd-body">
<section id="pd-setup"><h2>4色の治療薬を目指す。各自の役割は別々</h2><p>アトランタに調査基地と各自のコマを置きます。感染カードを9枚めくり、最初の3都市にコマ3個ずつ、次の3都市に2個ずつ、最後の3都市に1個ずつ置きます。感染率は「2」から。役割と人数に応じた手札（2人は4枚、3人は3枚、4人は2枚）を配ります。</p><p>初回はエピデミックカード4枚。配ったあとの山を4つに分け、それぞれに1枚ずつ混ぜてから重ねます。</p></section>
<section id="pd-turn"><h2>動く・引く・都市の処理。いつもこの順</h2>
<ol class="pd-route"><li>1．最大4アクション</li><li>2．プレイヤー札2枚</li><li>3．感染率の枚数を処理</li></ol>
<p>隣の都市へ移動したり、いる都市のコマを取り除いたりします。治療1回で、通常は選んだ色を1個、発見済みの色ならその都市の同じ色をすべて取り除きます。通常の知識の共有は、同じ都市にいる二人で、その都市と同じ名前の札を渡すか受け取ります。研究員など、役割による例外は役割カードを確認。</p>
<p>エピデミックを引いたら、感染率を1マス進め、感染の山の一番下の札を使います。そのあと、<strong>感染の捨て札だけを混ぜて山の上へ</strong>。カードを引き直しません。手番の最後は感染の山の上から処理します。</p></section>
<section id="pd-chain"><h2>同じ色の4個目は置かない。隣へ広がる</h2><p>AとつながるのはB・C。BはAとDにつながっています。青のコマだけを数え、役割による例外はないとします。</p>
<div class="pd-charts" aria-label="Aの感染札1枚を処理する前と後">
<div class="pd-layout" data-pd="before"><h3>Aの札が出る前</h3><dl><div><dt>A</dt><dd>3個</dd></div><div><dt>B</dt><dd>3個</dd></div><div><dt>C</dt><dd>1個</dd></div><div><dt>D</dt><dd>0個</dd></div></dl><p>Aには4個目を置かず、となりのBでも連鎖が起きます。</p></div>
<div class="pd-layout" data-pd="after"><h3>連鎖の処理が終わったあと</h3><dl><div><dt>A</dt><dd>3個</dd></div><div><dt>B</dt><dd>3個</dd></div><div class="pd-new"><dt>C</dt><dd>2個</dd></div><div class="pd-new"><dt>D</dt><dd>1個</dd></div></dl><p>AからCへ1個。Bは4個目を置かず連鎖し、Dへ1個。<strong>Aには戻りません。</strong></p></div></div>
<p class="pd-call">この札1枚の処理でアウトブレイクはA・Bの2回。同じ札の処理ですでにアウトブレイクした都市には、連鎖で追加しません。先にAとBのどちらを助けられるかで、同じ札が出ても結果が変わります。</p></section>
<section id="pd-finish"><h2>4つ目の治療薬が見つかった瞬間に勝ち</h2><p>調査基地がある都市で、同色の都市カードを通常5枚捨てて治療薬を発見します。科学者は4枚。<strong>4色すべての治療薬</strong>が見つかれば、盤にコマが残っていても、その場で勝ちです。</p><p>治療薬を見つけても、コマは自動では消えません。日本語版の正誤表どおり、発見済みの色で盤上のコマがゼロなら根絶です。根絶していない色は、治療薬があっても新たなコマが置かれます。</p><p>アウトブレイクの記録が最終マスに達する、必要な色のコマを置けない、または手番にプレイヤー札を2枚引けないと、全員の負けです。</p></section>
<section><h2>確認した資料</h2><div class="pd-foot"><a href="{JP}">ホビージャパンの日本語版・正誤表</a><a href="{RULEBOOK}">Z-Man Gamesの原版ルール（PDF）</a><a href="{u('games/pandemic/')}">作品情報を見る</a></div></section>
</div></article>""",PATH)
