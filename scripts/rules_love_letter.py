"""Love Letter second Japanese edition: original, static teaching guide."""

PATH = "guides/rules/love-letter/"
ARCLIGHT = "https://arclightgames.jp/product/246loveletter/"
ARCLIGHT_VIDEO = "https://www.youtube.com/watch?v=nBbh4jXE_UU"
CSS = """
.ll-guide{--ll-ink:#292139;--ll-wine:#713548;--ll-gold:#a27546;--ll-paper:#fff9ee;--ll-edge:#d9c0a5;max-width:1000px;margin:30px auto 64px;padding:0 clamp(12px,3vw,28px);color:var(--ll-ink);font-size:16px;line-height:1.76}
.ll-guide *{box-sizing:border-box}.ll-guide h1,.ll-guide h2,.ll-guide h3,.ll-guide p,.ll-guide figure{margin:0}
.ll-guide a{color:#70354a;text-underline-offset:.22em}.ll-guide a:focus-visible{outline:3px solid #a35076;outline-offset:3px}
.ll-mast{position:relative;isolation:isolate;overflow:hidden;border-radius:21px 21px 4px 4px;padding:clamp(16px,4vw,42px);border:1px solid #b5937a;background:#302638;color:#fff6e0}
.ll-mast:after{content:"";position:absolute;z-index:-1;inset:6px;border:1px solid #d8b17880;border-radius:16px 16px 2px 2px;pointer-events:none}
.ll-mast a{color:#fee0b8}.ll-breadcrumb{font-size:.8rem;margin-bottom:14px}
.ll-cover{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,.85fr);gap:16px;align-items:center}
.ll-mast .ll-smallmark{color:#f1cc94}.ll-smallmark{font-size:.75rem;letter-spacing:.1em;font-weight:800;color:var(--ll-wine)}
.ll-cover h1{font-size:clamp(28px,4.1vw,48px);line-height:1.17;margin:7px 0 10px}
.ll-cover .ll-hook{font-size:clamp(16px,2.4vw,22px);font-weight:750;line-height:1.48;margin-bottom:8px}.ll-cover p{font-size:.9rem}
.ll-cover svg{display:block;width:100%;max-height:205px}
.ll-toc{display:flex;flex-wrap:wrap;gap:2px 13px;padding:8px 5px;border-bottom:1px dashed #ae8c76}
.ll-toc a:nth-child(n){min-height:44px;display:flex;align-items:center;font-size:.88rem;text-decoration:underline}
.ll-sheet{padding:clamp(17px,3vw,34px) 0;border-bottom:1px solid var(--ll-edge);scroll-margin-top:106px}
.ll-sheet h2{color:#543046;font-size:clamp(23px,3.5vw,37px);line-height:1.32;margin:4px 0 12px}
.ll-sheet h3{font-size:1.06rem;line-height:1.42;margin-bottom:5px}
.ll-sheet p+p{margin-top:8px}.ll-guide figcaption{font-size:.82rem;line-height:1.57;color:#5b4650;margin-top:7px}
.ll-sort{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;list-style:none;padding:0;margin:13px 0 0}
.ll-sort li{position:relative;min-width:0;border:1px solid #d8bda6;border-top:4px solid #98704b;border-radius:4px;padding:10px;background:var(--ll-paper)}
.ll-sort li:nth-child(2){border-top-color:#85617b;background:#f5edf1}.ll-sort li:nth-child(3){border-top-color:#986071}
.ll-sort strong,.ll-sort small{display:block}.ll-sort small{font-size:.8rem;line-height:1.62;margin-top:4px}
.ll-turnline{border:1px solid #be9e83;padding:12px;background:#f7ead8;border-radius:4px 14px 4px 14px;margin-top:12px}
.ll-turnline ol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;list-style:none;margin:0;padding:0}
.ll-stamp{min-height:55px;padding:6px 4px;border:1px dashed #b28a76;display:grid;place-content:center;text-align:center;background:#fff7e8;line-height:1.35;font-size:.83rem}
.ll-stamp b{display:block;font-size:1.27rem;color:#713548}.ll-stamp:last-child{border-style:solid;border-color:#94647c;background:#f2e2ea}
.ll-footnote{margin-top:10px!important;font-size:.9rem;color:#584352}
.ll-choices{margin-top:13px!important;padding:12px;border:1px solid #b4868b;border-radius:5px 18px 5px 18px;background:#fbf0e5}
.ll-seals{display:flex;flex-wrap:wrap;gap:6px;align-items:center;justify-content:center;padding:0 0 11px}
.ll-seals b{display:inline-flex;align-items:center;gap:4px;padding:4px 10px;border:3px double #a46b77;border-radius:20px;background:#fae4e7;color:#623045;font-size:.87rem}
.ll-seals b:last-child{border-color:#8f7292;background:#ede4f2}
.ll-fork{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:7px}
.ll-fork>div{min-width:0;padding:10px;border-top:4px solid #936174;background:#fffbf1}
.ll-fork>div+div{border-top-color:#786386}.ll-fork h3{color:#61364b}
.ll-kept{font-weight:750;color:#623347;font-size:.9rem}
.ll-outcomes{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:8px;margin:13px 0}
.ll-outcomes>div{min-width:0;padding:12px;border:1px solid #d0ad9c;border-left:4px solid #80566a;background:#fff6eb}
.ll-outcomes>div+div{background:#f1e7f1;border-left-color:#876e8c}
.ll-last{scroll-margin-top:110px;margin-top:16px!important;background:#ede1d0;color:#292139;border:1px solid #b99a7b;border-radius:5px 16px 5px 16px;padding:clamp(11px,2.8vw,22px)}
.ll-last h3{color:#5e3247;font-size:1.17rem;text-wrap:balance}
.ll-last ol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;list-style:none;margin:12px 0 0;padding:0}
.ll-last li{min-width:0;padding:11px;background:#fff9ec;border:1px solid #cbb395;border-radius:5px}
.ll-last li:nth-child(2){background:#fbebed;border-color:#b7949b}
.ll-last li:nth-child(3){background:#f2eaf3;border-color:#b69bb9}
.ll-last .ll-last-step{display:flex;align-items:center;gap:8px;color:#542f42;font-size:.91rem;line-height:1.4}
.ll-last-step svg{width:41px;height:33px;flex:0 0 41px}
.ll-last li p{font-size:.87rem;line-height:1.54;margin-top:5px}
.ll-last figcaption{margin-top:11px;padding-top:8px;border-top:1px dashed #ac8d7b}
@media(max-width:660px){.ll-last ol{grid-template-columns:minmax(0,1fr);gap:6px}.ll-last li{padding:9px}.ll-last-step svg{width:38px;flex-basis:38px;height:30px}}
.ll-check{margin:5px 0 0;padding:0}.ll-check dt{font-weight:800;margin-top:9px;color:#612f49}.ll-check dd{margin:2px 0 8px;padding:4px 9px;border-left:2px dashed #ac8190;background:#faf1ea}
.ll-guide .ll-sources{background:transparent;color:#534250;border:0;font-size:.83rem;padding:13px 0;display:flex;flex-wrap:wrap;gap:0 15px}
.ll-sources p{flex-basis:100%}.ll-sources a{display:inline-flex;align-items:center;min-height:44px}
@media(max-width:590px){.ll-guide{margin-top:16px}.ll-cover{position:relative;display:block}.ll-cover svg{position:absolute;width:58px;height:auto;top:-4px;right:-6px;pointer-events:none}.ll-cover .ll-smallmark{padding-right:54px}.ll-cover h1{font-size:clamp(25px,7.1vw,38px);line-height:1.17;margin-block:13px 10px}.ll-cover .ll-hook,.ll-cover p:not(.ll-smallmark){max-width:28em}.ll-sort{grid-template-columns:minmax(0,1fr);gap:5px}.ll-sort li{border-top-width:1px;border-left:4px solid #98704b;padding:7px 10px}.ll-sort li:nth-child(2){border-left-color:#85617b}.ll-sort li:nth-child(3){border-left-color:#986071}.ll-fork,.ll-outcomes{grid-template-columns:minmax(0,1fr)}.ll-sheet{scroll-margin-top:110px}}
"""

# Original editorial envelope; no publisher figures, lettering, backs, or card faces.
LETTER = '''<svg viewBox="0 0 240 160" aria-hidden="true" focusable="false">
 <defs><linearGradient id="ll-cover-cream" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0c9"/><stop offset="1" stop-color="#cda972"/></linearGradient></defs>
 <path d="M19 87Q47 143 113 145q71 4 108-53" fill="none" stroke="#d9b478" stroke-width="1.4" stroke-dasharray="2 7" opacity=".75"/>
 <g transform="rotate(-9 120 82)">
 <path d="M44 58h162v84H44Z" fill="#171322" opacity=".38"/>
 <path d="M38 48h162v84H38Z" fill="url(#ll-cover-cream)" stroke="#ab865c" stroke-width="2"/>
 <path d="m38 132 67-55h29l66 55" fill="#e9d1a2" stroke="#a98156" stroke-width="1.5"/>
 <path d="m38 48 81 60 81-60" fill="#f1ddb3" stroke="#ab865c" stroke-width="1.8"/>
 <path d="m49 48 70 51 69-51" fill="none" stroke="#a98156" stroke-width="1" stroke-dasharray="2 3"/>
 <circle cx="120" cy="93" r="19" fill="#88445e" stroke="#643343" stroke-width="1.5"/>
 <circle cx="120" cy="93" r="13" fill="none" stroke="#d3939e" stroke-width="1.3"/>
 <path d="M120 102c-8-4-13-12-7-15 3-2 6 1 7 3 2-3 5-5 8-3 5 4 0 10-8 15Z" fill="#ecc4ac"/>
 </g>
 <path d="M210 36v17m-8-8h16M24 28v17m-8-8h16" stroke="#e2bf82" stroke-width="1.7" stroke-linecap="round"/>
</svg>'''


def render_love_letter_rules(shell, u, asset):
    return shell(
        "ラブレター 第2版の遊び方を詳しく｜準備・手番・勝ち方",
        "アークライトのラブレター第2版・基本カード16枚で遊ぶルール。準備、2枚から1枚を使う手番、兵士と道化の例、ゲーム終了を図解。",
        f'''<article class="ll-guide" aria-labelledby="ll-title">
<header class="ll-mast">
 <p class="ll-breadcrumb"><a href="{u('games/love-letter/')}">ラブレターの作品情報</a> / 遊び方</p>
 <div class="ll-cover">
  <div><p class="ll-smallmark">宮廷郵便 / 日本語第2版・基本ゲーム</p>
   <h1 id="ll-title">ラブレターの遊び方</h1>
   <p class="ll-hook">二枚から、一枚に託す。</p>
   <p>相手を脱落させるか、最後に強い札を残すか。16枚で始める、短い読み合いです。</p></div>
  {LETTER}
 </div>
</header>
<nav class="ll-toc" aria-label="遊び方の目次">
 <a href="#setup">準備</a><a href="#turn">手番</a><a href="#example">一手の例</a><a href="#ending">終了</a><a href="#mistakes">迷ったとき</a>
</nav>
<section id="setup" class="ll-sheet" aria-labelledby="ll-setup">
 <p class="ll-smallmark">01 / 封を開ける</p><h2 id="ll-setup">基本カードだけで遊ぶ。</h2>
 <p>初めてなら基本カード8種類、計16枚だけを用意します。よく混ぜて裏向きの山にし、下の順番で配ります。</p>
 <ol class="ll-sort">
  <li><strong>16枚を混ぜる</strong><small>同梱の拡張カード22枚は最初は使いません。</small></li>
  <li><strong>上から1枚をよける</strong><small>裏向きのまま脇へ。そのゲームに使う山札とは分けます。</small></li>
  <li><strong>一人ずつ1枚引く</strong><small>自分だけが手札を見ます。最初に動く人を決め、以後は時計回り。</small></li>
 </ol>
</section>
<section id="turn" class="ll-sheet" aria-labelledby="ll-turn">
 <p class="ll-smallmark">02 / 一枚を使う</p><h2 id="ll-turn">手札を二枚にして、一枚だけ出す。</h2>
 <p>自分の番が来たら山札の上から1枚を引き、手札のどちらか1枚を表向きに出します。<strong>新しく引いた方を出しても、元の手札を出しても構いません。</strong></p>
 <figure class="ll-turnline">
  <ol aria-label="手札が1枚から2枚になり、1枚を場に出すと残り1枚">
   <li class="ll-stamp"><b>1枚</b>元の手札</li><li class="ll-stamp"><b>2枚</b>山札から1枚引く</li><li class="ll-stamp"><b>1枚</b>場に出したあと</li>
  </ol>
  <figcaption>残した札は手札のまま。出した札の「使用」効果を処理し、次の残っている人へ。</figcaption>
 </figure>
 <p class="ll-footnote">札には、場に出すと使う効果だけでなく、手札や捨て札が条件の効果もあります。実物の記載を優先してください。</p>
</section>
<section id="example" class="ll-sheet" aria-labelledby="ll-example">
 <p class="ll-smallmark">03 / 同じ手札、二つの判断</p><h2 id="ll-example">今当てるか。先に確かめるか。</h2>
 <p>元の手札は兵士。道化を引きました。まだ脱落しておらず、効果を受ける相手がいるとします。</p>
 <figure class="ll-choices">
  <div class="ll-seals" aria-label="二枚の手札"><b>元の手札：兵士</b><b>引いた札：道化</b></div>
  <div class="ll-fork">
   <div><h3>今、兵士を出す</h3><p>相手を一人選び、「騎士」と宣言する例です。相手の手札が騎士なら脱落。違えば脱落せず、この効果で相手の札も見られません。<strong>「兵士」は宣言できません。</strong></p><p class="ll-kept">残す手札：道化</p></div>
   <div><h3>先に、道化を出す</h3><p>相手の手札を自分だけで確認します。この効果だけでは相手は脱落しません。次に兵士を使うときの手がかりになりますが、相手の手札が変わることもあります。</p><p class="ll-kept">残す手札：兵士</p></div>
  </div>
  <figcaption>一手で行うのはどちらかだけ。道化で見た直後、同じ手番に兵士を追加で出すことはできません。図は人物札や実物のカードを再現したものではありません。</figcaption>
 </figure>
</section>
<section id="ending" class="ll-sheet" aria-labelledby="ll-ending">
 <p class="ll-smallmark">04 / 恋文が届くとき</p><h2 id="ll-ending">終わり方は二つ。</h2>
 <div class="ll-outcomes">
  <div><h3>残った人が一人になった</h3><p>ほかの全員が脱落したら、そこで終了。山札が残っていても、その一人が勝ちます。</p></div>
  <div><h3>山札の最後の札を引いた</h3><p>引いた瞬間では止めません。その人が札を出して効果を処理し、手番を終えたら、残った人が手札を公開します。比較するのは<strong>場に出した札の合計ではなく、残した手札の強さ</strong>です。</p></div>
 </div>
 <figure class="ll-last" id="ll-last-draw" aria-labelledby="ll-last-title">
  <h3 id="ll-last-title">山札が空でも、最後の手番は続く。</h3>
  <ol role="list" aria-label="山札がなくなる手番の順序">
   <li>
    <strong class="ll-last-step"><svg viewBox="0 0 52 40" fill="none" aria-hidden="true" focusable="false"><path d="M3 26h22l5 9H7z" fill="#e4c9a3" stroke="#775047" stroke-width="1.4"/><path d="M19 7l24-2 3 12-24 4z" fill="#fff1cd" stroke="#70464d" stroke-width="1.5"/><path d="m20 8 13 7 10-9" stroke="#70464d" stroke-width="1.3"/><path d="M7 18c1-6 5-10 10-12m-1 5 1-5-5-1" stroke="#884c63" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>1. 最後の1枚を引く</strong>
    <p>山札は空。引いた人の手札は、まだ2枚です。</p>
   </li>
   <li>
    <strong class="ll-last-step"><svg viewBox="0 0 52 40" fill="none" aria-hidden="true" focusable="false"><path d="m7 22 31-8 4 11-31 8z" fill="#f6d6ae" stroke="#6e4350" stroke-width="1.5"/><path d="m8 23 18 3 13-10" stroke="#6e4350" stroke-width="1.3"/><circle cx="26" cy="25" r="4.2" fill="#9f5c6d" stroke="#733950" stroke-width="1.4"/><path d="M35 5v4m5-3-2 4m6-1-4 3" stroke="#7f435a" stroke-linecap="round" stroke-width="1.5"/></svg>2. 1枚を出す</strong>
    <p>2枚から1枚を選んで出し、使う効果があれば処理します。</p>
   </li>
   <li>
    <strong class="ll-last-step"><svg viewBox="0 0 52 40" fill="none" aria-hidden="true" focusable="false"><path d="M3 19h18v13H3zM30 19h18v13H30zM3 19l9-7 9 7m9 0 9-7 9 7" fill="#ecd7a8" stroke="#614764" stroke-width="1.5" stroke-linejoin="round"/><path d="M7 28l5-4 5 4m17 0 5-4 5 4M12 4v4m27-4v4" stroke="#77506e" stroke-width="1.45" stroke-linecap="round"/></svg>3. 手番の後に手札を比べる</strong>
    <p>2人以上が残ったら、脱落していない人が残した1枚の強さを比べます。</p>
   </li>
  </ol>
  <figcaption>効果で残りが1人になったら、比較せずその人が勝ちます。封筒は流れを表すための図で、実物のカードではありません。</figcaption>
 </figure>
 <p>手札が6と4なら6の人が勝ちます。最大の強さが同じ場合や、複数ゲームで遊ぶ場合の扱いは、手元の第2版説明書・ルールカードで確認してください。</p>
</section>
<section id="mistakes" class="ll-sheet" aria-labelledby="ll-mistakes">
 <p class="ll-smallmark">05 / 手紙の端書き</p><h2 id="ll-mistakes">よくある取り違え。</h2>
 <dl class="ll-check">
  <dt>引いた札は必ず出す？</dt><dd>いいえ。二枚のうち一枚を選びます。先に、手札にあるときの条件が書かれた札も確認しましょう。</dd>
  <dt>出した札の強さが高い方が有利？</dt><dd>札を出した時は効果を見ます。山札切れで大事なのは最後に手札に残っていた札の強さです。</dd>
  <dt>拡張カードも全部混ぜる？</dt><dd>基本ゲームは16枚だけ。拡張を楽しむ場合は、公式案内に従い、対応する同じ数字の札と差し替えます。</dd>
 </dl>
</section>
<footer class="ll-sources">
 <p>対象：アークライト発売の日本語『ラブレター 第2版』の基本ゲーム。ほかの版や同梱拡張の説明ではありません。</p>
 <a href="{ARCLIGHT}">アークライト：第2版の公式案内</a><a href="{ARCLIGHT_VIDEO}">アークライト：公式ルール紹介動画</a>
</footer>
</article>''',
        PATH,
        extra=f"<style>{CSS}</style>",
    )
