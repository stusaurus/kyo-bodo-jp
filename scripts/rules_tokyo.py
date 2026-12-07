"""Static editorial guide for Hobby Japan's 2016 Japanese base edition."""
PATH = "guides/rules/king-of-tokyo-new/"
JP = "https://hobbyjapan.games/shin_kot/"
RULES = "https://iellogames.com/wp-content/uploads/2021/10/KOT_Rules_EN_11-2023_Light.pdf#page=4"


def example_signal():
    """One 3-player case, expressed without any card effects."""
    board = {'A': 6, 'B': 6, 'C': 8}
    resolved = {'A': board['A'] - 1, 'B': min(10, board['B'] + 1), 'C': board['C']}
    return resolved, (3, 1, 3+1), 1


def render_tokyo_rules(shell, u, asset):
    hp,points,energy=example_signal()
    return shell("新・キング・オブ・トーキョーの遊び方｜ダイスとトーキョーの内・外",
    "新版日本語基本版のダイス、得点、攻撃・回復、トーキョーで粘るか退くかを、3人の一手の図解で紹介。", f'''
<style>
.kt-feature{{--paper:#f6f0df;--ink:#162d30;--edge:#aeaa8d;max-width:70rem;margin:auto;background:var(--paper);color:var(--ink);border:1px solid #abae98;border-radius:13px;overflow:hidden}}
.kt-feature a:focus-visible{{outline:3px solid #af572f;outline-offset:3px}}
.kt-mast{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.24fr);background:#1d3338;color:#fff1d0;min-height:18rem}}
.kt-lead{{position:relative;align-self:center;padding:clamp(1rem,4.6vw,3.4rem);padding-right:clamp(.95rem,2.15vw,1.7rem)}}
.kt-lead h1{{font-size:clamp(1.57rem,3.4vw,2.55rem);line-height:1.16;letter-spacing:-.04em;margin:.34rem 0 .9rem;color:#fff0cd}}
.kt-lead h1 span{{display:block}}
.kt-lead p{{line-height:1.6;margin:.45rem 0}}
.kt-mast img{{width:100%;height:100%;min-height:0;display:block;object-fit:cover;object-position:58% 56%;aspect-ratio:1180/500}}
.kt-edition{{color:#ffd8a1;font-size:.87rem;font-weight:700}}
.kt-edition span{{white-space:nowrap;display:inline-block}}
.kt-kicker{{font-size:.76rem;font-weight:850;letter-spacing:.14em;color:#f4bd94}}
.kt-top-nav{{display:flex;flex-wrap:wrap;gap:0 1.15rem;background:#e4e3cc;border-bottom:1px solid #b1b298;padding:.1rem clamp(.85rem,4.2vw,2.7rem)}}
.kt-top-nav a:nth-child(3){{display:inline-flex}}
.kt-top-nav a,.kt-footer a,.kt-return{{display:inline-flex;align-items:center;min-height:44px;color:#174f56;font-weight:740;text-underline-offset:.22em}}
.kt-content{{max-width:57rem;margin:auto;padding:clamp(.9rem,4.2vw,2.7rem);display:grid;gap:1.7rem}}
.kt-content h2{{font-size:clamp(1.23rem,4.4vw,1.8rem);line-height:1.39;color:#172f33;margin:.33rem 0 .62rem;letter-spacing:-.027em}}
.kt-content p{{line-height:1.72;margin:.3rem 0 .55rem}}
.kt-content section,.kt-footer{{border-top:1px solid var(--edge);padding-top:.8rem;scroll-margin-top:90px}}
.kt-id{{color:#824b35;font-size:.78rem;font-weight:800;letter-spacing:.14em}}
.kt-turn{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));list-style:none;gap:.4rem;margin:.75rem 0;padding:0;counter-reset:kt}}
.kt-turn li{{counter-increment:kt;background:#e4e3cc;border-top:3px solid #687b65;padding:.65rem;line-height:1.5;min-width:0}}
.kt-turn li::before{{content:'0' counter(kt);display:block;color:#754632;font-weight:850;font-size:.79rem}}
.kt-turn strong{{display:block}}
.kt-field-report{{margin:0;background:#203c40;color:#fff1d0;border-radius:9px;padding:clamp(.75rem,2.8vw,1.5rem);border:1px solid #506b62}}
.kt-field-report figcaption{{line-height:1.65;margin-bottom:.6rem}}
.kt-signal{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:.35rem;list-style:none;margin:.45rem 0 .75rem;padding:0}}
.kt-signal li{{border:1px solid #719183;min-width:0;text-align:center;font-weight:780;padding:.3rem .1rem;background:#294a4c;font-size:clamp(.72rem,3vw,1.1rem);line-height:1.33}}
.kt-signal li:nth-child(-n+3){{border-color:#e4c183;color:#ffe3ac}}
.kt-map{{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:.65rem;margin-top:.75rem}}
.kt-map div{{border:1px solid #719183;padding:.65rem;min-width:0}}
.kt-map div:first-child{{border-left:4px solid #e4a37c}}
.kt-map div:last-child{{border-left:4px solid #a4c9af}}
.kt-map strong{{display:block;color:#ffe0a7}}
.kt-map p,.kt-field-report p{{margin:.25rem 0;line-height:1.52}}
.kt-result{{font-weight:740;background:#f1ddb3;color:#182d30;margin-top:.65rem!important;padding:.54rem .7rem;border-radius:4px}}
.kt-note{{background:#ebe1c7;padding:.65rem .75rem;border-left:4px solid #906247}}
.kt-footer div{{display:flex;flex-wrap:wrap;column-gap:1.1rem}}
@media(max-width:730px){{.kt-mast{{grid-template-columns:1fr;min-height:0}}.kt-lead{{padding:1.22rem 1rem .84rem}}.kt-mast img{{height:auto}}.kt-turn{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:470px){{.kt-map{{grid-template-columns:1fr}}}}
@media(max-width:360px){{.kt-top-nav{{gap:0 .7rem}}}}
</style>
<article class="kt-feature" aria-labelledby="kt-title"><header class="kt-mast">
<div class="kt-lead"><p class="kt-kicker">夜間速報 / トーキョーの内と外</p><h1 id="kt-title"><span>新・キング・オブ・</span><span>トーキョーの遊び方</span></h1>
<p>街の中にいれば点が入る。けれど、みんなの攻撃がそこへ集まる。</p>
<p class="kt-edition"><span>2016年日本語基本版</span> / <span>2〜6人</span> / <span>約30分</span> / <span>8歳以上</span></p></div>
<img class="kt-signal-art" src="{asset('rules/tokyo-after-dark-signal.webp')}" width="1180" height="500" decoding="async" alt="架空の夜の街に信号塔が灯り、夜空に大きな影が浮かぶ独自のイラスト。製品の絵ではありません。">
</header>
<nav class="kt-top-nav" aria-label="遊び方の目次"><a href="#kt-setup">準備</a><a href="#kt-turn">手番</a><a href="#kt-swap">内・外の図解</a><a href="#kt-numbers">人数差</a><a href="#kt-end">勝敗</a></nav>
<div class="kt-content">
<section id="kt-setup"><p class="kt-id">準備 / 放送前</p><h2>ライフ10、勝利点0。全員が街の外から</h2>
<p>各自が怪獣1体と対応するボードを選びます。場にはトーキョーボード、混ぜたパワーカードの山札と表向き3枚、エネルギーの山を用意。通常は黒いダイス6個を使い、緑の予備ダイス2個はカードの効果で使うときまで脇に置きます。</p><p>黒い6個を振って攻撃の目がいちばん多い人から時計回り。同数なら該当者で振り直します。</p></section>
<section id="kt-turn"><p class="kt-id">手番 / 5つの順番</p><h2>ダイスの効果をすべて処理してから街へ</h2>
<ol class="kt-turn"><li><strong>振る</strong>最初の1回は必ず振り、振り直しは2回まで。残す目は選べます。</li><li><strong>目を処理</strong>最後に出た目は全部使います。</li><li><strong>街へ移動</strong>空いていれば入ります。攻撃の目は不要です。</li><li><strong>カード購入</strong>必要なエネルギーを払います。</li><li><strong>手番を終える</strong>終了時の効果を済ませ、左隣へ。</li></ol>
<p>同じ数字が3つでその数字ぶんの勝利点、4つ目から同じ目1つにつきさらに1点。エネルギーは目1つで1個。外ならハート1つでライフが1回復し、通常は10が上限です。街の中はハートの目では回復できません。最初の手番は中に誰もいないため、攻撃の目が出てもライフは減りません。</p>
<p>パワーカードは表向きの列から買い、空いた場所は山札からすぐ補充。欲しいものがなければ、エネルギー2個で列の3枚をすべて入れ替えることもできます。</p></section>
<section id="kt-swap"><p class="kt-id">図解 / 3人で遊んだとき</p><h2>攻撃は境界の向こう側へ。退いても受けた傷は残る</h2>
<figure class="kt-field-report"><figcaption>街の外にいるBの最後の目。Aは街の中、もう一人のCは街の外にいます。</figcaption>
<ul class="kt-signal" aria-label="ダイスの結果。3、3、3、回復、エネルギー、攻撃"><li>3</li><li>3</li><li>3</li><li>回復</li><li>エネ</li><li>攻撃</li></ul>
<div class="kt-map"><div><strong>街の中 / A</strong><p>攻撃だけが届く。ライフ6 → {hp['A']}。Aは傷を受けたあと、街を出るか選びます。</p></div><div><strong>街の外 / BとC</strong><p>Bはライフ6 → {hp['B']}、数字で{points[0]}点、エネルギー{energy}個。Cは同じ外にいるため攻撃を受けず、ライフ{hp['C']}のまま。</p></div></div>
<p class="kt-result">Aが退いた場合、処理のあとBが街へ。3点 ＋ 入った1点 ＝ この手番で{points[2]}点。</p></figure>
<p>街の中から振った攻撃は、逆に街の外にいる全員に届きます。次の自分の手番を街の中で始めると2点。出る機会は、相手の攻撃の目で実際にライフを失った直後です。カードの効果でライフが減っただけでは退けません。</p>
</section>
<section id="kt-numbers"><p class="kt-id">人数差 / 二つ目の区画</p><h2>2〜4人はシティだけ。5〜6人なら湾も使う</h2>
<p>5〜6人ではシティに怪獣がいて湾が空いていると、外にいた手番の人は湾に入ります。シティも湾も「中」扱い。互いには攻撃せず、外からの攻撃は両方に届きます。</p>
<p class="kt-note">脱落して残りが4人以下になったら、湾の怪獣は直ちに外へ。シティが空いているならそちらへ移ります。</p></section>
<section id="kt-end"><p class="kt-id">勝敗 / 最後の放送</p><h2>手番を終えたときに20点以上、または最後の一体</h2><p>同じ手番で20点に達しても、自分のライフが0なら脱落です。点を稼ぐために街で粘るか、余裕のあるうちに外へ出て回復するか。ダイスの出目だけでなく、いま誰が街にいるかで同じ一手の意味が変わります。</p></section>
<footer class="kt-footer"><p class="kt-id">版と出典</p><p>2016年発売の日本語基本版を対象に、日本語版元の訂正と同世代の版元説明書を照合。旧版、『オリジン』『ダークエディション』『デュエル』、拡張は対象外です。</p><div><a href="{JP}">ホビージャパンの製品情報・正誤</a><a href="{RULES}">IELLOの公式ルール（英語PDF）</a><a href="{u('games/king-of-tokyo-new/')}">作品情報へ戻る</a></div></footer>
</div></article>''', PATH)
