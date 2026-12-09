"""Editorial guide to the original Sagrada base game, not the remaster."""
PATH = "guides/rules/sagrada/"
RULES = "https://floodgategames.com/Sagrada/Sagrada-Rules-Floodgate-Games-SA01.pdf"


def render_sagrada_rules(shell, u, asset):
    return shell(
        "サグラダの遊び方｜色と出目が重ならない置き方を図解",
        "サグラダ旧版基本セットの遊び方。最初のダイス、タテ・ヨコと斜めの違い、2人の手番順、得点と1人用ルールを解説。",
        f"""
<style>
.sg-folio{{max-width:67rem;margin:auto;background:#fcf7eb;color:#292639;border:1px solid #c9b38d}}
.sg-glassfront{{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.28fr);background:#1e202d;color:#fff4df}}
.sg-opening{{padding:clamp(1.1rem,4.1vw,3rem);align-self:center;min-width:0}}
.sg-opening h1{{margin:.45rem 0 .72rem;font:800 clamp(2rem,5.3vw,3.75rem)/1.06 Georgia,"Hiragino Mincho ProN","Noto Serif JP",serif;color:#fff3db}}
.sg-opening h1 small{{display:block;margin:.4rem 0;font:inherit;font-size:.4em;line-height:1.45}}
.sg-opening p{{line-height:1.7;margin:.4rem 0}}.sg-kicker{{color:#f1cb86;font-size:.81rem;font-weight:850;letter-spacing:.13em}}
.sg-opening .sg-edition{{border-top:1px solid #786546;padding-top:.67rem;margin-top:.85rem;color:#f8d898;font-size:.91rem}}
.sg-workshop{{margin:0;display:grid;grid-template-rows:minmax(0,1fr) auto}}
.sg-workshop img{{width:100%;height:100%;max-height:425px;min-height:265px;display:block;object-fit:cover;object-position:58% 50%}}
.sg-workshop figcaption{{padding:.42rem .75rem;font-size:.81rem;color:#f0dfbf;background:#2c2935;line-height:1.42}}
.sg-ribbon{{display:flex;flex-wrap:wrap;gap:0 1.25rem;background:#e6d6b4;padding:0 clamp(.85rem,5vw,2.45rem)}}
.sg-folio .sg-ribbon a,.sg-folio .sg-sources a{{display:inline-flex;min-height:44px;align-items:center;color:#422e54;text-underline-offset:.24em}}
.sg-folio a:focus-visible{{outline:2px solid #842e43;outline-offset:3px}}
.sg-reading{{max-width:54rem;margin:auto;padding:clamp(.86rem,4.5vw,2.48rem)}}
.sg-reading section{{scroll-margin-top:7rem;margin:0 0 1.45rem;padding:0 0 1.2rem;border-bottom:1px solid #d8c8a9;min-width:0}}
.sg-reading p,.sg-reading li{{line-height:1.72;margin:.35rem 0}}
.sg-reading h2{{margin:.27rem 0 .55rem;color:#382b48;font:800 clamp(1.32rem,3.7vw,2.02rem)/1.28 Georgia,"Hiragino Mincho ProN",serif}}
.sg-reading h3{{font-size:1.04rem;margin:.72rem 0 .28rem;color:#59384c}}
.sg-order{{margin:.68rem 0;background:#f1e7d0;border-left:4px solid #925147;padding:.48rem .82rem}}
.sg-panel{{margin:.84rem 0 1rem;padding:clamp(.68rem,3vw,1.3rem);background:#242432;color:#fff6e3;border:1px solid #a0815e}}
.sg-caption{{margin:0 0 .62rem;font-size:1.06rem;font-weight:800;color:#ffe0a2;line-height:1.4}}
.sg-check{{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.1fr);align-items:center;gap:clamp(.78rem,3vw,1.4rem)}}
.sg-window{{width:100%;max-width:325px;height:auto;display:block;margin:auto}}
.sg-inspection{{list-style:none;padding:0;margin:0}}.sg-inspection li{{padding:.36rem .58rem;background:#353245;border-left:4px solid #e0a57f;margin:.32rem 0}}
.sg-inspection li:last-child{{border-color:#98ccb9}}.sg-inspection li>strong:first-child{{display:block;color:#ffe2a6}}
.sg-diagonal{{color:#f4e2c3;font-size:.94rem;padding:.3rem 0 0}}
.sg-score{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));padding:0;gap:.48rem;list-style:none}}
.sg-score li{{padding:.53rem .72rem;background:#f0e6cf;border-top:2px solid #95674c;margin:0}}.sg-score strong{{display:block}}
.sg-solo-note{{border-left:4px solid #6c567d;padding:.57rem .72rem;background:#ede5ee;color:#44344d}}
.sg-sources{{display:flex;gap:0 1.2rem;flex-wrap:wrap}}
@media(max-width:680px){{.sg-glassfront{{grid-template-columns:1fr}}.sg-workshop img{{height:clamp(155px,49vw,308px);min-height:0;object-position:60% 47%}}.sg-check{{grid-template-columns:1fr}}.sg-window{{max-width:255px}}.sg-score{{grid-template-columns:1fr}}}}
</style>
<article class="sg-folio">
<div class="sg-glassfront"><header class="sg-opening">
<p class="sg-kicker">光を組む / ガラス工房</p>
<h1>サグラダ<small>遊び方ガイド</small></h1>
<p>隣の青を見て、手に取った青を戻す。置ける色が減るほど、空けておきたい一マスが見えてきます。</p>
<p class="sg-edition">旧版基本セット｜1〜4人・30〜45分</p>
</header><figure class="sg-workshop">
<img class="sg-glazier-art" src="{asset('rules/sagrada-glazier-workshop.webp')}" width="1080" height="720" decoding="async" alt="色ガラスの透過光が仕事台に落ち、窓の一枚だけがまだ空いている工房。商品画像や実際の盤面ではありません。">
<figcaption>色を組む工房のオリジナル挿絵。商品・実際の盤面ではありません。</figcaption>
</figure></div>
<nav class="sg-ribbon" aria-label="遊び方の目次"><a href="#sg-start">準備と手番</a><a href="#sg-neighbor">置き方を図で見る</a><a href="#sg-score">得点と1人用</a></nav>
<div class="sg-reading">
<section id="sg-start"><h2>窓の模様を一つ選ぶ</h2>
<p>各自、秘密の個人目標カードを1枚受け取ります。窓の模様は両面カード2枚の4面から1面を選び、自分の枠に差し込みます。模様に書かれた難しさの数字と同じ数のトークンを受け取ります。共通の道具カード3枚、公開目標カード3枚を表にし、ダイスは袋へ。</p>
<h3>出たダイスから、今使う一つを選ぶ</h3>
<p>ラウンドの最初の人が<strong>人数×2＋1個</strong>を袋から出して振ります。手番では、ダイスを1個取って自分の窓に置く、道具を1枚使う、その両方を好きな順で行う、何もせずパスする、のいずれかです。</p>
<p class="sg-order"><strong>2人なら5個、順番は A → B → B → A。</strong> 全員に手番が来たら、折り返して逆順でもう一手ずつ。残ったダイスはラウンドの欄に移し、次は時計回りで隣の人が最初になります。</p>
<p>道具を使う費用は、その道具にまだトークンが載っていなければ1枚、すでに載っていれば2枚。制約を変える道具は、カードに指定された制約だけを変えます。</p>
</section>
<section id="sg-neighbor"><h2>同じ色・同じ目を、タテヨコに並べない</h2>
<p>最初は窓の端か角。2個目からは、置いたダイスのどれかにタテ・ヨコ・<strong>斜め</strong>で接する空きマスが候補です。そのマスに色や数字の指定があれば合わせ、タテ・ヨコで接するすべてのダイスと色も出目も変えます。</p>
<figure class="sg-panel"><figcaption class="sg-caption">青の2と黄の4。両方の隣に置けるのは？</figcaption>
<div class="sg-check"><svg class="sg-window" viewBox="0 0 248 220" role="img" aria-labelledby="sg-window-title sg-window-desc">
<title id="sg-window-title">タテヨコで接する二つのダイスを見る図</title><desc id="sg-window-desc">点線で囲まれた空きマスの左には青の2、下には黄の4があります。外周は説明用に省略しています。</desc>
<defs><pattern id="sg-stripes" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(36)"><path d="M0 0v8" stroke="#c4e5fb" stroke-width="2" opacity=".33"/></pattern><pattern id="sg-dots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1.1" fill="#523719" opacity=".4"/></pattern></defs>
<rect x="7" y="8" width="234" height="202" rx="7" fill="#201e29" stroke="#987a5b" stroke-width="2"/>
<path d="M17 42h214M17 110h214M17 178h214M83 32v157M154 32v157M17 32v157m214-157v157" fill="none" stroke="#5d5363" stroke-width="2"/>
<path d="M12 32v157m224-157v157" stroke="#997a4d" opacity=".7"/>
<rect x="23" y="49" width="54" height="54" rx="9" fill="#21577f" stroke="#b3daed" stroke-width="2"/><rect x="24" y="50" width="52" height="52" rx="8" fill="url(#sg-stripes)"/>
<rect x="91" y="49" width="55" height="54" rx="8" fill="#37313e" stroke="#ffe0a2" stroke-width="2.5" stroke-dasharray="4 3"/>
<rect x="91" y="117" width="55" height="54" rx="9" fill="#efc361" stroke="#ffeba5" stroke-width="2"/><rect x="92" y="118" width="53" height="52" rx="8" fill="url(#sg-dots)"/>
<g font-family="sans-serif" font-size="15" font-weight="800" text-anchor="middle"><text x="50" y="80" fill="#fff">青 2</text><text x="118" y="81" fill="#ffe6b5">ここ</text><text x="118" y="149" fill="#392814">黄 4</text></g>
<path d="M80 76h9m29 28v11" stroke="#fff1ce" stroke-width="2" stroke-linecap="round"/>
<text x="124" y="199" font-family="sans-serif" text-anchor="middle" font-size="11" fill="#e3cda7">説明用に切り出した窓の一部</text>
</svg><ol class="sg-inspection"><li><strong>青の5：置けない</strong>左の青の2と<strong>色</strong>が同じです。</li><li><strong>緑の2：置けない</strong>左の青の2と<strong>出目</strong>が同じです。</li><li><strong>紫の3：置ける</strong>青の2・黄の4と色も出目も違い、マスの指定もありません。</li></ol></div>
<p class="sg-diagonal">青の2と黄の4は、互いに斜めです。斜めだけで接する場合は、同じ色・同じ出目でも構いません。それでもマス自体の指定は守ります。</p>
</figure>
<p>迷ったときは、隣を埋めると置ける場所が一つしかなくなるマスを先に見る。今は使わない色を、次の一手のために残すのも選択肢です。</p>
</section>
<section id="sg-score"><h2>10ラウンドで、窓の点を数える</h2>
<ul class="sg-score"><li><strong>公開目標</strong>条件を満たした分を加点。行・列で数える目標は、その行・列を埋め切っていることが必要です。</li><li><strong>個人目標</strong>指定色のダイスの出目を、窓の中から足します。</li><li><strong>残したトークン</strong>未使用1枚につき＋1点。</li><li><strong>空きマス</strong>1マスにつき−1点。</li></ul>
<p>合計が最も高い人の勝ちです。同点は個人目標の点、残ったトークンの枚数、最終ラウンドの進行順の逆順で順に判定します。</p>
<h3>1人用は、余ったダイスが相手</h3>
<p class="sg-solo-note">旧版では毎ラウンド4個を振り、終わったら残ったダイスを目を変えずにラウンド欄へ。10ラウンド後、その出目の合計より自分の得点が<strong>高い</strong>と勝ちです。空きは1マス−3点、トークンは使いません。道具や個人目標の準備も対戦時と異なるため、始める前に公式ルールの4ページ目を確認してください。</p>
<p>本稿はFloodgate Games公開の旧版基本セット（第2刷）を基準にしています。現行リマスター版や拡張については、手元の版の説明書をご確認ください。</p>
<div class="sg-sources"><a href="{RULES}">Floodgate Games：旧版公式ルールPDF</a><a href="{u('games/sagrada/')}">作品情報に戻る</a></div>
</section></div></article>""",
        PATH,
    )
