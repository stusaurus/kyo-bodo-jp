"""Independent editorial diagrams for the Möbius/Zoch Pig 10 edition."""
from pathlib import Path

PATH = "guides/rules/pig-10/"
JP = "https://mobiusgames.shop-pro.jp/?pid=145076352"
PDF = ("https://pim.simba-dickie.com/Product/Zoch/Smart%20%26%20Small/601105052%20Pig%2010/"
       "099%20Middleware%20%28Import%20only%29/601105052_Pig10_Rules-online_DE-EN.pdf")

ART = (Path(__file__).resolve().parents[1] / "assets/rules/pig10-market-rail.svg").read_text().replace('xmlns="http://www.w3.org/2000/svg"', 'xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"', 1)

CSS = """
.p10-guide{--ink:#223b31;--pine:#163d31;--linen:#fff8e7;--amber:#edd193;--rust:#914630;max-width:1060px;margin:13px auto 64px;padding:0 clamp(11px,3vw,28px);color:var(--ink);line-height:1.72}
.p10-guide *{box-sizing:border-box}.p10-guide :is(p,h1,h2,h3,figure,dl,dd){margin:0}.p10-guide a{text-underline-offset:.19em;color:#255a44}.p10-guide a:focus-visible{outline:3px solid #98472f;outline-offset:3px}
.p10-cover{display:grid;grid-template-columns:1.14fr 1fr;background:var(--pine);color:var(--linen);border-bottom:6px solid #b77c52;min-height:250px;overflow:hidden}
.p10-copy{align-content:center;padding:clamp(19px,4vw,38px)}.p10-kicker{display:block;font-size:.79rem;font-weight:800;letter-spacing:.11em;color:#744331}.p10-cover .p10-kicker{color:#f5cc8b}
.p10-cover h1{font:800 clamp(30px,5vw,56px)/1.18 system-ui,sans-serif;letter-spacing:.01em;margin:7px 0 12px}.p10-facts{display:flex;flex-wrap:wrap;gap:2px 13px;color:#f9dea7;margin-top:10px!important;font-weight:770}.p10-facts span{white-space:nowrap}
.p10-art{min-width:0;position:relative}.p10-art svg{display:block;width:100%;height:100%;object-fit:cover;object-position:64% 55%}.p10-art figcaption{position:absolute;right:0;bottom:0;max-width:100%;padding:3px 10px;background:#162c24;color:#fff0c7;font-size:.76rem}
.p10-index{display:flex;gap:0 19px;flex-wrap:wrap;border-bottom:1px solid #bc9b6b}.p10-guide :is(.p10-index a,.p10-return){display:inline-flex;align-items:center;min-height:44px;font-weight:750}
.p10-guide section{margin-top:27px;scroll-margin-top:100px}.p10-guide h2{margin:5px 0 9px;font-size:clamp(22px,4vw,36px);line-height:1.28}
.p10-ledger{padding:clamp(12px,3vw,22px);background:var(--pine);color:var(--linen);border-bottom:4px solid #ac7449}.p10-ledger .p10-kicker,.p10-ledger a{color:#ffe0a2}
.p10-fork{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0 6px}.p10-outcome{min-width:0;padding:12px 14px;background:#f8edcf;color:#20352b;border:1px solid #e0b77c;border-left:5px solid #709772}.p10-outcome+div{border-left-color:#b55c46}
.p10-equation{display:flex;align-items:center;gap:clamp(4px,2vw,10px);white-space:nowrap;font:800 clamp(25px,5.8vw,47px)/1.15 Georgia,serif;margin:6px 0 7px!important}.p10-equation strong{border-bottom:2px solid #578061}.p10-outcome+div strong{border-bottom-color:#9b503c}
.p10-outcome h3{color:#234737;font-size:1rem}.p10-outcome+div h3{color:#7f3b29}.p10-small{font-size:.88rem}
.p10-controls{display:grid;grid-template-columns:minmax(82px,.31fr) 1fr;margin-top:13px;border-top:1px solid #b5a380}.p10-controls :is(dt,dd){padding:12px 7px;border-bottom:1px solid #c2b18c}.p10-controls dt{color:#684330;font-weight:800}.p10-footer{margin-top:27px;border-top:1px solid #ac926a}
@media(max-width:640px){.p10-cover{grid-template-columns:1fr}.p10-art svg{height:clamp(127px,46vw,211px)}.p10-copy{padding-bottom:13px}.p10-fork{grid-template-columns:1fr}.p10-outcome{display:grid;grid-template-columns:1fr;gap:2px}.p10-art figcaption{font-size:.71rem}.p10-index{gap:0 13px}}
"""


def render_pig10_rules(shell, u, asset):
    text = f"""
<article class="p10-guide" aria-labelledby="p10-title">
<header class="p10-cover"><div class="p10-copy"><span class="p10-kicker">数字の市 ／ メビウスゲームズ国内案内</span>
<h1 id="p10-title">ぴっぐテンの遊び方</h1><p>場はあと2で10。2を足せば自分、3を足せば前の人に積み札が渡ります。</p>
<p class="p10-facts"><span>2〜8人</span><span>約15分</span><span>6歳以上</span></p></div>
<figure class="p10-art">{ART}<figcaption>数を数える道具を描いたイメージ。製品の写真ではありません。</figcaption></figure></header>
<nav class="p10-index" aria-label="ぴっぐテンの目次"><a href="#p10-start">準備と手番</a><a href="#p10-ten">10と11の図解</a><a href="#p10-shifts">0・5・同じ数字</a><a href="#p10-end">勝敗</a></nav>
<section id="p10-start"><span class="p10-kicker">01　表に出すのは一枚</span><h2>3枚ずつ配り、残りを山札に</h2>
<p>全カードを混ぜ、手札を各3枚、残りを中央の山札にします。公式ルールでは10まで最も速く数えた人から時計回り。自分の番は手札を1枚表向きに中央へ出し、山の値を声に出します。</p>
<p>場が空なら出した数字。カードがあるなら基本は直前に声に出した値に足します。札を取る処理まで済ませたら、山札があれば1枚補充します。</p></section>
<section id="p10-ten" class="p10-ledger"><span class="p10-kicker">02　同じ「場は8」から比べる</span><h2>10なら自分、超えたら前の人</h2>
<p>中央に出したカードの行き先は、どの数字を宣言したかで決まります。</p>
<div class="p10-fork" aria-label="8に2を足した場合と、8に3を足した場合の比較">
<div class="p10-outcome"><p class="p10-equation">8 ＋ 2 ＝ <strong>10</strong></p><h3>出した自分が取る</h3><p>「ぴっぐテン」と言い、今出した札も含めて中央の札を全部取ります。</p></div>
<div class="p10-outcome"><p class="p10-equation">8 ＋ 3 ＝ <strong>11</strong></p><h3>直前に手番を行った人が取る</h3><p>出した本人は取りません。時計回りで自分の右隣の人が、今の札も含めて全部取ります。</p></div>
</div><p class="p10-small">取った札は手札に戻さず、自分の前に伏せます。中央が空になったら、次の手番は新しい山を作ります。9以下なら札は中央に残ります。</p>
<a class="p10-return" href="{u('scenes/family/')}#experience-pig-10">家族で遊ぶ候補に戻る</a></section>
<section id="p10-shifts"><span class="p10-kicker">03　足すだけではない</span><h2>場の値をずらして、10を遠ざける</h2>
<dl class="p10-controls"><dt>0を出す</dt><dd>場の値を0にします。中央の札はそのままで、得点にはしません。</dd>
<dt>5を出す</dt><dd>5を足すか引くかを選びます。場が8なら13か3。0より小さくなる引き算はできません。</dd>
<dt>同じ数字を出す</dt><dd>直前に出た札か、今の場の値のどちらかと同じなら、普通に足す代わりに出した札の数字を場の値にできます。場が7、直前の札が2なら、次の2で9または2にできます。場が8なら、札が違っていても8を出して場を8のままにできます。</dd></dl></section>
<section id="p10-end"><span class="p10-kicker">04　取った札の枚数を数える</span><h2>山札が切れても、手札が残っていれば続ける</h2>
<p>補充する山札がなくなったら、手札だけで最後まで進めます。全員の手札がなくなったら、取った札の数字の合計ではなく<strong>枚数</strong>を比べ、最も多い人が勝ちです。</p></section>
<footer class="p10-footer"><a class="p10-return" href="{u('games/pig-10/')}">ぴっぐテンの商品情報に戻る</a>
<p>出典：<a href="{JP}">メビウスゲームズの国内版案内</a>、<a href="{PDF}">Zochの公式説明書（独語・英語PDF）</a>。図解は当サイト独自の例です。</p></footer>
</article>"""
    return shell("ぴっぐテンの遊び方｜10と11の違いを図解", "ぴっぐテンの準備、10ちょうどと超えた場合の取り先、0・5・同じ数字の使い方、最後の数え方を図解します。", text, PATH, extra=f"<style>{CSS}</style>")
