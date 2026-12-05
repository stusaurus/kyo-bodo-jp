"""Original, static guides to playing; no simulated game and no publisher component art."""

RULES_GUIDES = {"lost-cities": "guides/rules/lost-cities/"}

EXPEDITION_PLATE = """<svg class="expedition-plate" viewBox="0 0 660 232" role="img" aria-label="霧に沈む谷を越え、石の遺跡へ向かう遠征の地図" xmlns="http://www.w3.org/2000/svg">
 <defs>
   <linearGradient id="lcDawn" x2="0" y2="1"><stop stop-color="#233f48"/><stop offset="1" stop-color="#aa8059"/></linearGradient>
   <linearGradient id="lcMist" x2="0" y2="1"><stop stop-color="#c9ae76"/><stop offset="1" stop-color="#405d55"/></linearGradient>
   <pattern id="lcEtch" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6 6 0" stroke="#efd3a0" stroke-opacity=".17" stroke-width=".7"/></pattern>
 </defs>
 <rect width="660" height="232" fill="url(#lcDawn)"/>
 <circle cx="488" cy="73" r="43" fill="#e4ba7c" opacity=".82"/>
 <path d="M0 103l58-20 51 6 48-38 38 28 56 8 60-42 42 39 30-8 66 28 38-19 63 27 110-24v144H0Z" fill="#64776a"/>
 <path d="M0 121 84 97l63 34 70-25 45 24 72-28 54 38 71-13 52 14 60-12 89 17v86H0Z" fill="url(#lcMist)"/>
 <path d="M157 51l17 25 16 12m121-43 18 34 25 14m-75 33 46-23 21 9m-199 19 44-16 30 2" stroke="#d3bb90" stroke-opacity=".52" fill="none"/>
 <g fill="none" stroke="#dfc999" stroke-width="1.1" opacity=".44"><path d="M0 134q90-11 161 0t180 3 178 14 141-10"/><path d="M0 144q59-14 115-3t150 8 171-4 224 15"/><path d="M9 166q74 0 147-12m247 12q126-18 230 0"/><path d="M179 160q92-14 147-7m11 9q95 2 156-5"/></g>
 <path d="M0 162l45-30 55-5 41 17 32 28-23 60H0Zm660-9-72-11-40 15-35 22v53h147Z" fill="#203e35"/>
 <path d="M0 176l60-33 41-5 47 23 43 31-25 40H0Zm660-12-77-14-45 24-22 30v28h144Z" fill="url(#lcEtch)"/>
 <path d="M176 232l42-26 56-23 14-22 60-2 48-14 44 8 33-14" fill="none" stroke="#152e2a" stroke-width="7" opacity=".62"/>
 <path d="M176 232l42-26 56-23 14-22 60-2 48-14 44 8 33-14" fill="none" stroke="#f1cf8f" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="3 7"/>
 <g fill="#29423c" stroke="#dda876" stroke-width="1.9"><path d="M469 140v-31l7-8 5 5 6-6 11 7v34z"/><path d="M489 141v-44l10-7 6 5 6-5 8 11v42z"/><path d="M518 144v-32l8-5 8 7v27z"/><path d="M465 143h73"/><path d="M501 131v-15q4-8 9 0v15z"/><path d="M475 112h8m11-8h24m3 14h11m-62 9h13"/></g>
 <g fill="none" stroke="#e6c788" stroke-width="1.1"><circle cx="66" cy="48" r="20"/><path d="M66 20v56M38 48h56m-28-12 4 12-4 12-4-12z"/><path d="M17 17h49m-49 0v47m626 150h-49m49 0v-47"/></g>
</svg>"""


def _expedition_ledger(numbers, wagers):
    """Rules of the five-colour base game; illustration arithmetic, not a game."""
    cards = len(numbers) + wagers
    base = sum(numbers) - 20 if cards else 0
    adjusted = base * (wagers + 1)
    bonus = 20 if cards >= 8 else 0
    return cards, base, adjusted, bonus, adjusted + bonus


def _lost_cities_scoreboard():
    small = (3, 6, 9)
    long = (2, 3, 4, 5, 6, 7, 9)
    a, b, c, bonus, score = _expedition_ledger(long, 1)
    without = str(_expedition_ledger(small, 0)[4]).replace("-", "−")
    with_wager = str(_expedition_ledger(small, 1)[4]).replace("-", "−")
    return f"""<section id="lc-ledger" class="lc-logbook" aria-labelledby="lc-ledger-title">
 <div class="lc-logbook-title"><span>EXPEDITION LOG / 得点記録</span><h3 id="lc-ledger-title">賭けとボーナスは、別々に計算。</h3></div>
 <figure class="lc-log-case">
  <figcaption><strong>短い遠征｜賭けると赤字も増える</strong><span>数字が同じでも、列の最初に賭けカードを置いたかで変わります。</span></figcaption>
  <div class="lc-log-pair">
   <div><b>賭けなし</b><span>18 − 20</span><strong>＝ {without}点</strong></div>
   <div><b>賭け1枚</b><span>（18 − 20）× 2</span><strong>＝ {with_wager}点</strong></div>
  </div>
 </figure>
 <figure class="lc-log-case lc-log-case-bonus">
  <figcaption><strong>長い遠征｜{a}枚目でボーナス</strong><span>賭けも枚数に数えます。下の例は賭け1枚と数字7枚で計{a}枚。</span></figcaption>
  <div class="lc-count-route" aria-label="賭けカード1枚、数字カード2、3、4、5、6、7、9の7枚">
   <span class="lc-wager-mark">賭け</span>{''.join(f'<span>{x}</span>' for x in long)}
  </div>
  <ol class="lc-reckon">
   <li><span>遠征費を引く</span><b>{sum(long)} − 20 ＝ {b}</b></li>
   <li><span>賭けで倍にする</span><b>{b} × 2 ＝ {c}</b></li>
   <li><span>最後にボーナス</span><b>{c} ＋ {bonus} ＝ {score}点</b></li>
  </ol>
  <p class="lc-bonus-note">ボーナスの20点は、賭けで倍にしません。</p>
 </figure>
</section>"""


def lost_cities_rules(shell, u, asset):
    return shell(
        "ロストシティの遊び方を詳しく｜準備・手番・得点",
        "ロストシティの基本ゲームを初めて遊ぶ二人へ。カードの準備、遠征と捨て札の選び方、得点を一手の例で説明します。",
        f"""<article class="rules-expedition">
<header class="rules-mast">
 <div class="rules-trail"><a href="{u('games/lost-cities/')}">ロストシティの作品情報</a> <span>／ 遊び方</span></div>
 <p class="rules-mark">FIELD GUIDE　01</p>
 <h1>ロストシティの遊び方</h1>
 <p class="rules-decklede">遠征費を上回る得点を目指します。数字は後戻りできず、出さずに捨てた札が相手を助けることも。二人で進める、引き際のあるカードゲームです。</p>
 <p class="rules-scope">グループSNE「ロストシティ：オリジナル」の基本5色。マイルストーン拡張は含みません。</p>
 {EXPEDITION_PLATE}
</header>
<nav class="rules-toc" aria-label="このページの目次">
 <a href="#setup">準備</a><a href="#turn">手番</a><a href="#example">1手の例</a><a href="#score">終了・得点</a><a href="#mistakes">つまずきやすい点</a>
</nav>
<section class="rules-leg" id="setup"><p class="rules-mark">01　準備</p><h2>場の中央は共有。遠征は自分の側。</h2>
 <ol><li>中央にボードを置き、色別の捨て札の場所を用意します。</li><li>基本の5色のカードを混ぜ、それぞれに伏せて8枚ずつ配ります。</li><li>残りは裏向きの山札に。二人の手札は互いに見せません。</li></ol>
 <figure class="rules-diagram-board">
 <div class="rules-diagram-side"><b>相手の遠征列</b><div class="rules-diagram-colors" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div></div>
 <div class="rules-diagram-middle"><b>共有の捨て札</b><div class="rules-diagram-colors" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div><span class="rules-deck-chip">山札</span></div>
 <div class="rules-diagram-side"><b>自分の遠征列</b><div class="rules-diagram-colors" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div></div>
 <figcaption>同じ色の列でも、二人の遠征は別々。捨て札だけを共有します。</figcaption>
</figure>
</section>
<section class="rules-leg" id="turn"><p class="rules-mark">02　手番</p><h2>先に1枚出す。あとで1枚引く。</h2>
 <div class="rules-turn"><div><h3>出す：どちらか</h3><p>自分の同じ色の列を始める・伸ばすか、同じ色の共有の捨て札に置きます。列に追加できるのは、直前に置いた数字より大きい数字です。</p></div>
 <div><h3>引く：どちらか</h3><p>山札の一番上か、いずれかの色の捨て札の一番上から1枚。今の手番で自分が捨てたカードは引き戻せません。</p></div></div>
</section>
<section class="rules-leg" id="example"><p class="rules-mark">03　ある1手</p><h2>「6」を置くと、「5」の出番はなくなる。</h2>
 <p>緑の遠征には「3」。手札には緑の「5」と「6」があります。いま自分が出せるのはどちらか1枚だけです。</p>
 <figure class="rules-fork-grid">
  <div class="rules-fork-panel rules-fork-open"><p><strong>5を先に出す</strong><span>次の手番の選択肢を残す</span></p><div class="rules-card-run"><b>3</b><b>5</b><i aria-hidden="true">→</i><b class="rules-ghost-card">6</b></div><p>次の手番以降に、6を足せます。</p></div>
  <div class="rules-fork-panel rules-fork-closed"><p><strong>6を先に出す</strong><span>5へは後戻りできない</span></p><div class="rules-card-run"><b>3</b><b>6</b><i aria-hidden="true">→</i><b class="rules-block-card">5</b></div><p>3と6の間には、5を差し込めません。</p></div>
  <figcaption>一手目で出したカードは2枚目の濃い線。右端は、後の手番に出せるかの比較です。カードの絵柄は使っていません。</figcaption>
 </figure>
 <p>どちらを出しても山札か共有の捨て札から1枚引き、相手の番へ。別の列が優先なら緑を進めない手もあります。6を共有の捨て札に出せば、次の相手がその6を取るかもしれません。</p>
</section>
<section class="rules-leg" id="score"><p class="rules-mark">04　終了と得点</p><h2>18点を並べても、遠征の収支は−2点。</h2>
 <p>山札の最後の1枚が引かれたら、その回は終了。各色で数字の合計から遠征費20点を引きます。一枚も出していない色は0点です。</p>
 <div class="rules-total"><span>3 ＋ 6 ＋ 9</span><span>− 20</span><strong>＝ −2点</strong></div>
 <p>この例は賭けカードなし。賭けカードがある列は、遠征費を引いたあとの点が、1枚なら2倍、2枚なら3倍、3枚なら4倍です。全色の点を合計し、3回の合計で競います。</p>
 {_lost_cities_scoreboard()}
</section>
<section class="rules-leg" id="mistakes"><p class="rules-mark">05　迷ったら</p><h2>迷いやすい三つのルール</h2>
 <dl><dt>出した数字の間にあとから足せる？</dt><dd>いいえ。列の端に、直前より大きい数だけを足せます。</dd><dt>数字を置いたあとに賭けられる？</dt><dd>いいえ。その色の最初の数字札を置く前だけです。</dd><dt>捨て札から引くと山札は減る？</dt><dd>減りません。終了するのは山札の最後を引いた時です。</dd></dl>
</section>
<footer class="rules-sources"><p>図はゲームの仕組みを示す独自の模式図です。実物や公式カードの絵ではありません。</p><a href="https://www.groupsne.co.jp/products/bg/lostcities/original.html">グループSNE：オリジナル版</a><a href="https://www.thamesandkosmos.com/manuals/full/691821_LC_Card_Game.pdf">KOSMOS：カードゲーム公式説明書（英語）</a></footer>
</article>""",
        RULES_GUIDES["lost-cities"],
        extra=f'<link rel="stylesheet" href="{asset("rules-expedition.css")}">',
    )
