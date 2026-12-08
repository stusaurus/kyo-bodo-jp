"""Independent route-balancing guide for the Hobby Japan base edition."""
PATH = "guides/rules/ticket-ride-europe/"
JP = "https://hobbyjapan.games/ttr_euro/"
PUBLISHER = "https://www.daysofwonder.com/game/ticket-to-ride-europe/"
RULES = "https://cdn.svc.asmodee.net/staging-daysofwonder/uploads/2024/07/721302-T2RE-Rules-JA.pdf#page=1"


def render_ticket_ride_europe_rules(shell, u, asset):
    return shell(
        "チケット・トゥ・ライド ヨーロッパの遊び方｜トンネル・フェリー・駅を図解",
        "ホビージャパンの日本語通常版（2〜5人、30〜60分、13歳以上）。路線を確保する4択、トンネルの追加2枚の例、駅を使える範囲と最終得点を説明。",
        f"""
<style>
.te-journal{{max-width:64rem;margin:auto;background:#f5f1e6;color:#263a45;border:1px solid #c9c3b1;overflow:hidden}}
.te-hero{{margin:0;background:#142736;color:#f4e8d0;min-width:0}}
.te-hero img{{width:100%;height:clamp(168px,29vw,350px);aspect-ratio:3/2;display:block;object-fit:cover;object-position:53% 49%}}
.te-hero figcaption{{padding:.37rem clamp(.9rem,3vw,2rem);color:#f0e5d2;background:#233441;line-height:1.45;font-size:.82rem}}
.te-title{{padding:clamp(1.07rem,4vw,2.45rem) clamp(.88rem,4.4vw,2.65rem);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:1rem;align-items:end;background:#eee7d6}}
.te-label{{color:#5c4a37;font-size:.80rem;font-weight:800;letter-spacing:.12em;margin:0 0 .4rem}}
.te-title h1{{font:800 clamp(1.48rem,3.3vw,2.65rem)/1.24 Georgia,"Hiragino Mincho ProN","Noto Serif JP",serif;color:#203b49;margin:0;overflow-wrap:anywhere}}
.te-title h1 span{{display:inline-block;white-space:nowrap}}
.te-title h1 small{{font:inherit;font-size:.73em;display:block;line-height:1.35;margin-top:.22rem}}
.te-title p:not(.te-label){{margin:.65rem 0 0;line-height:1.66}}
.te-ticket{{margin:0;display:grid;gap:.22rem;border:1px dashed #9a7a50;background:#f8f0dd;color:#493e31;min-width:10rem;padding:.65rem .8rem;font-weight:750}}
.te-menu{{display:flex;flex-wrap:wrap;justify-content:flex-start;column-gap:1.1rem;padding:0 clamp(.9rem,4vw,2.7rem);background:#233947}}
.te-journal .te-menu a,.te-journal .te-sources a{{display:inline-flex;align-items:center;min-height:44px;text-underline-offset:.22em}}
.te-journal .te-menu a{{color:#fff2d8}}.te-journal a:focus-visible{{outline:2px solid #bb7647;outline-offset:3px}}
.te-body{{max-width:52rem;margin:auto;padding:clamp(.84rem,3.7vw,2.18rem)}}
.te-body section{{border-bottom:1px solid #cfc8b7;margin:0 0 1.4rem;padding:0 0 1.17rem;scroll-margin-top:7rem}}
.te-body h2{{margin:.3rem 0 .52rem;font:800 clamp(1.27rem,3.25vw,1.83rem)/1.3 Georgia,"Hiragino Mincho ProN",serif;color:#203b49}}
.te-body h3{{margin:.72rem 0 .32rem;color:#294453;font-size:1.05rem;line-height:1.45}}
.te-body p,.te-body ol,.te-body ul{{line-height:1.7;margin:.40rem 0}}
.te-options{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.4rem .85rem;padding:0;margin:.65rem 0;list-style:none}}
.te-options li{{min-width:0;padding:.54rem .65rem;background:#eee9da;border-left:3px solid #8a7151;margin:0}}
.te-options strong,.te-transcript strong{{display:block;color:#253f4c}}
.te-incident{{margin:1rem 0;background:#e8ece5;border:1px solid #aabdb1;padding:clamp(.7rem,2.5vw,1rem)}}
.te-incident figcaption{{color:#203d46;font-size:1.05rem;font-weight:850;line-height:1.42}}
.te-passage{{width:100%;height:auto;display:block;max-width:29rem;margin:.58rem auto .34rem}}
.te-transcript{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding:0;list-style:none;gap:.56rem}}
.te-transcript li{{margin:0;padding:.55rem;background:#f6f5ed;border-bottom:2px solid #8a6851;min-width:0}}
.te-transcript b{{font-size:.78rem;letter-spacing:.07em;color:#625742}}
.te-key{{background:#f0e3cb;border-left:4px solid #8b5b39;padding:.58rem .7rem;color:#45392d}}
.te-scores{{padding-left:1.2rem}}
.te-sources{{display:flex;flex-wrap:wrap;column-gap:1rem}}.te-journal .te-sources a{{color:#234d60}}
@media(max-width:680px){{.te-title{{grid-template-columns:1fr;gap:.75rem}}.te-ticket{{grid-template-columns:repeat(3,auto);justify-content:space-between;min-width:0;font-size:.95rem}}.te-hero img{{height:clamp(168px,49vw,265px)}}.te-transcript,.te-options{{grid-template-columns:1fr}}}}
</style>
<article class="te-journal">
<figure class="te-hero"><img class="te-night-rail" src="{asset('rules/ticket-ride-europe-night-viaduct.webp')}" width="1080" height="720" decoding="async" alt="夕暮れの石橋を列車が渡り、山のトンネルへ向かうオリジナル挿絵。商品画像や実際の盤面ではありません。"><figcaption>夕暮れの旅を描いたオリジナル挿絵。実際のカードや地図は再現していません。</figcaption></figure>
<header class="te-title"><div><p class="te-label">旅程案内 / 夜行列車</p><h1><span>チケット・トゥ・ライド</span> <span>ヨーロッパ</span><small>遊び方ガイド</small></h1><p>先に狙っていた線路を取られた。回り道をするか、駅を一つ使うか。目的地までの道を、その場で組み直すゲームです。</p></div><p class="te-ticket" aria-label="ホビージャパン日本語通常版の仕様"><span>2〜5人</span><span>30〜60分</span><span>13歳以上</span></p></header>
<nav class="te-menu" aria-label="遊び方の目次"><a href="#te-depart">準備と手番</a><a href="#te-tunnel">トンネルの例</a><a href="#te-routes">フェリーと駅</a><a href="#te-score">終了と点数</a></nav>
<div class="te-body">
<section id="te-depart"><h2>最初に決めるのは、行き先</h2><p>自分の色の列車コマ45個と駅コマ3個を取り、得点マーカーをスタート位置に。列車カードは各4枚を手札にし、残りは山札、上から5枚を表向きに並べます。</p><p>行き先チケットは<strong>長距離1枚＋ふつうのチケット3枚</strong>を配ります。人に見せず、少なくとも2枚を残してください。自分の列車などで両端をつなぐと、最後に点が入ります。つなげなかった手持ちのチケットは減点です。</p>
<h3>手番で選ぶのは、四つのうち一つだけ</h3>
<ol class="te-options"><li><strong>列車カードを引く</strong>表向きの列か山札から、基本は2枚。表向きのSLを取るなら最初の1枚だけです。山札からSLを引いても、通常の1枚として数えます。</li><li><strong>路線を一つ確保する</strong>区間のマスと同じ色・同じ枚数を出して、区間全部に自分の列車コマを置きます。灰色でも複数色を混ぜません。通常の区間ではSLは好きな色の代わりに使えます。</li><li><strong>行き先チケットを引く</strong>山札から3枚取り、少なくとも1枚を手元に残します。後で未達になりそうなら、取らない手もあります。</li><li><strong>まだ駅のない都市に駅を建てる</strong>自分の1、2、3軒目はそれぞれ列車カード1、2、3枚。同じ色をそろえ、SLで代用できます。</li></ol>
<p>列車コマそのものの色と路線に払うカードの色は別。手持ちの路線につながっていない空き区間も確保できます。</p></section>
<section id="te-tunnel"><h2>トンネルは、入口に着いてから必要枚数がわかる</h2>
<figure class="te-incident"><figcaption>紫3枚で始めたトンネル。追加は2枚。</figcaption>
<svg class="te-passage" viewBox="0 0 340 104" role="img" aria-label="立て札の順に、紫3枚を出す、紫・SL・白をめくる、紫とSLに反応して2枚追加する">
<title>トンネルに挑む一手を、三つの標識で示す</title>
<path d="M12 63h316m-316 6h316" fill="none" stroke="#485c60" stroke-width="2.4"/>
<path d="M20 58v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16m18-16v16" stroke="#907c64" stroke-width="1.4"/>
<path d="M142 66V42a29 29 0 0 1 59 0v24" fill="#30474b" stroke="#8d8c71" stroke-width="7"/>
<circle cx="148" cy="48" r="3.8" fill="#bc9bd3"/><circle cx="171" cy="46" r="4" fill="#f2ce8d"/><circle cx="195" cy="48" r="3.6" fill="#faf4de"/>
<g font-size="12" font-weight="800" fill="#233d48" text-anchor="middle">
<text x="57" y="28">紫3枚を出す</text><text x="171" y="92">上から3枚</text><text x="287" y="28">追加2枚</text>
</g></svg>
<ol class="te-transcript"><li><b>01｜入口</b><strong>紫を3枚出す</strong>長さ3の紫のトンネルに挑戦します。</li><li><b>02｜山札から確認</b><strong>紫・SL・白</strong>同じ紫とSLの2枚が反応。白は数えません。</li><li><b>03｜支払うか引き返す</b><strong>紫かSLで、あと2枚</strong>払えば列車を置けます。払わないなら最初の紫は手札に戻りますが、その手番は終了です。</li></ol>
<p>確認でめくった札は、成功・失敗どちらでも捨て札へ。最初にSLだけで挑戦したときは、めくったSLだけを数え、追加もSLで払います。図の標識・区間は説明用です。</p></figure>
<p class="te-key">残りの手札が紫3枚なら、今押さえにいくか、もう一手かけて増やすか。次の人に先を越されるかもしれません。</p></section>
<section id="te-routes"><h2>海を渡るか、借りてつなぐか</h2><h3>フェリーは、SLの印ごとにSLカードが必要</h3><p>灰色でも、SLの印がある分はSLで払います。残りには同色の列車カードを使い、足りない分にSLを代用できます。</p><h3>駅は「隣の他人の路線を、チケット判定に一つ借りる」</h3><p>最後に、建てた都市に接する相手の区間を一つ選びます。同じ駅を使う複数のチケットで、借りる区間を変えることはできません。その線路は自分のものにはならず、最長ルートにも数えません。</p><p class="te-key">2・3人では、同じ二都市を結ぶ<strong>複線は片方だけ</strong>使えます。片方を取られたときは、もう片方に置くのではなく、別の経路や駅を検討します。</p></section>
<section id="te-score"><h2>列車コマが残り2個以下になったら、あと一巡</h2><p>その手番の終了後、合図を出した人も含めて全員がもう1回ずつ動き、終了します。四つの項目を合わせ、得点が最も高い人の勝ちです。</p>
<ul class="te-scores"><li>確保した路線の点。置いた手番に加算します（3マスで4点、6マスで15点、8マスで21点）。</li><li>行き先チケット。完成は加点、未達は記載の点を引きます。</li><li>建てずに残した駅は、1個につき4点。</li><li>自分の列車で作った最長の連続ルートは10点。同じ列車コマを二度数えず、最長が同じ長さなら該当者全員が受け取ります。</li></ul>
<p>ホビージャパンの日本語通常版（2〜5人、30〜60分、13歳以上）を基準にしています。版元の資料では8歳以上ですが、ここでは国内販売元の日本語通常版の表記を採用しています。得点表の6・8マスは日本語版の正誤案内に準拠します。</p>
<div class="te-sources"><a href="{JP}">ホビージャパン：日本語版仕様・正誤</a><a href="{PUBLISHER}">Days of Wonder：公式ルール案内</a><a href="{RULES}">公式ルールPDF（日本語）</a><a href="{u('games/ticket-ride-europe/')}">作品情報に戻る</a></div>
</section></div></article>""",
        PATH,
    )
