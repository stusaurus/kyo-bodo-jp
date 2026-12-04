"""Original letterpress illustration and Japanese base-rules reading guide."""
PATH = "guides/rules/word-basket/"
PUBLISHER = "https://www.mobius-games.co.jp/mobiusgames/wordbasket.html"
RULEBOOK = "https://www.mobius-games.co.jp/PDF/Word_Bascket.pdf"

ART = """<svg viewBox="0 0 360 244" role="img" aria-labelledby="wb-ill" xmlns="http://www.w3.org/2000/svg">
<title id="wb-ill">三文字の活字が深い藍色の器に落ちる、遊び方のイメージ</title>
<defs>
 <pattern id="wb-dot" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".6" fill="#814f29" opacity=".29"/></pattern>
 <linearGradient id="wb-clay" x2=".9" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#244258"/><stop offset="1" stop-color="#101c26"/></linearGradient>
 <pattern id="wb-engrave" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 7 7 0" stroke="#a6b6b5" opacity=".28" stroke-width="1"/></pattern>
 <clipPath id="wb-pot"><path d="M72 164q14 61 107 61t109-61z"/></clipPath>
</defs>
<path d="M18 15h324v214H18z" fill="#ead9b8"/><path d="M18 15h324v214H18z" fill="url(#wb-dot)"/>
<path d="M25 22h310v200H25z" fill="none" stroke="#9b6d49" stroke-width=".8"/>
<path d="M31 46h46m-23-23v46m230 107h50m-25-25v50M38 211h39m224-178h23" stroke="#9b6d49" stroke-width=".7" fill="none"/>
<ellipse cx="181" cy="216" rx="110" ry="12" fill="#af805d" opacity=".29"/>
<path d="M72 164q14 61 107 61t109-61z" fill="url(#wb-clay)"/>
<g clip-path="url(#wb-pot)" fill="none"><path d="M63 169h235v62H63z" fill="url(#wb-engrave)"/>
<path d="M70 171q108 50 222 0M80 180q98 47 202 0M96 202q84 28 172 0" stroke="#afa47e" stroke-width="1.7"/>
<path d="M92 185q90 40 183 0" stroke="#475f69" stroke-width="5"/></g>
<ellipse cx="180" cy="164" rx="108" ry="24" fill="#315469" stroke="#1e343e" stroke-width="2.5"/>
<ellipse cx="180" cy="162" rx="99" ry="17.5" fill="#142630" stroke="#c4b796" stroke-width="2"/>
<path d="M87 166q58 16 174 1" stroke="#7d8d87" stroke-width="1.1" fill="none"/>
<g fill="none" stroke="#a65b40" stroke-width="1.6" stroke-linecap="round"><path d="M78 89l-10-8m12 20-15 1m189-34 14-8m-9 21 17 4m-27 39 15-8m-119-70-5-14m17 12 6-16m41 109 13 4"/><path d="M87 124q-9-7-17-6m177-65 9-12"/></g>
<g text-anchor="middle" font-family="serif" font-weight="800">
<text x="107" y="99" font-size="55" fill="#303f46" transform="rotate(-14 107 84)">こ</text>
<text x="177" y="73" font-size="49" fill="#80482d" transform="rotate(9 177 63)">た</text>
<text x="224" y="133" font-size="63" fill="#9b3626" transform="rotate(14 224 112)">つ</text>
</g>
<path d="M223 144l-10 15m-19-23-6 12m-31-19-3 13" fill="none" stroke="#ba805c" stroke-width="2" stroke-linecap="round"/>
</svg>"""

CSS = """
.wb{--wb-ink:#232e31;--wb-red:#853b29;--wb-rule:#d2bda0;--wb-paper:#fbf4e5;color:var(--wb-ink);max-width:1080px;margin:26px auto 48px;line-height:1.75}
.wb h1,.wb h2,.wb .wb-word{font-family:'Yu Mincho','Hiragino Mincho ProN','Noto Serif CJK JP',serif;font-weight:800;line-height:1.23;color:var(--wb-ink)}
.wb h1{font-size:clamp(30px,5vw,62px);margin:.25em 0 .35em;letter-spacing:-.045em}
.wb-nowrap{white-space:nowrap}.wb h2{font-size:clamp(23px,3.6vw,38px);margin:0 0 .45em}
.wb h3,.wb p,.wb li{color:inherit}.wb p{margin:0 0 12px}
.wb a{color:#713323;text-decoration:underline;text-underline-offset:4px}
.wb a:focus-visible,.wb summary:focus-visible{outline:3px solid #98542e;outline-offset:3px}
.wb-cover{background:#f6ead4;border:1px solid var(--wb-rule);display:grid;grid-template-columns:1.16fr 1fr;align-items:center;gap:25px;padding:clamp(16px,4vw,47px);border-top:4px solid var(--wb-ink)}
.wb-label{font-size:12px;letter-spacing:.11em;font-weight:800;color:var(--wb-red)!important}
.wb-intro{font-size:clamp(16px,2vw,23px);font-weight:800;line-height:1.5}
.wb figure{margin:0;min-width:0}.wb-cover svg{width:100%;max-height:290px;display:block}
.wb figcaption,.wb-note{font-size:12px;color:#5d4a3b;line-height:1.55}
.wb-cover figcaption{text-align:center}
.wb-toc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin:5px 0 18px;border-block:1px solid var(--wb-rule);background:var(--wb-paper)}
.wb .wb-toc a{display:flex;align-items:center;justify-content:center;min-height:46px;font-weight:750;font-size:14px;padding:4px;text-align:center}
.wb-toc a:not(:last-child){border-right:1px solid var(--wb-rule)}
.wb-section{border-bottom:1px solid var(--wb-rule);padding:22px clamp(3px,2.4vw,26px);scroll-margin-top:96px}
.wb-section ul,.wb-section ol{margin:.3em 0 .9em;padding-left:1.3em}
.wb-print{background:var(--wb-paper);border-top:3px solid var(--wb-ink);border-bottom:1px solid var(--wb-rule)}
.wb-print .wb-section{border:0}.wb-print figcaption{padding:3px 10px 9px}
.wb-pass{display:grid;grid-template-columns:95px minmax(0,1fr);align-items:center;border-bottom:1px solid var(--wb-rule);padding:13px 10px;gap:10px}
.wb-pass:nth-of-type(2){background:#f1e2c8}
.wb-pass dl,.wb-pass dd{margin:0}.wb-pass dt{font-size:13px;font-weight:800}.wb-pass dd{font-size:14px}
.wb-word{font-size:clamp(23px,5vw,45px);white-space:nowrap;letter-spacing:.025em}
.wb-word b{color:var(--wb-red);border-bottom:2px solid var(--wb-red)}.wb-word i{font-style:normal}
.wb-finish{border-left:4px solid var(--wb-red);background:#f8ead4;padding:12px 14px;margin:10px 0}
.wb-finish p:last-child,.wb-section p:last-child{margin-bottom:0}
.wb summary{display:flex;align-items:center;gap:8px;min-height:44px;cursor:pointer;font-weight:750;line-height:1.45}
.wb summary::before{content:'＋';color:var(--wb-red)}.wb details[open] summary::before{content:'－'}
.wb details{border-top:1px solid var(--wb-rule)}.wb details p{padding:2px 0 4px 22px}
.wb-links{display:flex;flex-wrap:wrap;gap:6px 20px;margin-top:16px}
.wb-links a{display:inline-flex;align-items:center;min-height:44px}
@media(max-width:620px){.wb{margin-top:12px}.wb-cover{grid-template-columns:1fr;gap:12px}.wb-cover svg{max-height:172px}.wb-pass{grid-template-columns:78px minmax(0,1fr);gap:8px}.wb-section{padding-top:19px}}
"""

def render_word_basket_rules(shell, u, asset):
    game = u("games/word-basket/")
    return shell(
        "ワードバスケットの遊び方｜しりとりの出し方と上がりを図解",
        "ワードバスケット通常版のルール。順番なしのしりとり、5枚の手札、最後だけ4文字、ワイルドやリセットまでをオリジナル図解で。",
        f"""<article class="wb" aria-labelledby="wb-title">
<header class="wb-cover"><div>
<p class="wb-label"><a href="{game}">ワードバスケットの作品情報</a> / 通常版</p>
<h1 id="wb-title">ワードバスケット<span class="wb-nowrap">の遊び方</span></h1>
<p class="wb-intro">順番はない。言葉を見つけた人から。</p>
<p>場の文字で始まり、手札の文字で終わる言葉を声に出します。思いついたときには、隣の人が場の文字を変えているかも。先に手札を出し切ると勝ちです。</p>
</div><figure>{ART}<figcaption>活字と器はゲームの流れを表した独自イラスト。商品画像ではありません。</figcaption></figure></header>
<nav class="wb-toc" aria-label="遊び方の目次"><a href="#wb-setup">準備</a><a href="#wb-example">図解</a><a href="#wb-finish">上がり</a><a href="#wb-rules">困ったら</a></nav>
<section class="wb-section" id="wb-setup"><p class="wb-label">01 / 場をつくる</p><h2>真ん中に箱。手札は5枚。</h2>
<ol><li>カードが入っていた箱を中央に置き、カードを入れる場所にします。</li><li>文字45枚とワイルド15枚を混ぜ、各自に5枚。残りは裏向きで二つの山に分けます。</li><li>山の上から1枚を表にして箱へ。これが最初の場の文字です。</li></ol>
<p class="wb-note">メビウスゲームズの通常版。2〜8人、発売元の目安は10分。基本は10歳以上、6歳以上向けの遊び方も下で紹介します。</p></section>
<section class="wb-section" id="wb-example"><p class="wb-label">02 / 二人が続けて出す例</p><h2>次の言葉は、語尾から。</h2>
<figure class="wb-print" aria-label="場の文字が、こ、つ、えと変わる例">
<div class="wb-pass"><div class="wb-word"><b>こ</b><i>た</i><b>つ</b></div><dl><dt>場「こ」 → 手札「つ」</dt><dd>「こたつ」と言いながら「つ」を箱へ入れます。</dd></dl></div>
<div class="wb-pass"><div class="wb-word"><b>つ</b><i>く</i><b>え</b></div><dl><dt>場「つ」 → 手札「え」</dt><dd>次に思いついた人が「つくえ」と言い、「え」を入れます。</dd></dl></div>
<figcaption>この二人の間に順番の取り決めはありません。カードの外観を再現しない図解です。</figcaption></figure>
<p style="margin-top:11px">場の文字と手札の文字で両端を合わせ、ふだんは<strong>3文字以上</strong>です。末尾が「ん」の言葉は出せません。</p></section>
<section class="wb-section" id="wb-finish"><p class="wb-label">03 / 最後の1枚</p><h2>リーチのあとは、4文字以上。</h2>
<div class="wb-finish"><p><strong>残り1枚になったら「リーチ」。</strong>宣言を忘れて指摘されたら、山札から1枚加えます。上がった直後の指摘も対象です。</p>
<p>たとえば場が「え」、残りが「つ」のときは「えんぴつ」と言いながら「つ」を出せば上がり。得点計算はなく、その場でゲームが終わります。</p></div>
<p>小さな子や初めての人は、通常2文字以上・最後3文字以上にすると一緒に遊べます。</p></section>
<section class="wb-section" id="wb-rules"><p class="wb-label">04 / 箱のそばに置く早見</p><h2>同時に出したら？ 出せなかったら？</h2>
<details><summary>同時に入れた・箱から外れた</summary><p>最初に箱の中に入った1枚だけが有効です。間に合わなかった人は手札に戻すだけで、追加カードはありません。箱から外れた札は、先を越される前なら入れ直せます。</p></details>
<details><summary>小さい文字、濁点、「ー」はどう数える？</summary><p>「っ」「ゃ・ゅ・ょ」「ー」は各1文字。語尾の小さい「ゃ・ゅ・ょ」は大きい「や・ゆ・よ」、語尾の「ー」は直前の音の母音につなげます。濁点・半濁点はつないでよいかを考える際に区別しません。普通名詞が基本で、よく知られた固有名詞は可。前の言葉は再利用できますが、同じ人が自分の連続する出札で同じ言葉を繰り返すのは不可です。</p></details>
<details><summary>ワイルドを出したら、次は何の文字？</summary><p>数字はちょうど5文字・ちょうど6文字・7文字以上の条件。どれも出した言葉の最後が次の文字です。行のワイルドは、その行の文字で終わる言葉を出します。最初の1枚が数字ならもう1枚めくり、行ならその行の好きな文字から始めます。</p></details>
<details><summary>言葉が出ない・間違えた・山札がない</summary><p>リセットは全手札を表で箱へ出し、出した枚数より1枚多く引き直します。ワイルドが一番上にならないようにし、新たに見えた文字から続けます。間違いは次の札が入る前に指摘されたらその札を手札へ戻し、さらに1枚引きます。山札が足りなくなったら中断し、箱の札を混ぜて山を作り直し、新しい1枚を表にして再開します。</p></details>
<p class="wb-links"><a href="{RULEBOOK}">メビウスゲームズの公式説明書（PDF）</a><a href="{PUBLISHER}">発売元の商品情報</a><a href="{game}">作品情報と購入先に戻る</a></p></section>
</article>""", PATH, extra=f"<style>{CSS}</style>")
