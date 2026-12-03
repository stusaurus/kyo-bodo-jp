"""Original, static guides to playing; no simulated game and no publisher component art."""

RULES_GUIDES = {"lost-cities": "guides/rules/lost-cities/"}


def lost_cities_rules(shell, u, asset):
    return shell(
        "ロストシティの遊び方を詳しく｜準備・手番・得点",
        "ロストシティの基本ゲームを初めて遊ぶ二人へ。カードの準備、遠征と捨て札の選び方、得点を一手の例で説明します。",
        f"""<article class="rules-expedition">
<header class="rules-mast">
 <div class="rules-trail"><a href="{u('games/lost-cities/')}">ロストシティの作品情報</a> <span>／ 遊び方</span></div>
 <p class="rules-mark">FIELD GUIDE　01</p>
 <h1>ロストシティの遊び方</h1>
 <p>数字は大きい方へしか進めない。始めた遠征には費用がかかる。どの色をいつ始めるかを考える、二人のカードゲームです。</p>
 <p class="rules-scope">基本ゲーム・5色を解説。マイルストーン拡張は含みません。</p>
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
 <figure class="rules-trace"><div><small>自分の緑の列</small><b>3</b></div><span aria-hidden="true">→</span><div><small>ここに置く</small><b>6</b></div><span aria-hidden="true">→</span><div class="rules-no"><small>あとからは不可</small><b>5</b></div><figcaption>3の次に6を置く例。3と6の間に5を差し込むことはできません。</figcaption></figure>
 <p>6を置いたら、山札または共有の捨て札から1枚引いて相手の番。逆に6を捨てれば、相手がそれを取ることもあります。</p>
</section>
<section class="rules-leg" id="score"><p class="rules-mark">04　終了と得点</p><h2>18点を並べても、遠征の収支は−2点。</h2>
 <p>山札の最後の1枚が引かれたら、その回は終了。各色で数字の合計から遠征費20点を引きます。一枚も出していない色は0点です。</p>
 <div class="rules-total"><span>3 ＋ 6 ＋ 9</span><span>− 20</span><strong>＝ −2点</strong></div>
 <p>この例は賭けカードなし。賭けカードがある列は、遠征費を引いたあとの点（マイナスも含む）が、1枚なら2倍、2枚なら3倍、3枚なら4倍です。8枚以上なら、そのあと20点を足します。全色の点を合計し、3回の合計で競います。</p>
</section>
<section class="rules-leg" id="mistakes"><p class="rules-mark">05　迷ったら</p><h2>迷いやすい三つのルール</h2>
 <dl><dt>出した数字の間にあとから足せる？</dt><dd>いいえ。列の端に、直前より大きい数だけを足せます。</dd><dt>数字を置いたあとに賭けられる？</dt><dd>いいえ。その色の最初の数字札を置く前だけです。</dd><dt>捨て札から引くと山札は減る？</dt><dd>減りません。終了するのは山札の最後を引いた時です。</dd></dl>
</section>
<footer class="rules-sources"><p>図はゲームの仕組みを示す独自の模式図です。実物や公式カードの絵ではありません。</p><a href="https://www.groupsne.co.jp/products/bg/lostcities/original.html">グループSNE：オリジナル版</a><a href="https://www.thamesandkosmos.com/manuals/full/691821_LC_Card_Game.pdf">KOSMOS：カードゲーム公式説明書（英語）</a></footer>
</article>""",
        RULES_GUIDES["lost-cities"],
        extra=f'<link rel="stylesheet" href="{asset("rules-expedition.css")}">',
    )
