"""An original case-file treatment for the Japanese Mysterium Park game."""

PATH = "guides/rules/mysterium-park/"
JP = "https://hobbyjapan.games/mysteriumpark/"
RULES = "https://cdn.svc.asmodee.net/production-libellud/uploads/2022/03/MYST_PARK_RULES_EN_BD.pdf"


def render_mysterium_park_rules(shell, u, asset):
    return shell(
        "ミステリウムパークの遊び方｜幽霊の絵から6晩で推理をつなぐ",
        "ミステリウムパーク日本語版の遊び方。幽霊と霊能者の準備、無実の人物を当てる一手、目撃者、6晩の数え方、最後の2枚をオリジナル図解で説明。",
        f"""
<style>
.mp-case{{max-width:68rem;margin:auto;background:#f5eee2;color:#2e2932;border:1px solid #786066;box-shadow:0 10px 24px #271f2820}}
.mp-cover{{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,.88fr);background:#252234;color:#fff4df}}
.mp-photo{{margin:0;min-width:0;background:#28263b;display:flex;flex-direction:column}}
.mp-photo img{{width:100%;display:block;flex:1;height:100%;min-height:18rem;max-height:24rem;object-fit:cover;object-position:53% 64%}}
.mp-photo figcaption{{padding:.45rem .9rem;background:#30273a;color:#f7e8d4;font-size:.83rem;line-height:1.55}}
.mp-file{{align-self:center;padding:clamp(1.12rem,4vw,2.9rem);border-left:3px double #b6896d}}
.mp-eyebrow{{color:#efbe92;font-size:.83rem;font-weight:800;letter-spacing:.11em;margin:0 0 .45rem}}
.mp-file h1{{margin:.08rem 0 .36rem;font:800 clamp(1.85rem,4.1vw,3.22rem)/1.18 Georgia,"Hiragino Mincho ProN",serif;letter-spacing:.02em;overflow-wrap:anywhere}}
.mp-file h1 small{{display:block;color:#edc59c;font-size:.48em;line-height:1.6;font-weight:700;margin-top:.32rem}}
.mp-lede{{line-height:1.74;margin:.72rem 0}}
.mp-file .mp-facts{{margin:.85rem 0 0;padding-top:.54rem;border-top:1px solid #956f67;display:flex;flex-wrap:wrap;gap:.25rem .82rem;color:#fff2df;font-size:.93rem}}
.mp-nav{{display:flex;flex-wrap:wrap;gap:0 1.1rem;padding:0 clamp(.8rem,4vw,2.2rem);background:#e9d8c6;border-bottom:1px solid #bb9981}}
.mp-case a{{color:#654052;text-underline-offset:.22em}}
.mp-case :is(.mp-nav,.mp-source) a{{min-height:44px;display:inline-flex;align-items:center;text-decoration:underline;font-size:.95rem}}
.mp-case a:focus-visible{{outline:3px solid #97623e;outline-offset:3px}}
.mp-record{{width:min(100%,51rem);margin:auto;padding:clamp(.86rem,4vw,2.5rem)}}
.mp-record section{{padding:.38rem 0 1.15rem;margin:0 0 1.18rem;border-bottom:1px dashed #ad8b7c;scroll-margin-top:7rem}}
.mp-record h2{{font:800 clamp(1.34rem,3vw,2.12rem)/1.34 Georgia,"Hiragino Mincho ProN",serif;color:#5a353f;margin:.36rem 0 .45rem}}
.mp-record h3{{font-weight:830;margin:.63rem 0 .27rem;color:#503443}}
.mp-record p,.mp-record li{{line-height:1.78;margin:.34rem 0}}
.mp-cut{{margin:.84rem 0 1rem;border:1px solid #ad8b7c;background:#f8e9d6;padding:clamp(.68rem,3vw,1.1rem)}}
.mp-cut figcaption{{font-size:1.12rem;font-weight:850;color:#5a3644;line-height:1.5}}
.mp-frame{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:.65rem;margin:.8rem 0 .58rem}}
.mp-clue{{background:#312c40;color:#fff3d8;padding:.65rem;border-left:3px solid #c9a46f;min-width:0}}
.mp-clue svg{{width:100%;height:auto;display:block;max-width:14rem;margin:.22rem auto}}
.mp-pairings{{display:grid;gap:.38rem;align-content:center;min-width:0}}
.mp-pairings article{{padding:.55rem .7rem;background:#fff9e9;border:1px solid #b18e7e}}
.mp-pairings article[data-solution]{{background:#e7e7d6;border:2px solid #647568;color:#313d36}}
.mp-pairings b{{display:block}}
.mp-pairings small{{font-size:.91rem}}
.mp-margin{{border-left:3px solid #916359;background:#ede0d3;padding:.55rem .72rem;color:#3e2e36}}
.mp-nights{{display:flex;flex-wrap:wrap;gap:.35rem;margin:.73rem 0;padding:0;list-style:none}}
.mp-nights li{{min-width:2.3rem;text-align:center;padding:.22rem .45rem;background:#43364a;color:#fff1d9;border-bottom:2px solid #d4a377;font-weight:800}}
.mp-final{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.45rem;list-style:none;padding:0}}
.mp-final li{{padding:.52rem;background:#fff8e8;border-top:3px solid #86636f}}
.mp-final li b,.mp-final li span{{display:block}}
.mp-source{{display:flex;flex-wrap:wrap;column-gap:.85rem}}
@media(max-width:730px){{.mp-cover{{grid-template-columns:1fr}}.mp-photo img{{min-height:0;height:clamp(170px,54vw,308px);flex:auto}}.mp-file{{border-left:0;border-top:3px double #b6896d}}}}
@media(max-width:510px){{.mp-frame{{grid-template-columns:1fr}}.mp-final{{grid-template-columns:1fr}}.mp-final li{{margin:0}}}}
</style>
<article class="mp-case">
<div class="mp-cover">
<figure class="mp-photo"><img class="mp-lantern-art" src="{asset('rules/mysterium-park-closing-time.webp')}" width="1080" height="720" decoding="async" alt="閉園後の移動遊園地。幕とランタンの奥に、夜の観覧車がかすかに見える。商品やカードの画像ではありません。"><figcaption>閉園後の裏通りを描いたオリジナル挿絵。実際のカード・盤面とは異なります。</figcaption></figure>
<header class="mp-file">
<p class="mp-eyebrow">閉園後の調査記録 / 絵だけで渡す手がかり</p>
<h1>ミステリウムパーク<small>遊び方ガイド</small></h1>
<p class="mp-lede">一枚の絵を見て、一人は「光」、もう一人は「雨」と読む。幽霊はどちらとも言えないまま、次の一枚で伝え直します。</p>
<p class="mp-facts" aria-label="日本語版仕様"><b>2〜6人</b><b>10歳以上</b><span>公式目安 約28分</span></p>
</header></div>
<nav class="mp-nav" aria-label="遊び方の目次"><a href="#mp-roles">準備と役割</a><a href="#mp-clue">絵の読み方</a><a href="#mp-nights">判定と6晩</a><a href="#mp-finale">最後の答え</a></nav>
<div class="mp-record">
<section id="mp-roles"><h2>幽霊と霊能者で、見えている情報が違う</h2>
<p>園長の失踪を追う協力ゲームです。<strong>幽霊は1人</strong>、ほかは霊能者。人物カードを9枚、盤に表向きで並べます。幽霊はプロットカード3枚を引き、1人で最初の1枚を見ます。幻視カードを7枚、交換用のチケットトークンを3個持ちます。</p>
<p>各霊能者は色を選び、対応する直感駒と無実トークンを取ります。プロット上の色と盤のマスを対応させると、<strong>どの霊能者がどの人物を無実にするか</strong>が幽霊だけに分かります。使っていない色は無視します。</p>
</section>
<section id="mp-clue"><h2>絵に描いてあるものが、答えそのものとは限らない</h2>
<p>幽霊はまだ答えを見つけていない霊能者を一人選び、幻視カードを1枚以上、表向きで渡して手札を7枚に戻します。必要な人全員に渡したら、霊能者はそれぞれ直感駒を置きます。相談は自由ですが、幽霊は言葉や身ぶりでヒントを足せません。</p>
<figure class="mp-cut"><figcaption>ランタンと水たまり。どちらを手がかりに読む？</figcaption>
<div class="mp-frame"><div class="mp-clue">
<svg viewBox="0 0 160 94" aria-hidden="true"><path d="M13 71Q42 57 74 76t72 3l5 10H9Z" fill="#4f7b7c"/><path d="M31 77q20-7 38 2m41 3h28" stroke="#adc7bb" fill="none" stroke-width="2.5" stroke-linecap="round"/><path d="M86 30 142 55 86 67Z" fill="#e6a158" opacity=".68"/><path d="M56 19q-1-14 11-14 12 0 12 14M53 23h31v48H53Z" fill="#9b653b" stroke="#f0c792" stroke-width="3"/><path d="M60 31h18v31H60Z" fill="#ffcc77"/><path d="M62 68h16" stroke="#6d3f30" stroke-width="3"/></svg>
<strong>幽霊から届いた絵の例</strong><p>ランタンの光と、足もとの水たまり。</p></div>
<div class="mp-pairings"><article data-solution><b>照明係</b><small>「光」に注目するとつながる。この例で無実と分かる人。</small></article><article><b>雨具屋</b><small>「水たまり」に注目するとこちらも自然。でも、この例では違う。</small></article></div></div>
<p>画面の絵と人物は説明用の創作です。実際のカードではありません。</p>
</figure>
<p>ここで選ぶのは<strong>犯人ではなく、今回無実にする人物</strong>です。答えを決めるのは直感駒の持ち主。複数の人が同じカードを選ぶこともできますが、それぞれの正解は別です。</p>
</section>
<section id="mp-nights"><h2>人物と場所の調査で、全部で6晩</h2>
<p>全員が選び終えたら判定します。まず目撃者のマスに駒があれば、そのカードを取り除きます。そこにいた人は別のカードを選び直し、その後で他の人も選び直せます。それから通常の正誤を確かめます。</p>
<p>当てた人は該当カードを除き、そのマスに無実トークンを置きます。幻視も捨てます。外した人は幻視を持ち越し、次の晩に絵を足してもらいます。幽霊はチケットを1個使うたび、手札から最大7枚を同じ枚数だけ引き直せます。</p>
<ol class="mp-nights" aria-label="人物と場所で共用する6晩"><li>1晩</li><li>2晩</li><li>3晩</li><li>4晩</li><li>5晩</li><li>6晩</li></ol>
<p class="mp-margin">全員が人物を当てたら次の晩に場所へ。場所カード9枚と新しいプロットカードを使います。<strong>場所からまた6晩になるわけではありません。</strong> 6晩目までに場所も全員が当てれば最終推理へ。間に合わなければ全員の負けです。</p>
<p>各調査の終わりに残す候補は、プロットの<strong>色も目撃者の印もない3マス</strong>に対応するカードです。色を使っていない無実マスも、最後の候補にはしません。</p>
</section>
<section id="mp-finale"><h2>最後の絵は2枚。答えるのは一組だけ</h2>
<p>人物3枚と場所3枚をそれぞれ混ぜ、列ごとに人物と場所を一組にします。幽霊は3枚目のプロットカードにあるローマ数字だけを見て正解の列を確認します。</p>
<ul class="mp-final" aria-label="独立した例：最終回答は人物と場所の組で選ぶ"><li><b>Ⅰの組</b><span>園芸係と作業小屋</span></li><li><b>Ⅱの組</b><span>楽団員と待合室</span></li><li><b>Ⅲの組</b><span>修理職人と裏通り</span></li></ul>
<p>幽霊は<strong>人物に結びつく絵1枚、場所に結びつく絵1枚</strong>を選び、混ぜてから全員に見せます。どちらが人物の絵かは伝えません。霊能者は相談し、列を一つ選びます。意見が割れたら投票でき、同数なら話し合い直します。正解なら全員の勝ち。やり直しはありません。</p>
<p>2〜3人も基本のルールで遊べます。慣れたら公式ルールの変則で、霊能者役の人がそれぞれ2人分を担当できます。</p>
<div class="mp-source"><a href="{JP}">ホビージャパン：日本語版の仕様</a><a href="{RULES}">Libellud：公式ルールPDF（英語）</a><a href="{u('games/mysterium-park/')}">作品情報に戻る</a></div>
</section></div></article>""",
        PATH,
    )
