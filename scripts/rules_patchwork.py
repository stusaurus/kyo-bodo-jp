"""Patchwork editorial rules: CSS diagrams are not game artwork or components."""

PATH = "guides/rules/patchwork/"
OFFICIAL_PDF = "https://www.lookout-spiele.de/upload/en_patchworkre.html_PWNR_Rulebook_EN_web.pdf"
JP_PRODUCT = "https://hobbyjapan.games/patchwork/"
PUBLISHER_REVISED = "https://www.lookout-spiele.de/en/games/patchworkre.html"


def bonus_patch_cells(complete):
    """Illustration of covered squares, not an assertion about available pieces."""
    block = {(x, y) for x in range(7) for y in range(7)}
    return block if complete else (block - {(3, 3)}) | {(7, 3)}


def _bonus_swatch(kind, complete):
    covered = bonus_patch_cells(complete)
    title = "49マスがひとつの7×7" if complete else "同じ49マスでも真ん中に穴"
    desc = ("9×9の布のうち、枠の内側に穴がありません。" if complete else
            "枠の中心が一マス空いています。枠の外に一マス縫っても、内側の穴は埋まりません。")
    paths = {i: [] for i in range(4)}
    for x, y in sorted(covered):
        color = ((x // 2) + (y // 2) * 3) % 4
        paths[color].append(f"M{9 + 14*x} {9 + 14*y}h13v13h-13Z")
    seams = "".join(f'<path class="pw-square-fabric pw-square-fabric-{n}" d="{"".join(ds)}"/>' for n, ds in paths.items())
    miss = ("" if complete else '<path class="pw-square-cross" d="M54 53l8 8m0-8-8 8"/>'
                                '<rect class="pw-square-extra" x="107" y="51" width="13" height="13"/>')
    return f'''<svg viewBox="0 0 142 142" role="img" aria-labelledby="{kind}-title" aria-describedby="{kind}-desc" data-pw-covered="{len(covered)}">
<title id="{kind}-title">{title}</title><desc id="{kind}-desc">{desc}</desc>
<defs>
 <pattern id="{kind}-grid" patternUnits="userSpaceOnUse" x="8" y="8" width="14" height="14"><path d="M0 14V0h14" fill="none" stroke="#bca78f" stroke-width="1.25"/></pattern>
 <pattern id="{kind}-weave" patternUnits="userSpaceOnUse" width="4" height="4"><path d="M0 1h4M1 0v4" fill="none" stroke="#fff3df" stroke-opacity=".19" stroke-width=".65"/></pattern>
</defs>
<rect class="pw-square-cloth" x="8" y="8" width="126" height="126"/>
<rect x="8" y="8" width="126" height="126" fill="url(#{kind}-grid)"/>
{seams}<rect x="8" y="8" width="126" height="126" fill="url(#{kind}-weave)"/>
<rect class="pw-square-frame" x="8" y="8" width="98" height="98"/>
{miss}</svg>'''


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
        "初めてのパッチワークを準備から終了まで。取れる布の範囲、ボタンと時間、続けて動ける条件、空きマスの得点を図と計算例で解説。",
        f'''<article class="pw-rules" aria-labelledby="pw-title">
<header class="pw-mast">
 <div class="pw-trail"><a href="{u('games/patchwork/')}">パッチワークの作品情報</a><span>／ 遊び方</span></div>
 <div class="pw-hem" aria-hidden="true"></div>
 <p class="pw-label">仕立て帳 / 2025年新版・日本語版</p>
 <h1 id="pw-title">パッチワークの<wbr><span class="pw-title-term">遊び方</span></h1>
 <p class="pw-lead">この布はぴったり。でも、取ると時間が進む。</p>
 <p class="pw-scope">2人で自分の9×9マスのキルトを作ります。得点は、残したボタンから空きマスの失点を引くのが基本です。</p>
 <p class="pw-first-read"><b>最初に覚えること</b><span>布を取るとボタンを払い、取らずに進むとボタンが増える。</span></p>
 <svg class="pw-sampler" viewBox="0 0 470 122" role="img" aria-label="布見本、糸、ボタンを並べた仕立て帳の挿絵。付属品や配置を再現した図ではありません。">
  <defs><pattern id="pw-thread" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 1h4M1 0v4" stroke="#50372f" stroke-opacity=".14" stroke-width=".75"/></pattern><pattern id="pw-dots" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="#f1dcb6"/><circle cx="9" cy="9" r="1.3" fill="#f1dcb6"/></pattern></defs>
  <path d="M15 93q66 18 119-7t103 3 86-6 118-24" stroke="#8f5c59" fill="none" stroke-width="1.6" stroke-dasharray="3 4"/>
  <g transform="rotate(-9 87 58)"><rect x="44" y="17" width="98" height="78" rx="4" fill="#ab7a79"/><rect x="44" y="17" width="98" height="78" rx="4" fill="url(#pw-dots)"/><path d="M52 25h82v62H52Z" fill="none" stroke="#f4e4cb" stroke-dasharray="3 4"/></g>
  <g transform="rotate(7 148 56)"><rect x="110" y="20" width="112" height="77" rx="3" fill="#688e82"/><rect x="110" y="20" width="112" height="77" rx="3" fill="url(#pw-thread)"/><path d="M116 30h100M116 36h100m-100 41h100m-100 6h100" stroke="#b8c1a0" stroke-width="1.5" opacity=".8"/><path d="M120 29h92v62h-92Z" fill="none" stroke="#f6e9ce" stroke-dasharray="3 4"/></g>
  <path d="M226 45q32-25 81-1t39 37q-9 12-24 2t16-23q28-12 78 3" fill="none" stroke="#8b5153" stroke-width="2.4" stroke-linecap="round"/>
  <g fill="#b78d5f" stroke="#7b513e" stroke-width="2"><circle cx="271" cy="60" r="19"/><circle cx="289" cy="96" r="13"/><circle cx="387" cy="51" r="20"/></g>
  <g fill="#5f4136"><circle cx="267" cy="57" r="2.1"/><circle cx="275" cy="57" r="2.1"/><circle cx="267" cy="64" r="2.1"/><circle cx="275" cy="64" r="2.1"/><circle cx="286" cy="96" r="1.7"/><circle cx="292" cy="96" r="1.7"/><circle cx="383" cy="48" r="2.1"/><circle cx="391" cy="48" r="2.1"/><circle cx="383" cy="55" r="2.1"/><circle cx="391" cy="55" r="2.1"/></g>
 </svg>
</header>
<nav class="pw-toc" aria-label="このページの目次">
 <a href="#pw-setup">準備</a><a href="#pw-turn">手番</a><a href="#pw-example">一手の例</a><a href="#pw-score">終了・得点</a><a href="#pw-check">迷ったとき</a>
</nav>
<section class="pw-section" id="pw-setup" aria-labelledby="pw-setup-title">
 <p class="pw-label">01 / テーブルを整える</p><h2 id="pw-setup-title">中央は共有。キルトは一人に一枚。</h2>
 <figure class="pw-setting" aria-label="卓上の模式図">
  <div class="pw-board"><span>自分</span><b>キルト盤</b><small>時間コマ・ボタン5個</small></div>
  <div class="pw-center"><b>共有の時間ボード</b><span class="pw-setup-start">スタートに時間コマを2個</span><small>1マスの特別タイルは印へ<br>通常の布はボードの外側へ</small></div>
  <div class="pw-board"><span>相手</span><b>キルト盤</b><small>時間コマ・ボタン5個</small></div>
  <div class="pw-start-rim" role="img" aria-label="通常の布を囲む順に並べ、1×2の布と次の布の間に共通コマを置く">
   <span class="pw-start-direction">外側・時計回り →</span><span class="pw-start-chip">最小の布 <b>1×2</b></span><span class="pw-start-pin">共通コマ</span><span class="pw-start-chip">次の布</span>
  </div>
  <figcaption>卓上の位置と、外周の並びを示した図。7×7ボーナスは時間ボードに載せず脇に置きます。</figcaption>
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
 <p>自分はマス2、相手はマス4。共通コマの先の2枚目に、<strong>ボタン2個・時間2マス</strong>で買える布があり、自分のキルトに収まるとします。手持ちは5個。今ある布の収入は1個分、選んだ布を加えると2個分です。</p>
 <div class="pw-example">
  <figure class="pw-fit"><div class="pw-fabric" role="img" aria-label="キルト盤の一部。既にある布と重ならず、例のL字の3マスを置いたところ">{fabric}</div>
  <figcaption>盤の一部の例。<b>太い縫い目</b>の3マスが、今置いた布。説明用の模様・形であり、製品のタイルを再現していません。</figcaption></figure>
  <div class="pw-example-copy"><h3>ボタン2個を払い、時間を2マス進める</h3>
    <div class="pw-trace" role="img" aria-label="自分は2から3の収入印を通り、相手がいる4に到達。布を取らずに進む場合は5まで">{timeline}</div>
    <p>布を置いてから、2 → 3 → 4と進みます。収入印のある3では、今置いた布も含め、キルト全体に描かれたボタンを数えます。</p>
    <p>4では相手のコマの上に重ねるので、次も自分。取らずに進む場合は2から5まで進み、収入印は通りますが、新しい布がないので収入は1個のままです。</p>
  </div>
 </div>
 <div class="pw-ledger" aria-label="同じ場面で取る場合と見送る場合の比較">
  <div><h3>取る：4に着く</h3><p class="pw-calc"><span>手持ち 5</span><span>購入 −2</span><span>収入 ＋2</span></p><p><strong>残り5個</strong>。布が増え、次も自分。</p></div>
  <div><h3>見送る：5に着く</h3><p class="pw-calc"><span>手持ち 5</span><span>進行 ＋3</span><span>収入 ＋1</span></p><p><strong>残り9個</strong>。布は増えず、次は相手。</p></div>
 </div>
</section>
<section class="pw-section" id="pw-score" aria-labelledby="pw-score-title">
 <p class="pw-label">04 / 縫い終わったら</p><h2 id="pw-score-title">空きマス1つにつき、2点引く。</h2>
 <p>二人とも時間ボードのゴールに到達したら終了。手元のボタン1個分が1点、空きマス1つが−2点です。先に<strong>連続した7×7の正方形</strong>を埋めた人だけが特別タイルを受け取り、最後に7点を足します。</p>
 <div class="pw-square-check">
  <h3>49マスあっても、穴があると完成しない</h3>
  <div class="pw-square-pair">
   <figure>{_bonus_swatch("pw-seven-full", True)}<figcaption><strong>7×7が完成</strong><span>点線の中は全部埋まっている。</span></figcaption></figure>
   <figure>{_bonus_swatch("pw-seven-broken", False)}<figcaption><strong>まだ完成しない</strong><span>外に布を足しても、中の穴は残る。</span></figcaption></figure>
  </div>
  <p>どちらも布で覆ったのは49マス。点線のような穴のない正方形を、相手より先に作るのが条件です。位置は盤のどこでも構いません。</p>
 </div>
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
 <p><b>対象は2025年11月発売の日本語版。</b> ホビージャパンの国内情報と、Lookout Spieleの2025年新版ルールを照合しました。版元によると、新版では箱や布のデザインが変わりましたが、基本ルールは同じです。季節版など個別の仕様はこのページの対象外です。</p>
 <p>図は位置関係や判断を示す独自の模式図です。公式の盤面・部品の絵柄や試遊ではありません。</p>
 <a href="{JP_PRODUCT}">ホビージャパン：日本語版の商品情報</a>
 <a href="{PUBLISHER_REVISED}">Lookout Spiele：2025年新版の情報</a>
 <a href="{OFFICIAL_PDF}">Lookout Spiele：2025年新版の公式説明書（英語）</a>
</footer>
</article>''',
        PATH,
        extra=f'<link rel="stylesheet" href="{asset("rules-patchwork.css")}">',
    )
