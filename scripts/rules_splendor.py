"""Official 2024 base game rules, drawn as an original jeweler's receipt."""
PATH = "guides/rules/splendor/"
JP = "https://hobbyjapan.games/splendor/"
RULES = "https://cdn.svc.asmodee.net/production-spacecowboys/uploads/2025/10/SCSPL01EN_SPLENDOR_RULES_LIGHT.pdf"


def cost_breakdown(cost, recurring):
    return tuple(max(0, c-r) for c,r in zip(cost,recurring,strict=True))


def example():
    a,b=cost_breakdown((2,1),(1,0))
    return f'''<svg viewBox="0 0 290 164" class="sl-receipt" role="img" aria-label="青2・白1が定価。青のボーナスを1つ持っているので、返すチップは青1・白1。ボーナスのカードは残る。">
<rect width="290" height="164" rx="10" fill="#fcf2d5"/><path d="M15 49H275M15 99H275" stroke="#bba77c" stroke-dasharray="4 4"/>
<g font-size="16" fill="#413631" font-weight="700"><text x="14" y="31">定価</text><text x="14" y="81">持っているボーナス</text><text x="14" y="131">今回返すチップ</text></g>
<g fill="#215e75"><path d="M192 13l9 9-9 9-9-9Z M213 13l9 9-9 9-9-9Z M192 64l9 9-9 9-9-9Z M192 113l9 9-9 9-9-9Z"/><text x="179" y="151" font-size="13" font-weight="700">青{a}</text></g>
<g fill="#fffaf0" stroke="#675d51"><path d="M250 13l9 9-9 9-9-9Z M250 113l9 9-9 9-9-9Z"/></g>
<text x="238" y="151" font-size="13" fill="#413631" font-weight="700">白{b}</text></svg>'''


def render_splendor_rules(shell,u,asset):
    return shell("宝石の煌きの遊び方｜トークンと残るボーナスの違い",
    "ホビージャパン日本語改訂版の基本ルール。宝石を集める手番、買ったカードの継続ボーナス、貴族の訪問、15点からの終了をオリジナル図で解説。",f'''
<style>
.sl-ledger{{--ivory:#f8efdb;--ink:#292a28;--jade:#174b49;--rule:#cdbc91;background:var(--ivory);color:var(--ink);max-width:71rem;margin:auto;border:1px solid var(--rule);border-radius:14px;overflow:hidden}}
.sl-ledger a{{text-underline-offset:.2em;color:#184e4d}}.sl-ledger a:focus-visible{{outline:3px solid #aa5939;outline-offset:4px}}
.sl-banner{{background:#182e2d;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);align-items:center;color:#fff1ce}}
.sl-cover-text{{padding:clamp(1rem,3.4vw,3.1rem)}}.sl-cover-text a{{color:#ffdda5}}.sl-trail{{font-size:.81rem;margin:0 0 .85rem}}
.sl-kicker{{color:#6c5331;letter-spacing:.08em;font-weight:800;font-size:.75rem;margin:0 0 .45rem}}.sl-cover-text .sl-kicker{{color:#f3cc85}}
.sl-banner h1{{color:#fff2d4;line-height:1.15;font-size:clamp(1.9rem,4.8vw,3.8rem);margin:.22rem 0 .55rem;letter-spacing:-.055em}}.sl-lede{{margin:.4rem 0;line-height:1.68}}.sl-meta{{color:#ffdfa2;font-size:.88rem;font-weight:750;margin:.67rem 0 0}}
.sl-art{{display:block;width:100%;height:auto;object-fit:cover;aspect-ratio:1120/426}}
.sl-nav{{display:flex;flex-wrap:wrap;gap:0 1.2rem;padding:.35rem clamp(.9rem,5vw,3rem);background:#eeddb6;border-bottom:1px solid #cbb585}}.sl-nav a:nth-child(3){{display:inline-flex}}.sl-nav a,.sl-src a{{display:inline-flex;min-height:44px;align-items:center;font-weight:750}}
.sl-body{{max-width:62rem;margin:auto;padding:clamp(1rem,4vw,3rem);display:grid;gap:1.75rem}}.sl-body section,.sl-body footer{{scroll-margin-top:108px;border-top:1px solid var(--rule);padding-top:.92rem}}
.sl-body h2{{color:#194c48;margin:.3rem 0 .66rem;line-height:1.28;font-size:clamp(1.38rem,3.4vw,1.95rem)}}.sl-body p,.sl-body dd,.sl-body dt{{line-height:1.66}}
.sl-body p{{margin:.45rem 0}}.sl-body dl{{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:.2rem .9rem;margin:0}}.sl-body dt{{font-weight:790;color:#184c47}}.sl-body dd{{margin:0 0 .6rem}}
.sl-receipt{{width:100%;max-width:25rem;height:auto;display:block}}.sl-tablet{{background:#fff7e1;padding:.9rem;border:1px solid #bfa779;border-left:5px solid #87552b;border-radius:7px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.02fr);align-items:center;gap:.8rem}}
.sl-src{{display:flex;flex-wrap:wrap;gap:0 1.2rem}}.sl-call{{margin:.8rem 0;background:#eee0ba;padding:.62rem .85rem;border-left:3px solid #905d37}}.sl-setup{{width:100%;border-collapse:collapse;margin:.6rem 0;text-align:left}}.sl-setup th,.sl-setup td{{border-bottom:1px solid #d3bb8b;padding:.38rem .35rem}}
@media(max-width:650px){{.sl-banner,.sl-tablet{{grid-template-columns:1fr}}.sl-nav{{gap:0 1rem}}.sl-banner h1{{font-size:clamp(1.72rem,7vw,2.25rem)}}.sl-body dl{{grid-template-columns:1fr;gap:.1rem}}}}
</style>
<article class="sl-ledger" aria-labelledby="sl-title">
<header class="sl-banner"><div class="sl-cover-text"><p class="sl-trail"><a href="{u('games/splendor/')}">宝石の煌きの作品情報</a> ／ 遊び方</p><p class="sl-kicker">宝石商の帳簿 / THE GEM LEDGER</p><h1 id="sl-title">宝石の煌きの遊び方</h1><p class="sl-lede">いま点を取るか、次の仕入れを安くするか。</p><p class="sl-meta">日本語改訂版（2024年） / 2〜4人 / 約30分 / 10歳以上</p></div>
<img class="sl-art" src="{asset('rules/splendor-gem-ledger.webp')}" width="1120" height="426" decoding="async" alt="曇った緑色の布に宝石と拡大鏡を広げた商人の帳場。製品やカードの絵ではありません。"></header>
<nav class="sl-nav" aria-label="遊び方の目次"><a href="#sl-setup">準備</a><a href="#sl-turn">手番</a><a href="#sl-ledger-example">値引きの例</a><a href="#sl-noble">貴族</a><a href="#sl-end">勝敗</a></nav>
<div class="sl-body">
<section id="sl-setup"><p class="sl-kicker">01 / 市場をひらく</p><h2>場に並ぶ発展カードは、レベルごとに4枚</h2><p>レベルごとに混ぜ、3つの山に分けて各4枚を表に。貴族タイルは混ぜて人数＋1枚を表にし、残りは箱へ。宝石は色別に分け、金はどの人数でも5枚。改訂版では最年少が開始プレイヤーマーカーを取り、時計回りに進みます。</p>
<table class="sl-setup"><thead><tr><th scope="col">人数</th><th scope="col">表に出す貴族</th><th scope="col">各色の宝石</th></tr></thead><tbody><tr><th scope="row">2人</th><td>3枚</td><td>各4枚</td></tr><tr><th scope="row">3人</th><td>4枚</td><td>各5枚</td></tr><tr><th scope="row">4人</th><td>5枚</td><td>各7枚</td></tr></tbody></table></section>
<section id="sl-turn"><p class="sl-kicker">02 / 一手の選択</p><h2>1ターンでできるのは、4つのうち1つ</h2>
<dl><dt>違う色を取る</dt><dd>違う色の宝石を3枚。場に3色なければ取れる色の数に合わせ2枚または1枚。金は取れません。</dd>
<dt>同じ色を取る</dt><dd>取る直前にその色が4枚以上あるときだけ、同じ色を2枚。金は対象外です。</dd>
<dt>発展カードを予約する</dt><dd>場の表向き1枚か、任意の山の一番上を取って手元に伏せます。金があれば1枚取り、なければ予約だけ。予約は最大3枚で、買うまでは捨てられません。</dd>
<dt>発展カードを買う</dt><dd>場の表向きか自分が予約したカードから1枚。持っているボーナスで色ごとのコストを引き、不足をトークンで支払い、表向きで手元へ。金は任意の色の代わりになります。</dd></dl>
<p class="sl-call">場から取った発展カードは同レベルの山で補充。手番が終わるとき、金を含むトークンが10枚を超えたら、選んで場に戻します。</p></section>
<section id="sl-ledger-example"><p class="sl-kicker">03 / 支払いの例</p><h2>返すのはチップ。ボーナスは手元に残る</h2><div class="sl-tablet">{example()}<div><p><strong>青2・白1の定価 → 青1・白1を支払う。</strong></p><p>青のボーナスが1つある場合。白は値引きされません。青のカードは支払いで捨てず、次に買うときにも使えます。コスト全部をボーナスでまかなえば、トークンを払わず買えます。</p><p>図のひし形は数を示す記号で、ゲームの部品を再現したものではありません。</p></div></div></section>
<section id="sl-noble"><p class="sl-kicker">04 / 後援を得る</p><h2>貴族の条件は、チップではなくボーナスで満たす</h2><p>手番の終わりに、自分の発展カードで貴族タイルの色と個数を満たしたら1枚受け取ります。条件に合う貴族が複数でも、そのターンは選んだ1枚だけ。追加で手番を使わず、ボーナスも消費しません。</p></section>
<section id="sl-end"><p class="sl-kicker">05 / 店じまい</p><h2>誰かが15点以上で手番を終えたら、そのラウンドの最後まで</h2><p>発展カードと貴族の威信ポイントの合計を比べます。全員の手番数がそろうまで続け、最も点が高い人が勝ち。同点なら購入した発展カードが少ない人、それも同じなら勝利を分け合います。</p></section>
<footer><p class="sl-kicker">版と一次資料</p><p>ホビージャパンの2024年日本語改訂版の基本ゲーム。デュエル、拡張は対象外です。</p><div class="sl-src"><a href="{JP}">ホビージャパンの製品情報</a><a href="{RULES}">Space Cowboysの基本説明書（PDF）</a><a href="{u('games/splendor/')}">作品情報へ戻る</a></div></footer>
</div></article>''',PATH)
