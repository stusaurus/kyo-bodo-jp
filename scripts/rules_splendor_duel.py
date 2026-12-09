"""2022 base Japanese edition only; original lapidary art and schematic."""
PATH="guides/rules/splendor-duel/"
JP="https://hobbyjapan.games/splendor_duel/"
RULE="https://cdn.svc.asmodee.net/production-asmodeees/uploads/2023/06/SCSPL2P01ES_Rules.pdf"

def render_splendor_duel_rules(shell,u,asset):
    return shell("宝石の煌き：デュエルの遊び方｜斜めの一列と三つの勝ち筋",
    "2人専用のデュエル基本セット。続いた一列から宝石を取る例と、20点・王冠10個・同色10点の勝ち筋を図解。",f"""
<style>
.sd-page{{max-width:64rem;margin:auto;background:#faf3e7;border:1px solid #c49d7a;color:#252d34}}
.sd-lapidary{{position:relative;isolation:isolate;display:grid;min-height:24rem;align-items:end;background:#172633;color:#fcf1de;overflow:hidden}}
.sd-lapidary>.sd-art{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:65% 45%;z-index:-2}}
.sd-lapidary::after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,#101a26 2%,#151f2ce8 36%,#17243306 85%)}}
.sd-hero-text{{max-width:28rem;padding:clamp(1rem,5vw,3.8rem)}}.sd-lapidary h1{{font-size:clamp(1.4rem,4.2vw,2.9rem);line-height:1.22;color:#fff4dc;margin:.3em 0}}
.sd-lapidary h1 span{{display:block;font-size:.7em;margin-top:.16em}}
.sd-kicker{{font-weight:780;letter-spacing:.12em;font-size:.73rem;color:#815335}}.sd-lapidary .sd-kicker{{color:#f9c991}}
.sd-nav,.sd-sources{{display:flex;flex-wrap:wrap;gap:0 1.25rem;padding:0 clamp(.8rem,4vw,2.1rem);background:#eae1d5}}
.sd-nav a,.sd-sources a{{display:inline-flex;align-items:center;min-height:44px;color:#35545a;font-weight:750;text-underline-offset:.21em}}
.sd-nav a:nth-child(3){{display:inline-flex}}.sd-page a:focus-visible{{outline:3px solid #965633;outline-offset:2px}}
.sd-body{{padding:clamp(.85rem,4vw,2.7rem)}}.sd-body p,.sd-body li{{line-height:1.65}}.sd-body section{{scroll-margin-top:7rem}}.sd-body h2{{font-size:clamp(1.16rem,3.6vw,1.95rem);line-height:1.35;margin-top:1.2em}}
.sd-sketch{{display:grid;grid-template-columns:auto minmax(0,1fr);gap:1rem;align-items:center;border-top:2px solid #926949;border-bottom:1px solid #bca489;padding:1rem 0}}
.sd-board{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.28rem;width:12.2rem;max-width:100%;background:#243a45;border:5px solid #80604b;padding:.4rem;margin:0}}
.sd-board span{{min-width:0;aspect-ratio:1;display:grid;place-items:center;color:#eef3e0;background:#355561;border:1px solid #6b8a85;font-weight:760;font-size:.74em}}
.sd-board .sd-route{{background:#1a625f;border:2px solid #fee2a3}}.sd-board .sd-block{{background:#695438;color:#fff3cb}}
.sd-notes{{display:grid;gap:.55rem}}.sd-notes p{{margin:0}}.sd-notes strong{{display:block;color:#70482f}}
.sd-wins{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.65rem;margin:1.2rem 0}}
.sd-wins div{{background:#304c55;color:#f9eddd;padding:.8rem;border-bottom:4px solid #bc8b62}}.sd-wins strong{{font-size:1.5rem;display:block;color:#ffe1a5}}
.sd-sources{{margin-top:1.5rem;background:transparent;border-top:1px solid #bca489;padding:0}}
@media(max-width:660px){{.sd-lapidary{{min-height:0;display:flex;flex-direction:column-reverse;align-items:stretch}}.sd-lapidary>.sd-art{{position:static;height:auto;z-index:auto;aspect-ratio:2/1}}.sd-lapidary::after{{display:none}}.sd-hero-text{{padding:1rem}}.sd-sketch{{grid-template-columns:1fr}}.sd-wins{{grid-template-columns:1fr}}.sd-wins div{{display:grid;grid-template-columns:4.8rem 1fr;align-items:center;gap:.5rem}}}}
</style>
<article class="sd-page">
<header class="sd-lapidary"><div class="sd-hero-text"><p class="sd-kicker">競い合う二人の宝石工房</p><h1>宝石の煌き：デュエル<span>の遊び方</span></h1><p>取った宝石だけでなく、残した一列が相手の手になる。</p><p>2022年日本語版・基本セット<br>2人専用・約30分・10歳以上</p></div><img class="sd-art" src="{asset('rules/splendor-duel-cutter.svg')}" width="960" height="480" decoding="async" alt="研磨台の原石を斜めに光が横切る宝石工房。カードや製品を描いた画像ではありません。"></header>
<nav class="sd-nav" aria-label="遊び方の目次"><a href="#sd-turn">手番の流れ</a><a href="#sd-line">斜めの一手を図で見る</a><a href="#sd-win">三つの勝ち筋</a></nav>
<div class="sd-body"><section id="sd-turn"><h2>同じ盤から宝石を取り、二人で競う</h2><p>宝石カードはレベル別に混ぜ、レベル1から順に5枚・4枚・3枚を並べます。25個のトークンは中央から渦巻き順に置き、王侯カード4枚と特権の巻物3つを出します。先手を無作為に決め、後手が巻物を1つ取ります。</p>
<p>自分の手番では、必要に応じて「巻物を使う、盤を補充する」の順に、一方または両方を行ってから、次のうち一つを行います。盤を補充すると相手が巻物を一つ取り、どの必須行動もできないときは補充を行います。</p>
<ol><li><strong>トークンを取る：</strong>続いた一列から宝石・真珠を1〜3個。</li><li><strong>カードを予約する：</strong>盤から金を1個取ってカードを1枚予約。金がない、またはすでに3枚予約しているときはできません。</li><li><strong>カードを購入する：</strong>公開札か自分の予約札を1枚選びます。すでに持っている同色のボーナス分だけ支払いが軽くなり、金は宝石や真珠の代わりに使えます。購入したカードに能力があれば解決します。</li></ol></section>
<section id="sd-line"><p class="sd-kicker">架空の盤面・5×5の一部を抜き出した模式図</p><h2>赤・真珠・緑は斜めに取れる。金と空きは飛び越せない</h2>
<figure class="sd-sketch"><div class="sd-board" role="img" aria-label="上段は赤、金、青。中段は白、真珠、空き。下段は黒、白、緑。左上から右下の赤、真珠、緑がつながる。">
<span class="sd-route">赤</span><span class="sd-block">金</span><span>青</span><span>白</span><span class="sd-route">真珠</span><span class="sd-block">空き</span><span>黒</span><span>白</span><span class="sd-route">緑</span>
</div><figcaption class="sd-notes"><p><strong>取れる：赤・真珠・緑</strong>左上から右下へ途切れずに続く斜めの列です。</p><p><strong>取れない：上段の赤と青</strong>間にある金を飛び越せません。空きマスを挟む場合も同じです。</p></figcaption></figure>
<p>縦・横・斜めの一直線なら、1個だけ、隣り合う2個だけでもかまいません。同じ色のトークンを3個、または真珠を2個取ったときは相手が特権の巻物を1つ取ります。手番の終わりにトークンが10個を超えていたら、10個になるよう袋に戻します。</p></section>
<section id="sd-win"><h2>手番の最後に、どれか一つで勝ち</h2><div class="sd-wins"><div><strong>20点</strong>威信ポイントの合計</div><div><strong>王冠10個</strong>カードに示された王冠の合計</div><div><strong>同色10点</strong>同じ色のボーナスを持つカードの威信ポイントの合計</div></div>
<p>王冠が3個目、6個目に達したときは、それぞれ王侯カードを1枚取ります。同色10点の条件に、色のボーナスがないカードの点は足しません。三つ全部をそろえる必要はなく、手番の終わりにいずれかを満たすとその場で勝ちです。</p>
<p>通常版『宝石の煌き』や拡張『偽造者』とは別です。カードごとの能力は基本セットの説明書を参照してください。</p>
<div class="sd-sources"><a href="{JP}">ホビージャパン 日本語版の作品情報</a><a href="{RULE}">版元公式ルール（スペイン語PDF）</a><a href="{u('games/splendor-duel/')}">作品情報に戻る</a></div></section></div></article>""",PATH)
