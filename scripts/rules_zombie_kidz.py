"""Original Japanese editorial guide, no printed board, components or unlock spoilers."""
PATH = "guides/rules/zombie-kidz/"
JP = "https://suppe.sugorokuya.jp/items/190088"
MAKER = "https://www.scorpionmasque.com/en/zombie-kidz-evolution"
CASES = {"arrive_together": (2, True), "alone": (1, True), "different_gates": (2, False)}

def render_zombie_kidz_rules(shell,u,asset):
    return shell("ゾンビキッズ：進化の封印の遊び方｜ひとりでは校門を閉められない",
    "初めて遊ぶときの基本ルール。ゾンビが増える前に二人で同じ校庭へ。図で校門の閉め方と全員で勝つ条件を確認できます。",
    f"""
<style>
.zk-guide{{--dark:#171c39;--ink:#29263d;--accent:#675084;background:#fbf3dc;color:var(--ink);max-width:70rem;margin:auto;border:1px solid #b99581}}
.zk-guide a{{color:#543973;text-underline-offset:.22em;text-decoration:underline}}.zk-guide a:focus-visible{{outline:3px solid #934c27;outline-offset:3px}}
.zk-cover{{background:var(--dark);color:#fff2ca;padding:clamp(.85rem,4vw,2.75rem) clamp(.9rem,5vw,3.3rem) .85rem}}
.zk-kicker{{font-size:.77rem;font-weight:850;letter-spacing:.12em;color:#e5b985;margin:.1rem 0}}
.zk-guide .zk-cover h1{{font-size:clamp(1.95rem,5.6vw,4.1rem);line-height:1.07;letter-spacing:-.04em;color:#fff3d6;margin:.44rem 0}}
.zk-cover h1 span{{font-size:.56em;display:block;color:#ffe1ab;letter-spacing:.08em;margin-top:.44rem}}
.zk-cover p{{line-height:1.65}}.zk-meta{{display:flex;gap:.35rem 1.05rem;flex-wrap:wrap;border-top:1px solid #746183;font-weight:650;padding:.56rem 0 0;color:#ffdfa0;margin:.55rem 0 0}}
.zk-hero{{margin:0;background:#26213c}}.zk-hero img{{width:100%;height:auto;display:block;aspect-ratio:27/13}}.zk-hero figcaption{{color:#fff3d9;padding:.48rem .8rem;font-size:.83rem}}
.zk-index{{padding:0 clamp(.65rem,4vw,2.2rem);display:flex;flex-wrap:wrap;gap:0 .85rem;background:#ecdcca;border-bottom:1px solid #b99581}}
.zk-guide .zk-index a,.zk-guide .zk-source a{{min-height:46px;display:inline-flex;align-items:center;padding-block:.12rem;font-weight:650}}
.zk-body{{max-width:58rem;margin:auto;padding:clamp(.8rem,4vw,2.6rem)}}
.zk-body > section{{scroll-margin-top:124px;margin:0 0 1.35rem;padding:0 0 1.21rem;border-bottom:1px solid #c9ae96}}
.zk-body .zk-sheet{{border:1px solid #a98477;background:#fff9e9;margin:.7rem 0;padding:.8rem}}
.zk-body h2{{color:#302c53;font-size:clamp(1.2rem,4vw,1.9rem);margin:0 0 .7rem;line-height:1.4}}
.zk-body p,.zk-body li{{font-size:1rem;line-height:1.72}}
.zk-beats{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.48rem;list-style:none;counter-reset:beat;padding:0}}
.zk-beats li{{counter-increment:beat;background:#f3e6cc;border-top:3px solid #745782;padding:.55rem .55rem .62rem;min-width:0}}
.zk-beats li::before{{content:counter(beat,decimal-leading-zero);display:block;font-size:.73rem;color:#5e4673;letter-spacing:.11em;font-weight:900}}
.zk-cases{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.6rem;margin:.6rem 0}}
.zk-case{{padding:.65rem .73rem;background:#fcf3dc;border:1px solid #bba183;min-width:0}}.zk-case[data-zk='arrive']{{background:#e8eddf;border-color:#72816d}}
.zk-case h3{{font-size:1rem;line-height:1.4;margin:0 0 .35rem;color:#302c53}}
.zk-case p{{margin:.32rem 0}}
.zk-people{{display:flex;gap:.26rem;flex-wrap:wrap;margin:.45rem 0 .12rem}}
.zk-people span{{border:1px solid #766380;background:#e7dbdf;border-radius:100%;display:inline-grid;place-items:center;min-width:1.65rem;min-height:1.65rem;color:#452a56;font-weight:800}}
.zk-people span:nth-child(2){{background:#e8ce98;color:#503318;border-color:#825636}}
.zk-result{{font-weight:800;color:#3a2e50}}
.zk-source{{display:flex;gap:0 .95rem;flex-wrap:wrap}}
@media(max-width:650px){{.zk-cases{{grid-template-columns:1fr}}.zk-beats{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
</style>
<article class="zk-guide">
<header class="zk-cover">
<p class="zk-kicker">夕暮れの校門 / 二人でかける鍵</p>
<h1>ゾンビキッズ<span>進化の封印</span></h1>
<p>あの門を閉めたい。でも、先に着いた一人だけでは鍵をかけられない。誰が道を空け、どこで待ち合わせるかを考える協力ゲームです。</p>
<p class="zk-meta"><span>2〜4人</span><span>約15分</span><span>7歳以上</span><span>初回ルール・ネタバレなし</span></p>
</header>
<figure class="zk-hero"><img class="zk-gate-art" src="{asset('rules/zombie-kidz-evening-gate.svg')}" width="1080" height="520" decoding="async" alt="夕暮れの学校の門に向かい、色の違う二本の道筋が合流するオリジナルイラスト。実物の盤や商品画像ではありません。"><figcaption>二本の道が、同じ門で重なる。実物の盤面ではなく、待ち合わせを描いた案内用の絵です。</figcaption></figure>
<nav class="zk-index" aria-label="遊び方の目次"><a href="#zk-start">準備</a><a href="#zk-turn">手番</a><a href="#zk-meet">待ち合わせ</a><a href="#zk-finish">勝敗・次の回</a><a href="#rule-discovery">ほかの入口</a></nav>
<div class="zk-body">
<section id="zk-start"><h2>みんなで、四つの校門に鍵をかける</h2><p>人数に合う面を選び、四つの校庭にゾンビを1体ずつ置きます。残りの4体はボードのそばに一列で待機。全員のヒーローは赤い部屋から始め、ゾンビサイコロと四つの錠前を用意します。初回は進化の封筒を閉じたまま。</p></section>
<section id="zk-turn"><h2>先にゾンビが出る。あとから、自分が動く</h2>
<ol class="zk-beats"><li><strong>出る</strong><br>出た色の部屋へ待機列の先頭から1体。白なら出ません。</li><li><strong>移動する</strong><br>通路でつながった隣のマスへ1歩、またはその場に残ります。</li><li><strong>取り除く</strong><br>自分のいるマスから最大2体を待機列の最後尾へ。</li><li><strong>施錠する</strong><br>同じ校庭に仲間がいたら、まだ開いている門に錠前を置けます。</li></ol>
<p>ゾンビが3体以上いるマスには入れません。サイコロの結果で自分のマスが3体以上になったときは、そこにとどまって退治するのではなく、移動します。2体いる場所への道を早めに空けるか、先に門へ向かうかが悩みどころです。</p></section>
<section id="zk-meet"><h2>二人が同じ校庭に着いて、初めて施錠できる</h2>
<div class="zk-sheet"><p>下は門の条件だけを切り出した図です。丸はヒーロー。実際の盤面やコマではありません。</p>
<div class="zk-cases">
<section class="zk-case" data-zk="arrive"><h3>同じ校庭に二人</h3><div class="zk-people" aria-label="ヒーローAとB"><span>A</span><span>B</span></div><p class="zk-result">鍵をかけられる</p><p>手番の終わりに仲間とハイタッチし、錠前を置きます。</p></section>
<section class="zk-case" data-zk="alone"><h3>一人だけ先に着く</h3><div class="zk-people" aria-label="ヒーローAのみ"><span>A</span></div><p class="zk-result">まだ閉められない</p><p>仲間が同じ門に着くまで、鍵はかかりません。</p></section>
<section class="zk-case" data-zk="split"><h3>二人が別の校庭にいる</h3><div class="zk-people" aria-label="別々の校庭にヒーローAとB"><span>A</span><b>｜</b><span>B</span></div><p class="zk-result">どちらも閉められない</p><p>一人ずつ別の門を任せても、鍵はかかりません。</p></section>
</div></div></section>
<section id="zk-finish"><h2>四つ目の錠前で全員勝ち</h2><p>四つすべてに錠前を置いたら全員の勝利。反対に、色の目が出てゾンビを置かなければならないのに、待機列が空なら全員の負けです。白の目なら、その場では追加しません。</p><p>勝敗に関係なく、遊び終えたら進行表に記録します。指定のところまで進んだときだけ封筒を開けてください。このページでは封筒の中身は紹介しません。</p></section>
<section><h2>確認した資料</h2><p>日本語版の仕様と初回ルールは国内販売元、進化の仕様は原版元でも照合しました。</p><div class="zk-source"><a href="{JP}">すごろくやの日本語版説明</a><a href="{MAKER}">Scorpion Masquéの原版説明</a><a href="{u('games/zombie-kidz/')}">作品情報を見る</a></div></section>
</div></article>""",PATH)
