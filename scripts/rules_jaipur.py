"""An original static guide for the 2020 Japanese Jaipur printing."""
PATH = "guides/rules/jaipur/"
JP = "https://hobbyjapan.games/jaipur/"
RULES = "https://cdn.svc.asmodee.net/production-spacecowboys/uploads/2025/11/Rules-JAIPUR-12x17-Version-EN_BD.pdf"


def render_jaipur_rules(shell, u, asset):
    return shell("ジャイプルの遊び方｜いつ売る？市場の駆け引き",
        "ジャイプル日本語版の詳しい遊び方。市場の交換、ラクダの使い道、品物を今売るかまとめて売るかを図解。2人用・約30分。", f"""
<style>
.ja-bazaar{{max-width:64rem;margin:auto;color:#302637;background:#fff6e8;border:1px solid #b38e80}}
.ja-stall{{position:relative;background:#243450;color:#fff2df;display:grid;grid-template-columns:10fr 12fr;align-items:center}}
.ja-stall div{{padding:clamp(1rem,4.5vw,3.3rem)}}.ja-stall h1{{font-size:clamp(1.87rem,4vw,3.22rem);margin:.45rem 0;color:#fff5df;line-height:1.18}}
.ja-stall h1 span{{font-size:.65em;display:block;margin-top:.38rem}}.ja-stall .ja-sup{{color:#ffbf95;letter-spacing:.12em}}
.ja-art{{display:block;width:100%;height:auto;object-fit:cover}}
.ja-nav{{background:#d4dfda;display:flex;flex-wrap:wrap;gap:0 1.2rem;padding:.1rem clamp(.9rem,4vw,2.1rem)}}
.ja-bazaar a{{color:#193e5f;text-decoration:underline;text-underline-offset:.22em}}.ja-nav a:nth-child(n),.ja-links a{{display:inline-flex;min-height:44px;align-items:center}}.ja-bazaar a:focus-visible{{outline:3px solid #843f31;outline-offset:3px}}
.ja-books{{max-width:49rem;margin:auto;padding:clamp(.9rem,4.5vw,2.65rem)}}.ja-books section{{scroll-margin-top:7rem}}
.ja-books h2{{margin-top:1.65rem;line-height:1.35;color:#382d46;font-size:clamp(1.25rem,3.4vw,1.85rem)}}
.ja-ledger{{margin:1rem 0;background:#fffbef;border:1px solid #ccab93;box-shadow:.22rem .27rem 0 #e3c6a9;padding:clamp(.65rem,3vw,1.4rem)}}
.ja-ledger figcaption{{color:#50384b;font-weight:650}}.ja-routes{{display:grid;grid-template-columns:1fr 1fr;gap:.65rem;padding:0;list-style:none}}
.ja-routes li{{background:#eee5d5;border-top:4px solid #935139;padding:.55rem .75rem}}
.ja-routes li+li{{background:#deebe3;border-color:#3f6b7b}}.ja-routes strong,.ja-routes span{{display:block}}
.ja-deals{{display:grid;grid-template-columns:repeat(3,1fr);gap:.7rem;padding:0;list-style:none}}
.ja-deals li{{background:#f2e8d7;padding:.6rem;border-top:2px solid #a56a4f}}.ja-deals strong{{display:block}}
.ja-links{{display:flex;flex-wrap:wrap;gap:0 1.1rem;border-top:1px solid #ccab93}}
@media(max-width:650px){{.ja-stall{{display:flex;flex-direction:column-reverse;align-items:stretch}}.ja-deals,.ja-routes{{grid-template-columns:1fr}}}}
</style>
<article class="ja-bazaar">
<header class="ja-stall"><div><p class="ja-sup">ふたりの市場帳</p><h1>ジャイプル<span>の遊び方</span></h1><p>早い売り値を取るか、同じ品を集めて大口を狙うか。</p><p>日本語版（2020年の再販版）<br>2人専用・約30分・12歳以上</p></div><img class="ja-art" src="{asset('rules/jaipur-indigo-bazaar.svg')}" width="960" height="480" decoding="async" alt="夕暮れの市場に藍色の布とラクダを描いた挿絵。実物のカード・商品画像ではありません。"></header>
<nav class="ja-nav" aria-label="遊び方の目次"><a href="#ja-market">市場を開く</a><a href="#ja-ledger">今売るか待つか</a><a href="#ja-end">勝敗の決まり方</a></nav>
<div class="ja-books"><section id="ja-market"><h2>市場には、いつも5枚を並べる</h2><p>中央にラクダ3枚を置き、残りを混ぜてそれぞれ5枚配ります。中央に山札から2枚を足し、配られたラクダは手札とは別に自分の群れへ。品物のトークンは、種類ごとに値の高いものを上に置きます。</p>
<p>手番は「取る」か「売る」の片方だけ。取るなら次の3つから一つを選び、手札は手番終了時に7枚まで。群れのラクダは手札に含めません。</p>
<ul class="ja-deals"><li><strong>品物を1枚</strong>空いた所は山札から補充。</li><li><strong>品物を2枚以上</strong>同数を手札や群れから市場へ。同じ種類を取って返す交換はできません。</li><li><strong>市場のラクダ全部</strong>自分の群れへ。空いた所は山札から補充します。品物と同時には取りません。</li></ul></section>
<section id="ja-ledger"><h2>布2枚。売るか、次の布を待つか</h2>
<figure class="ja-ledger"><figcaption>布を2枚持っていて、市場にもう1枚の布がある例。絵柄やトークンの外観は再現していません。</figcaption>
<ol class="ja-routes"><li><strong>今の手番で布を2枚売る</strong><span>布の値札を上から2枚。高い値札が残っていれば先に取れますが、3枚売りのボーナスはなし。</span></li><li><strong>今は3枚目の布を取る</strong><span>この手番では売れません。次に布3枚をまとめて売れれば、布の値札に加えて3枚売りのボーナスが1枚。</span></li></ol></figure>
<p>1回に売るのは1種類だけ。売った枚数分の値札を上から取り、足りなければ残りだけ受け取ります。3枚以上のボーナスは実際に売った枚数で判定します。ダイヤ・金・銀を売るときは最低2枚です。ラクダは売れません。</p></section>
<section id="ja-end"><h2>ラウンドを2回制したら勝ち</h2><p>3種類の品物のトークンがなくなるか、市場を5枚まで補充できなければそのラウンドは終了。群れのラクダが多い人はラクダの5ルピーを受け取ります。同数ならどちらも受け取りません。</p><p>品物・ボーナス・ラクダのルピーを合計し、より多い人が「優秀の証」を取ります。同点はボーナストークンの枚数、次に品物トークンの枚数で比べます。「優秀の証」を先に2枚取ったら勝ちです。</p>
<div class="ja-links"><a href="{JP}">ホビージャパン：日本語版の情報</a><a href="{RULES}">Space Cowboys：公式のルール（英語PDF）</a><a href="{u('games/jaipur/')}">作品情報に戻る</a></div></section></div>
</article>""", PATH)
