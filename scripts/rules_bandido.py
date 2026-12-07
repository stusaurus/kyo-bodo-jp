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



def _join(key, fits):
    """Board-space alignment, not a depiction of two real cards."""
    title = "境目で道が合う" if fits else "境目で道がずれる"
    desc = ("左右の通路が境目の同じ位置にあり、一本につながります。" if fits else
            "左の通路は境目の上、右の通路は境目の下にあり、つながりません。")
    right_y = 50 if fits else 76
    status = ('<circle cx="100" cy="50" r="9"/>' if fits else
              '<path d="M94 45l12 12m0-12L94 57M94 70l12 12m0-12L94 82"/>')
    return f'''<svg viewBox="0 0 200 105" role="img" aria-labelledby="{key}-title">
<title id="{key}-title">{title}</title><desc>{desc}</desc>
<path d="M100 12v81" class="bd-joint-seam"/>
<path d="M21 50h79M100 {right_y}h79" class="bd-joint-route"/>
<g class="bd-joint-status {'bd-joint-yes' if fits else 'bd-joint-no'}">{status}</g>
</svg>'''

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
 <p class="bd-meta">1〜4人・約15分・6歳から ／ 日本向け基本版の解説</p>
 <svg class="bd-cutaway" viewBox="0 0 620 158" role="img" aria-label="地層をくぐる地下通路のイメージ。遊び方の図ではなく、このページのために描いた断面。">
  <defs><linearGradient id="bd-geode" x2="0" y2="1"><stop stop-color="#345d5e"/><stop offset="1" stop-color="#101e29"/></linearGradient><pattern id="bd-strata" width="29" height="16" patternUnits="userSpaceOnUse"><path d="M0 8h13l4-4h12M0 15h9" fill="none" stroke="#80ada4" stroke-opacity=".18"/></pattern></defs>
  <rect width="620" height="158" fill="url(#bd-geode)"/><rect width="620" height="158" fill="url(#bd-strata)"/>
  <path d="M0 18q45-10 105 0t116 6 128-10 138 7 133-8v30q-71 14-132 0t-115 4-104-3-132 10T0 42Z" fill="#d5b585" opacity=".67"/>
  <path d="M0 49q72 17 138 5t141 0 133-4 115 2 93-2m-620 70q63 15 119 0t132 6 143-2 98 10 128 1" fill="none" stroke="#9d9b7a" stroke-width="2" opacity=".66"/>
  <path d="M125 31v45q0 14 15 14h114q12 0 19-9l15-19q9-8 21-8h102m-157 36 24 27q10 11 23 11h79q12 0 22-10l41-44q11-12 29-12h40" fill="none" stroke="#102f38" stroke-width="20" stroke-linejoin="round"/>
  <path d="M125 31v45q0 14 15 14h114q12 0 19-9l15-19q9-8 21-8h102m-157 36 24 27q10 11 23 11h79q12 0 22-10l41-44q11-12 29-12h40" fill="none" stroke="#ecd2a0" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="2 6"/>
  <circle cx="411" cy="54" r="8" fill="#162d34" stroke="#eccf99" stroke-width="2.5"/><circle cx="512" cy="62" r="8" fill="#162d34" stroke="#eccf99" stroke-width="2.5"/>
  <path d="M103 24h44m-40 5h35m-31 10h27m-27 8h27m-27 8h27M559 14v132" stroke="#edd09b" stroke-width="2"/>
  <path d="M550 22h17m-17 19h13m-13 19h17m-17 19h13m-13 19h17m-17 19h13m-13 19h17" stroke="#edd09b" stroke-width="2"/>
 </svg>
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
 <div class="bd-join-check">
 <h3>カードの境目で道を確認</h3>
 <div class="bd-pair">
  <figure>{_join("bd-join-yes", True)}<figcaption><strong>置ける例</strong> 点線の同じ位置で合う</figcaption></figure>
  <figure>{_join("bd-join-no", False)}<figcaption><strong>置けない例</strong> 出口が相手の壁に当たる</figcaption></figure>
 </div>
 <p>点線が2枚の境目。実際は、接する辺をひとつずつすべて確認します。</p>
 </div>
 <aside class="bd-swap" id="bd-no-fit" aria-labelledby="bd-swap-title">
  <p class="bd-swap-kicker">地下通路記録 / 手づまり</p>
  <h3 id="bd-swap-title">どの1枚も置けない。<br>手札を山札の下へ。</h3>
  <p class="bd-swap-intro">手札のどれも場につなげられないときだけ、手札を入れ替えられます。置ける札があるけれど、温存したいときの交換ではありません。</p>
  <div class="bd-swap-grid">
   <figure class="bd-bench bd-bench-return"><svg viewBox="0 0 232 138" role="img" aria-labelledby="bd-return-title bd-return-desc">
    <title id="bd-return-title">伏せた手札を山札の下に入れる</title><desc id="bd-return-desc">左に手札3枚を表す小さな層。曲がる矢印が右の山札の底へ向かいます。</desc>
    <defs><pattern id="bd-stone-swap" width="13" height="8" patternUnits="userSpaceOnUse"><path d="M1 7l5-2m1-4 4 1" stroke="#8eb7a5" stroke-opacity=".26" stroke-width=".65"/></pattern></defs>
    <path d="M11 120h210m-201-5h193" fill="none" stroke="#536f66" stroke-width="2"/>
    <g fill="#637e70" stroke="#152f32" stroke-width="2"><path d="m16 55 27-10 33 9-27 10z"/><path d="m16 47 27-10 33 9-27 10z"/><path d="m16 39 27-10 33 9-27 10z" fill="#b1a276"/></g>
    <path d="M156 58l28-13 35 12v40l-31 13-32-12z" fill="#345f5d" stroke="#9db497" stroke-width="2"/>
    <path d="M156 58l28-13 35 12v40l-31 13-32-12z" fill="url(#bd-stone-swap)"/>
    <path d="m158 61 30 11 28-12m-58 10 30 11 28-12m-58 10 30 11 28-12m-58 10 30 11 28-12" fill="none" stroke="#90a58b" opacity=".62"/>
    <path d="M45 67q9 37 50 40h54m-9-8 10 8-10 7" fill="none" stroke="#ffe2a0" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="m159 98 28 10 29-12" fill="none" stroke="#ffe2a0" stroke-width="3" stroke-linecap="round"/>
   </svg><figcaption><b>01</b><div><strong>3枚とも下に戻す</strong><p>手札は見せない。捨て札にはしません。</p></div></figcaption></figure>
   <figure class="bd-bench bd-bench-draw"><svg viewBox="0 0 232 138" role="img" aria-labelledby="bd-draw-title bd-draw-desc">
    <title id="bd-draw-title">山札の上から3枚を引く</title><desc id="bd-draw-desc">左の山札の一番上から矢印が伸び、右に新しい手札3枚が並びます。</desc>
    <path d="M11 120h210m-201-5h193" fill="none" stroke="#536f66" stroke-width="2"/>
    <path d="m24 58 28-13 35 12v40l-31 13-32-12z" fill="#345f5d" stroke="#9db497" stroke-width="2"/>
    <path d="m24 58 28-13 35 12v40l-31 13-32-12z" fill="url(#bd-stone-swap)"/>
    <path d="m26 60 30 11 28-12m-58 10 30 11 28-12m-58 10 30 11 28-12m-58 10 30 11 28-12" fill="none" stroke="#90a58b" opacity=".62"/>
    <path d="m27 58 25-11 33 10-28 10z" fill="#b1a276" stroke="#ffe2a0" stroke-width="2"/>
    <path d="M61 44q24-25 54-19 23 4 32 17m-12-2 12 3-3-12" fill="none" stroke="#ffe2a0" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
    <g fill="#637e70" stroke="#152f32" stroke-width="2"><path d="m151 70 26-10 33 10-27 10z"/><path d="m151 62 26-10 33 10-27 10z"/><path d="m151 54 26-10 33 10-27 10z" fill="#b1a276"/></g>
   </svg><figcaption><b>02</b><div><strong>上から新しく3枚</strong><p>置いたあとの通常の補充は1枚。今回は手札の交換です。</p></div></figcaption></figure>
  </div>
  <p class="bd-swap-end">次に置けそうな通路の形は相談できます。手札そのものは見せません。</p>
  <a href="#example">出口を減らす一手の図へ</a>
 </aside>
 <style>
 #bd-no-fit{{scroll-margin-top:110px;margin-top:1.5rem;padding:clamp(14px,4vw,30px);border-radius:5px 21px 5px 21px;background:#183b3a;color:#f4ebd1;border:1px solid #566c58;box-shadow:0 10px 23px #26332b28}}
 #bd-no-fit h3{{color:#fff1bc;font-size:clamp(1.4rem,4vw,2.05rem);line-height:1.35;margin:.35rem 0 .7rem}}
 #bd-no-fit .bd-swap-kicker{{color:#d8c08b;font-size:.78rem;letter-spacing:.12em}}
 #bd-no-fit .bd-swap-intro,#bd-no-fit .bd-swap-end{{color:#f4ebd1;line-height:1.75}}
 .bd-swap-grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:11px}}
 .bd-guide .bd-bench{{border:1px solid #78917d;background:linear-gradient(151deg,#213f3c,#102b30);margin:0;padding:0;min-width:0}}
 .bd-guide .bd-bench svg{{display:block;width:100%;height:auto;max-width:240px;margin:auto}}
 .bd-guide .bd-bench figcaption{{display:flex;align-items:baseline;gap:12px;background:#ecdfb9;color:#273f38;padding:11px 13px}}
 .bd-bench figcaption b{{font:700 .9rem ui-monospace,monospace;color:#71471c}}
 .bd-guide .bd-bench figcaption strong{{color:#233c34}}
 .bd-guide .bd-bench figcaption p{{font-size:.92rem;line-height:1.5;margin:.35rem 0 0}}
 #bd-no-fit>a{{display:inline-flex;align-items:center;min-height:44px;color:#fff0b5;text-decoration:underline;text-underline-offset:4px}}
 #bd-no-fit>a:focus-visible{{outline:2px solid #fff0b5;outline-offset:3px}}
 @media(max-width:590px){{.bd-swap-grid{{grid-template-columns:1fr}}}}
 </style>
</section>
<section class="bd-section" id="example"><p class="bd-number">03 / 図で見る一手</p><h2>どの出口を閉じる？<br>置く前に、開いた端を数える。</h2>
 <div class="bd-example"><h3>例A｜つなげたのに、出口が増える</h3><p>開いた端が1つの場所に分岐をつなぎます。元の端はつながりますが、新しい端が2つできます。</p>
 <div class="bd-pair"><figure>{fork_before}<figcaption><strong>置く前</strong> この部分の開いた端：1</figcaption></figure><figure>{fork_after}<figcaption><strong>置いたあと</strong> この部分の開いた端：2</figcaption></figure></div></div>
 <p class="bd-example-key"><span aria-hidden="true"></span>点線は今回足した道、白い丸は開いた端です。</p><div class="bd-example"><h3>例B｜出口同士をつなぎ、輪にする</h3><p>出口同士を道でつないで輪にすると、この部分に開いた端は残りません。場全体にほかの出口が残っていないか、最後に確認します。</p>
 <div class="bd-pair"><figure>{loop_before}<figcaption><strong>つなぐ前</strong> この部分の開いた端：2</figcaption></figure><figure>{loop_after}<figcaption><strong>輪にすると</strong> この部分の開いた端：0</figcaption></figure></div><p class="bd-example-note">図は道のつながりだけを抜き出した模式図です。点線は道の追加を表し、1枚で必ずこの形を置けるという意味ではありません。</p></div>
</section>
<section class="bd-section" id="finish"><p class="bd-number">04 / 勝敗</p><h2>開いた通路を探す。<br>残り0なら、全員で勝ち。</h2>
 <div class="bd-outcome"><div><strong>全員の勝ち</strong><p>どの通路にも開いた端がない。行き止まりと輪を組み合わせても構いません。</p></div><div><strong>全員の負け</strong><p>出口を残したまま山札が尽きるか、どうしても通路をつなげられなくなったら、バンディドが脱走します。</p></div></div>
 <p class="bd-edition">終了条件は日本向け販売元（すごろくや）の案内に沿っています。別の版で遊ぶときは、同梱の説明書を優先してください。</p>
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
