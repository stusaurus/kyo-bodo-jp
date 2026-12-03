"""Editorial Bandido rules diagrams. No component art or playable simulation."""

RULES_BANDIDO_PATH = "guides/rules/bandido/"


def _plan(key, label, desc, paths, opens=(), cut=(), barrier=()):
    """Draw anonymous tunnel topology, deliberately without any card outlines."""
    lines = "".join(f'<path d="{d}"/>' for d in paths)
    added = "".join(f'<path d="{d}"/>' for d in cut)
    unfinished = "".join(f'<circle cx="{x}" cy="{y}" r="7"/>' for x, y in opens)
    blocks = "".join(
        f'<path d="M{x-5} {y-6}l10 12m0-12-10 12"/>' for x, y in barrier
    )
    return f'''<svg viewBox="0 0 290 160" role="img" aria-labelledby="{key}-title {key}-alt">
<title id="{key}-title">{label}</title><desc id="{key}-alt">{desc}</desc>
<g class="bd-plan-grid"><path d="M19 20h252v120H19ZM19 50h252M19 80h252M19 110h252M61 20v120m42-120v120m42-120v120m42-120v120m42-120v120"/></g>
<g class="bd-plan-path">{lines}</g><g class="bd-plan-added">{added}</g>
<g class="bd-plan-open">{unfinished}</g><g class="bd-plan-barrier">{blocks}</g></svg>'''


def _start(key, count):
    ends = [(45, 45), (95, 26), (195, 26), (245, 45), (218, 123), (72, 123)]
    paths = ("M45 45h48l32 33h20", "M95 26v19l34 33h16",
             "M195 26v19l-34 33h-16", "M245 45h-48l-32 33h-20",
             "M218 123h-34l-39-45", "M72 123h34l39-45")
    return _plan(key, f"出口が{count}本あるスタート",
                 f"中心から延びる道の、まだ開いている先に丸が{count}個あります。",
                 paths[:count], ends[:count])


def render_bandido_rules(shell, u, asset):
    fork_before = _plan("bd-fork-a", "分岐の手前", "左の通路の右端が1か所開いています。",
                        ["M40 80h110"], [(150, 80)])
    fork_after = _plan("bd-fork-b", "分岐をつないだあと", "延ばした通路が上下に分かれ、開いた先が2か所になりました。",
                       ["M40 80h110"], [(239, 42), (239, 118)],
                       ["M150 80h38l27-38h24", "M188 80l27 38h24"])
    loop_before = _plan("bd-loop-a", "向き合う二つの出口", "上と下の通路の右端がそれぞれ開いています。",
                        ["M48 47h129", "M48 113h129", "M48 47v66"], [(177, 47), (177, 113)])
    loop_after = _plan("bd-loop-b", "二つの出口が道でつながった",
                       "右側に曲がる道を足して輪にしたので、この部分に開いた先はありません。",
                       ["M48 47h129", "M48 113h129", "M48 47v66"], (),
                       ["M177 47h24q21 0 21 21v24q0 21-21 21h-24"])
    mismatch = _plan("bd-mismatch", "道の高さがずれている",
                     "左の通路の端が右下の通路と合わず、つなげられません。",
                     ["M45 60h84", "M161 105h84"], [(129, 60)], (), [(146, 80)])
    return shell(
        "バンディドの遊び方を詳しく｜準備・手番・協力のコツ",
        "1〜4人用協力カードゲーム『バンディド』の遊び方。5本か6本の出口を選ぶ準備、カードの置き方、分岐とループの例、勝敗を独自の模式図で解説。",
        f'''<article class="bd-guide">
<header class="bd-mast">
 <a class="bd-back" href="{u('games/bandido/')}">バンディドの作品情報へ</a>
 <p class="bd-number">地下通路 記録 01 <span>協力ゲームの遊び方</span></p>
 <h1>バンディドの遊び方</h1>
 <p class="bd-lead">全員で通路をつなぎ、開いている出口をなくす。<br>カードを足すほど出口が増えることもある、脱走阻止の協力ゲームです。</p>
 <p class="bd-meta">1〜4人・約15分・6歳から ／ 基本ゲームの解説</p>
</header>
<nav class="bd-toc" aria-label="このページの目次"><a href="#setup">準備</a><a href="#turn">手番</a><a href="#example">図で見る一手</a><a href="#finish">勝敗</a><a href="#pitfalls">よくある間違い</a></nav>
<section class="bd-section" id="setup"><p class="bd-number">01 / 準備</p><h2>中央にスタートカード。<br>手札は1人3枚。</h2>
 <ol><li>スタートカードの面を選び、広めの机の中央に置きます。初めてなら出口5本、慣れたら6本の面を使います。</li><li>残りのカードを混ぜ、1人に3枚ずつ配ります。残りは裏向きに重ねて山札に。</li><li>一番年下の人から始めます。手札は持ち主だけが見ます。</li></ol>
 <div class="bd-pair">
  <figure>{_start("bd-start5", 5)}<figcaption><strong>出口5本</strong> 初めてのときに</figcaption></figure>
  <figure>{_start("bd-start6", 6)}<figcaption><strong>出口6本</strong> 通常の難しさ</figcaption></figure>
 </div>
 <p class="bd-key"><span aria-hidden="true"></span>白い丸は、まだ閉じていない通路の端。図は出口の本数だけを表し、実物の配置とは異なります。</p>
</section>
<section class="bd-section" id="turn"><p class="bd-number">02 / 手番</p><h2>1枚つなぐ。置いたら1枚引く。</h2>
 <ol class="bd-protocol"><li><strong>手札から1枚を場へ</strong>少なくとも一つ、すでにある通路とぴったりつながる向き・場所に置きます。接する辺に通路が来るなら、向こう側にも同じ位置に通路が必要です。</li><li><strong>山札から1枚を補充</strong>置いたあと、山札から1枚引きます。まだ勝敗が決まっていなければ次の人の番です。</li></ol>
 <aside class="bd-note"><h3>場に置けるカードがないとき</h3><p>手札を山札のいちばん下に戻し、新しく3枚を引きます。どこを閉じるかの相談はできますが、手札そのものはほかの人に見せません。</p></aside>
</section>
<section class="bd-section" id="example"><p class="bd-number">03 / 図で見る一手</p><h2>どの出口を閉じる？<br>置く前に、開いた端を数える。</h2>
 <div class="bd-example"><h3>例A｜つなげたのに、出口が増える</h3><p>残り1か所を閉じたいところで分岐をつなぐと、元の端はつながる一方で、新しい端が2か所できます。</p>
 <div class="bd-pair"><figure>{fork_before}<figcaption><strong>置く前</strong> この部分の開いた端：1</figcaption></figure><figure>{fork_after}<figcaption><strong>置いたあと</strong> この部分の開いた端：2</figcaption></figure></div></div>
 <div class="bd-example"><h3>例B｜行き止まり以外でも閉じられる</h3><p>二つの端を同時につなげて輪にできれば、この部分の開いた端はなくなります。図は通路のつながりだけを抜き出した例で、実在するカードの絵や組み合わせを示すものではありません。</p>
 <div class="bd-pair"><figure>{loop_before}<figcaption><strong>つなぐ前</strong> この部分の開いた端：2</figcaption></figure><figure>{loop_after}<figcaption><strong>輪にすると</strong> この部分の開いた端：0</figcaption></figure></div></div>
</section>
<section class="bd-section" id="finish"><p class="bd-number">04 / 勝敗</p><h2>開いた通路を探す。<br>残り0なら、全員で勝ち。</h2>
 <div class="bd-outcome"><div><strong>全員の勝ち</strong><p>どの通路にも開いた端がない。行き止まりと輪を組み合わせても構いません。</p></div><div><strong>全員の負け</strong><p>出口を残したまま山札が尽きる、またはどうしても続けられない。日本向け販売元の説明に沿っています。</p></div></div>
</section>
<section class="bd-section" id="pitfalls"><p class="bd-number">05 / よくある間違い</p><h2>置ける向きと、よい一手は別。</h2>
 <figure class="bd-mismatch">{mismatch}<figcaption>通路同士がぴったり合わない例。このままでは置けません。</figcaption></figure>
 <dl><dt>近くに置けば、通路がつながったことになる？</dt><dd>いいえ。道の端と端がぴったり合う必要があります。となり合う通路を壁で切らないよう確認します。</dd><dt>分岐が増える手はルール違反？</dt><dd>正しくつながれば置けます。ただし、その後に閉めにくい端を作らないか見ておきましょう。</dd><dt>全員で手札を広げて考えてよい？</dt><dd>相談はできますが、手札は見せません。机の上に出た通路を見ながら、どちらの出口を優先するか話せます。</dd></dl>
</section>
<footer class="bd-sources"><p>独自の模式図のみを使用しています。実際のカード、配置例、公式イラストを掲載したものではありません。版ごとの表記は同梱の説明書をご確認ください。</p><ul><li><a href="https://helvetiq.com/media/hexaattachment/products/attachments/bandido_rules_WEB.pdf">Helvetiq：公式説明書（PDF・英語ほか）</a></li><li><a href="https://suppe.sugorokuya.jp/items/190126">すごろくや：日本向け版の作品情報</a></li><li><a href="https://item.rakuten.co.jp/boardgame-sugorokuya/hq0001rkt/">すごろくや：日本向け版の遊び方・終了条件</a></li></ul></footer>
</article>''',
        RULES_BANDIDO_PATH,
        extra=f'<link rel="stylesheet" href="{asset("rules-bandido.css")}">',
    )
