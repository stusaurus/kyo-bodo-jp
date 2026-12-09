"""Editorial rule guide for the July 2022 Hobby Japan edition."""
PATH = "guides/rules/cat-in-the-box/"
JP = "https://hobbyjapan.games/catinthebox/"
RULEBOOK = "https://pegasus.de/en/NetiMedia/download?mediaId=018e5c292d3f719e9d77ce91e92817b9"
# Original 3-person scene, not copied from a scoring example in either rulebook.
TRICK = (("A", "青", 3), ("B", "黄", 5), ("C", "青", 4))
EARLIER = (("青", 5),)
PARADOX = ((2, 5), ("黄", "緑"), (("黄", 2), ("黄", 5), ("緑", 2), ("緑", 5)))


def render_cat_box_rules(shell, u, asset):
    trace = "".join(f'<tr data-cbx-seat="{seat}"><th scope="row">{seat}</th>'
                    f'<td><span data-cbx-color="{color}">{color}</span> {number}</td></tr>'
                    for seat, color, number in TRICK)
    return shell("キャット・イン・ザ・ボックスの遊び方｜同じ数字でも、色で勝敗が変わる",
        "ホビージャパンの2022年版。色を宣言する1手、出せなくなるパラドックス、予想の得点と2人用の違いを独自の図で解説。",
        f"""
<style>
.cbx-guide{{--ink:#24333d;--paper:#f8f4eb;--accent:#315269;--trim:#cfc1a9;--deep:#102732;color:var(--ink);background:var(--paper);max-width:69rem;margin:auto;overflow-wrap:anywhere}}
.cbx-guide a{{color:#245368;text-decoration:underline;text-underline-offset:.18em}}.cbx-guide a:focus-visible{{outline:3px solid #984a2e;outline-offset:3px;border-radius:3px}}
.cbx-hero{{position:relative;background:#152831;color:#fbecd2;border-radius:16px 16px 0 0;overflow:hidden}}
.cbx-vista{{margin:0;grid-area:1/1;position:relative;background:#122330;color:#ebdabc}}
.cbx-vista img{{display:block;width:100%;height:auto;aspect-ratio:1080/500;object-fit:cover}}
.cbx-vista figcaption{{padding:.32rem .9rem .48rem;font-size:.78rem;line-height:1.46;color:#dbdfd7}}
.cbx-opening{{padding:clamp(.85rem,3.4vw,2.35rem);background:linear-gradient(125deg,#152d36,#203741);text-align:left}}
.cbx-opening .cbx-kicker{{color:#e3c68f;letter-spacing:.12em;font-size:.78rem;font-weight:720;margin:0 0 .46rem}}
.cbx-guide .cbx-opening h1{{color:#fff0d6;font-size:clamp(1.45rem,4.2vw,3rem);letter-spacing:-.045em;line-height:1.18;margin:0 0 .65rem}}
.cbx-opening p{{margin:.45rem 0;line-height:1.65}}.cbx-meta{{display:flex;flex-wrap:wrap;gap:.2rem .65rem;color:#f8d294;font-weight:750;font-size:.88rem}}
.cbx-route{{display:flex;flex-wrap:wrap;column-gap:1.05rem;background:#e6dfd4;padding:.05rem .8rem;border-block:1px solid var(--trim)}}
.cbx-guide .cbx-route a,.cbx-guide .cbx-source a{{display:inline-flex;align-items:center;min-height:46px;padding:.18rem .2rem;font-weight:730;font-size:.9rem}}
@media(max-width:359px){{.cbx-route{{display:grid;grid-template-columns:1fr 1fr;column-gap:.55rem}}}}
.cbx-body{{max-width:59rem;margin:auto;padding:.55rem clamp(.8rem,3.4vw,2rem) 1.25rem}}
.cbx-body section{{scroll-margin-top:120px;border-bottom:1px solid var(--trim);padding:1rem 0}}
.cbx-body h2{{color:#243e48;font-size:clamp(1.2rem,3.15vw,1.8rem);line-height:1.38;margin:0 0 .63rem}}
.cbx-body p,.cbx-body li{{margin:.45rem 0;line-height:1.7}}
.cbx-ledger{{display:grid;grid-template-columns:.94fr 1fr;gap:.85rem;background:var(--deep);color:#f7eee0;border-radius:11px;padding:.85rem;margin:.78rem 0}}
.cbx-ledger table{{border-collapse:collapse;width:100%;margin:.15rem 0;color:#f7eee0}}
.cbx-ledger caption{{font-size:.96rem;font-weight:800;text-align:left;color:#ffdaa2;margin-bottom:.35rem}}
.cbx-ledger th,.cbx-ledger td{{border-bottom:1px solid #56717c;line-height:1.5;padding:.35rem .47rem;text-align:left}}
.cbx-ledger [data-cbx-color]{{display:inline-flex;justify-content:center;min-width:2em;border-radius:.3rem;padding:.04rem .25rem;font-weight:800}}
.cbx-ledger [data-cbx-color="青"]{{background:#9bd2eb;color:#132f44}}.cbx-ledger [data-cbx-color="黄"]{{background:#f1d182;color:#302511}}
.cbx-ledger .cbx-side{{padding:.5rem .57rem;border:1px solid #56717c;border-radius:.55rem}}
.cbx-ledger .cbx-side h3{{color:#ffdaa2;margin:0;font-size:1rem;line-height:1.42}}
.cbx-ledger .cbx-side p{{font-size:.93rem;line-height:1.53}}
.cbx-call{{border-left:4px solid #406d68;background:#e2e7de;padding:.57rem .75rem}}
.cbx-source{{display:flex;flex-wrap:wrap;gap:0 .76rem}}
@media(min-width:760px){{.cbx-hero{{display:grid;grid-template-columns:1.36fr 1fr;align-items:stretch}}.cbx-vista{{grid-area:auto}}.cbx-vista img{{height:calc(100% - 2.4rem);min-height:17rem;aspect-ratio:auto;object-position:54% center}}.cbx-opening{{align-content:center}}}}
@media(max-width:560px){{.cbx-ledger{{grid-template-columns:1fr}}}}
</style>
<article class="cbx-guide">
<header class="cbx-hero">
 <figure class="cbx-vista"><img class="cbx-art" src="{asset('rules/cat-box-night-window.svg')}" width="1080" height="500" decoding="async" alt="四つの色の灯りと、観測窓に映る一匹の猫。このページのために描いた絵で、公式のカードや盤ではありません。"><figcaption>夜の観測窓。作品をイメージして描いた絵で、実際の商品ではありません。</figcaption></figure>
 <div class="cbx-opening"><p class="cbx-kicker">観測記録 / 選んだ色が、次の手を変える</p><h1>キャット・イン・ザ・ボックス</h1><p>手札の「5」は、出すまで何色でもありえます。でも、さっき誰かが出した「青の5」は、もう使えない。今ほしい勝ちと、次に残したい色のどちらを選びますか。</p>
 <div class="cbx-meta"><span>2〜5人</span><span>約30分</span><span>13歳以上</span><span>ホビージャパンの2022年版</span></div></div>
</header>
<nav class="cbx-route" aria-label="詳しい遊び方の目次"><a href="#cbx-setup">準備と予想</a><a href="#cbx-trick">1手の図解</a><a href="#cbx-paradox">出せないとき</a><a href="#cbx-score">得点・2人用</a></nav>
<div class="cbx-body">
<section id="cbx-setup"><h2>何回取るかを、札を出す前に決める</h2>
<p>人数に合う札・研究ボードの面を選びます。2人・4人では観測済みの目印を置くので、対応する面と初期配置を説明書で確認してください。各自のボードの色欄には、自分の目印を一つずつ置きます。</p>
<p>手札を受け取ったら、各自1枚を伏せてこのラウンドから外します。3〜5人では、自分が何回の勝負（トリック）に勝つかをボードに記録します。2人用に勝つ回数の予想はありません。</p></section>
<section id="cbx-trick"><h2>青の5はすでに出た。黄の5なら出せる</h2>
<p>先頭のAが青の3を宣言。Bの手札に5があり、研究ボードの<strong>青の5にはすでに目印</strong>があります。この一手では黄の5が空いていて、Bはまだ黄を使えます。Bは黄の5として出し、その場所に目印を置きました。</p>
<div class="cbx-ledger" aria-label="3人が順番に宣言した色と数字">
<table><caption>この回に出した札</caption><thead><tr><th scope="col">順番</th><th scope="col">宣言した色と数字</th></tr></thead><tbody>{trace}</tbody></table>
<div class="cbx-side"><h3>黄を出すと、自分の青は閉じる</h3><p>先頭の色と違う色を宣言したBは、自分のボードの青の目印を外します。次に青のマスが空いていても、このラウンド中、Bだけは青を宣言できません。</p></div>
</div>
<p class="cbx-call"><strong>この回を取るのはC。</strong>赤が出なかったので、先頭と同じ青の3と青の4を比べます。黄の5は数字が大きくても勝ちません。赤が出ていれば赤の中で最大の数字が勝ち、取った人が次の回の先頭です。</p>
<p>先頭は基本的に赤を宣言できません。すでに赤が宣言されているか、手札のどの札も赤以外では出せない場合が例外です。どの色でも、自分の目印が残り、その色と数字の場所が空いていることが必要です。</p></section>
<section id="cbx-paradox"><h2>1枚が出せないだけでは、パラドックスではない</h2>
<p>手札が2と5、自分に残る色は黄と緑だけ。黄の2・黄の5・緑の2・緑の5がすべて埋まっていたら、出せる札はありません。ほかの札や色で合法な手が一つでもあれば、その手を出します。</p>
<p>本当に出せないときは手札を見せ、今の勝負を打ち切ります。今の回は誰も取らず、そこまで研究ボードに置いた目印は残します。何も起きなければ、手札が1枚残ったところでラウンドを終えます。</p></section>
<section id="cbx-score"><h2>取った回数と、つなげた目印は別に数える</h2>
<p>取った勝負1回につき1点。3〜5人では、予想と取った回数が同じなら、研究ボードで上下左右につながる自分の目印のうち、いちばん大きいまとまりを1個1点で加えます。斜めはつながりません。パラドックスを出した人は取った回数がそのままマイナス点になり、追加点はありません。</p>
<p>2人では10枚ずつ配ったあとの中央の5枚から3枚を公開します。各数字の緑に、重なった数字は黄、さらに重なる場合は青にも説明書どおり目印を置きます。予想をせず、取った勝負が4回以下なら追加点の対象です。パラドックスを出した場合は追加点なし。</p>
<p>ラウンドの最初を全員が1回ずつ務めたら終了。合計点が最も高い人の勝ちです。次のラウンドでは、ホビージャパンの明確化どおり、各自のボードの4色の欄にも目印を戻します。</p></section>
<section><h2>確認した資料</h2><div class="cbx-source"><a href="{JP}">ホビージャパンの版情報・ルール明確化</a><a href="{RULEBOOK}">出版社公開の英語ルール（PDF）</a><a href="{u('games/cat-in-the-box/')}">作品情報を見る</a></div></section>
</div></article>""", PATH)
