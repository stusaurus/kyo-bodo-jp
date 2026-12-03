"""Patchwork editorial rules: CSS diagrams are not game artwork or components."""

PATH = "guides/rules/patchwork/"
OFFICIAL_PDF = "https://www.lookout-spiele.de/upload/en_patchworkre.html_PWNR_Rulebook_EN_web.pdf"
JP_PRODUCT = "https://hobbyjapan.games/patchwork/"


def render_patchwork_rules(shell, u, asset):
    """Static complete-enough reference guide; no play state or scripted interactions."""
    ring = "".join(
        f'<li class="{style}"><strong>{label}</strong><small>{hint}</small></li>'
        for style, label, hint in (
            ("pw-pin", "共通コマ", "ここから数える"),
            ("pw-slot", "1枚目", "選べる"),
            ("pw-slot pw-selected", "2枚目", "この例で選ぶ"),
            ("pw-slot", "3枚目", "選べる"),
            ("pw-slot pw-outside", "4枚目", "選べない"),
        )
    )
    timeline = "".join(
        f'<span class="{style}">{number}<small>{label}</small></span>'
        for style, number, label in (
            ("pw-now", 2, "自分"),
            ("pw-income", 3, "収入印"),
            ("pw-other", 4, "相手・着地"),
            ("pw-after", 5, "見送り先"),
        )
    )
    # Four-by-five excerpt, only to illustrate a legal placement:
    # original existing tiles at (0,0),(0,1),(1,0),(2,4),(3,3),(3,4);
    # chosen L at (1,1),(1,2),(2,2), none overlap; outside area isn't inferred.
    fabric = "".join(
        f'<i class="{color}"></i>'
        for color in (
            "pw-sewn", "pw-sewn", "", "", "",
            "pw-sewn", "pw-new", "pw-new", "", "",
            "", "", "pw-new", "", "pw-sewn",
            "", "", "", "pw-sewn", "pw-sewn",
        )
    )
    return shell(
        "パッチワークの遊び方を詳しく｜準備・手番・得点",
        "初めてのパッチワークを準備から終了まで。取れる布の範囲、ボタンと時間、続けて動ける条件、空きマスの得点を四つの図で解説。",
        f'''<article class="pw-rules" aria-labelledby="pw-title">
<header class="pw-mast">
 <div class="pw-trail"><a href="{u('games/patchwork/')}">パッチワークの作品情報</a><span>／ 遊び方</span></div>
 <div class="pw-hem" aria-hidden="true"></div>
 <p class="pw-label">仕立て帳　01 / 基本ルール</p>
 <h1 id="pw-title">パッチワークの遊び方</h1>
 <p class="pw-lead">この布はぴったり。でも、取ると時間が進む。</p>
 <p class="pw-scope">2人で自分の9×9マスのキルトを作ります。形だけでなく、ボタンと残り時間も大切。最後に、手元のボタンを残しつつ空きマスを減らした人が有利です。</p>
</header>
<nav class="pw-toc" aria-label="このページの目次">
 <a href="#pw-setup">準備</a><a href="#pw-turn">手番</a><a href="#pw-example">一手の例</a><a href="#pw-score">終了・得点</a><a href="#pw-check">迷ったとき</a>
</nav>
<section class="pw-section" id="pw-setup" aria-labelledby="pw-setup-title">
 <p class="pw-label">01 / テーブルを整える</p><h2 id="pw-setup-title">中央は共有。キルトは一人に一枚。</h2>
 <figure class="pw-setting" aria-label="卓上：キルト盤は一人一枚、時間ボードと布タイルは共有">
  <div class="pw-board"><span>自分</span><b>キルト盤</b><small>時間コマ・ボタン5個</small></div>
  <div class="pw-center"><span aria-hidden="true">◇ ◇ ◇</span><b>共有の時間ボード</b><small>外側を布で囲む</small><span aria-hidden="true">◇ ◇ ◇</span></div>
  <div class="pw-board"><span>相手</span><b>キルト盤</b><small>時間コマ・ボタン5個</small></div>
  <figcaption>位置関係だけを示した仕立て帳の図です。</figcaption>
 </figure>
 <ol class="pw-order">
  <li>各自がキルト盤1枚・時間コマ1個・ボタン5個分を取ります。残りのボタンは共有の予備へ。</li>
  <li>中央に時間ボードを置きます（裏表でルールは同じ）。両方の時間コマをスタートに置きます。通常の布タイルは、時間ボードを囲むように並べます。</li>
  <li>いちばん小さな1×2の通常タイルの、時計回りで直後に共通コマを置きます。1マスの特別タイルは時間ボードの指定位置へ。7×7完成ボーナスは脇に置きます。</li>
  <li>いちばん最近、針を使った人から始めます。</li>
 </ol>
</section>
<section class="pw-section" id="pw-turn" aria-labelledby="pw-turn-title">
 <p class="pw-label">02 / 二つの選択</p><h2 id="pw-turn-title">時間コマが後ろの人が、次に動く。</h2>
 <p>二人のコマが同じマスなら、上に重なっている人が手番です。手番では<strong>布を取る</strong>か<strong>取らずに進む</strong>かのどちらかを選びます。</p>
 <figure class="pw-ring">
  <div class="pw-diagram-heading"><strong>円の一部を開いて見る</strong><span>時計回り →</span></div>
  <ol aria-label="共通コマから時計回りに1枚目、2枚目、3枚目、4枚目の順">{ring}</ol>
  <figcaption>共通コマの直後の1〜3枚が候補。4枚目は、たとえ置きたい形でもこの手番には取れません。</figcaption>
 </figure>
 <div class="pw-branches">
  <div class="pw-branch pw-buy"><h3>布を取る</h3><p>候補から1枚選び、まず共通コマをその布の位置へ。表示された数のボタンを予備へ払い、布をキルト盤に置きます。最後に布に示されたマス数だけ自分の時間コマを進めます。</p><p>布は回したり裏返したりできます。盤からはみ出さず、他の布に重ねないように置きます。置いた布はあとで動かせません。</p></div>
  <div class="pw-branch pw-pass"><h3>取らずに進む</h3><p>布を取らずに、自分の時間コマを相手のすぐ1マス先へ進めます。進んだマス1つにつきボタン1個分を入手。共通コマは動かしません。</p><p>相手がゴールにいるなら自分もそこで止まり、実際に進んだマス数の分だけ受け取ります。</p></div>
 </div>
 <div class="pw-cues"><h3>時間ボードの印に来たら</h3><p><strong>収入印：</strong>キルトに置いた布に描かれたボタンを合計し、その分を予備から受け取ります。布の購入費とは別です。</p><p><strong>1マスの特別タイル：</strong>その印に先に到達、または通過した人が取って、すぐ置きます。どちらの手番の選択でも、到達・通過した印は処理します。</p></div>
</section>
<section class="pw-section" id="pw-example" aria-labelledby="pw-example-title">
 <p class="pw-label">03 / 盤上の一手</p><h2 id="pw-example-title">同じマスに追いついた。もう一度自分の番。</h2>
 <p>自分はマス2、相手はマス4。共通コマの先の2枚目に、<strong>ボタン2個・時間2マス</strong>で買える布があり、自分のキルトに収まるとします。</p>
 <div class="pw-example">
  <figure class="pw-fit"><div class="pw-fabric" role="img" aria-label="キルト盤の一部。既にある布と重ならず、例のL字の3マスを置いたところ">{fabric}</div>
  <figcaption>盤の一部の例。<b>太い縫い目</b>の3マスが、今置いた布。実際のタイルの柄・配置例ではありません。</figcaption></figure>
  <div class="pw-example-copy"><h3>ボタン2個を払い、時間を2マス進める</h3>
    <div class="pw-trace" role="img" aria-label="自分は2から3の収入印を通り、相手がいる4に到達。布を取らずに進む場合は5まで">{timeline}</div>
    <p>布を置いてから、2 → 3 → 4と進みます。収入印のある3では、今置いた布も含め、キルト全体に描かれたボタンを数えます。</p>
    <p>4では相手のコマの上に重ねるので、次も自分。もし布を<strong>取らずに進む</strong>なら2から5まで進み、進行分のボタン3個に加えて、3の収入印も処理します。その場合、次は相手の番です。</p>
  </div>
 </div>
</section>
<section class="pw-section" id="pw-score" aria-labelledby="pw-score-title">
 <p class="pw-label">04 / 縫い終わったら</p><h2 id="pw-score-title">空きマス1つにつき、2点引く。</h2>
 <p>二人とも時間ボードのゴールに到達したら終了。手元のボタン1個分が1点、空きマス1つが−2点です。先に<strong>連続した7×7の正方形</strong>を埋めた人だけが特別タイルを受け取り、最後に7点を足します。</p>
 <figure class="pw-score-table">
  <div class="pw-score-row"><span>手元のボタン15</span><span>特別タイル ＋7</span><span>空き4 × −2</span><strong>14点</strong></div>
  <div class="pw-score-row"><span>手元のボタン18</span><span>特別タイルなし</span><span>空き3 × −2</span><strong>12点</strong></div>
  <figcaption>計算例。得点が高い人の勝ち。同点なら、先にゴールした人の勝ちです。</figcaption>
 </figure>
</section>
<section class="pw-section" id="pw-check" aria-labelledby="pw-check-title">
 <p class="pw-label">05 / あれ？と思ったら</p><h2 id="pw-check-title">つまずきやすい四つの点</h2>
 <dl class="pw-faq">
  <dt>手番は必ず交代？</dt><dd>いいえ。後ろの人が動きます。同じマスに着いたら、今動いたコマを上に重ね、その人がまた動きます。</dd>
  <dt>ボタンが足りない・布が入らないときは？</dt><dd>その布は取れません。3枚の範囲で取って置ける別の布を探すか、取らずに進みます。</dd>
  <dt>49マス埋めたら7×7の特別タイル？</dt><dd>単に49マス以上が埋まっていても不可。穴のない、縦7×横7の正方形を先に作る必要があります。</dd>
  <dt>収入印ちょうどに止まらないと、ボタンはもらえない？</dt><dd>いいえ。着地しても通り過ぎても数えます。通常の布を買った手番なら、新しい布を置いてから時間コマを動かします。</dd>
 </dl>
</section>
<footer class="pw-sources">
 <p>図は選択や位置関係を説明する独自の模式図です。実物、製品の絵柄や試遊ではありません。</p>
 <a href="{JP_PRODUCT}">ホビージャパン：日本語版の商品情報</a>
 <a href="{OFFICIAL_PDF}">Lookout Spiele：2025年新版の公式説明書（英語）</a>
</footer>
</article>''',
        PATH,
        extra=f'<link rel="stylesheet" href="{asset("rules-patchwork.css")}">',
    )
