"""Coyote NG Order Japanese base rules, original editorial figures only."""
from pathlib import Path

PATH = "guides/rules/coyote/"
JP = "https://www.newgamesorder.jp/games/coyote"
RULES = "https://drive.google.com/file/d/1e_hDDhv3XcnOraZ1tvl4CwpiYiq4a1bT/view"
ART = (Path(__file__).resolve().parent.parent / "assets" / "rules-coyote-dusk.svg").read_text(encoding="utf-8").replace("<svg ", '<svg class="cy-dusk" ', 1)
FACES = (5, 3, 2, 1)
EXACT = sum(FACES)
FOX_TIE_NUMBERS = (5, 5, 2)
FOX_TIE_TOTAL = sum(FOX_TIE_NUMBERS) - max(FOX_TIE_NUMBERS)

def challenger_loses(guess, total):
    return guess <= total

CSS = """
.cy-guide{--cy-dark:#28253e;--cy-plum:#513952;--cy-paper:#fbf0df;--cy-rust:#803d33;box-sizing:border-box;color:var(--cy-dark);max-width:1120px;margin:20px auto 50px;padding:0 clamp(10px,3vw,28px);font-size:1rem;line-height:1.65}.cy-guide *{box-sizing:border-box}.cy-guide :is(h1,h2,h3,p,ol,ul,figure){margin:0}.cy-guide a{color:var(--cy-rust);text-underline-offset:.22em}.cy-guide a:focus-visible{outline:3px solid #ac5540;outline-offset:3px}
.cy-hero{display:grid;grid-template-columns:.87fr 1.13fr;align-items:stretch;background:#22253e;color:#fff3dc;border:1px solid #675063;border-radius:20px 20px 3px 3px;overflow:hidden}.cy-hero>div{align-self:center;padding:clamp(18px,4vw,38px)}.cy-hero h1{font-size:clamp(28px,4.2vw,43px);line-height:1.1;margin:8px 0 14px}.cy-hero strong{color:#ffcc99}.cy-kicker{font-size:.82rem;font-weight:800;letter-spacing:.065em;color:#874739}.cy-hero .cy-kicker,.cy-hero .cy-meta{color:#eac5ba}.cy-hero .cy-meta{margin-top:11px;font-size:.86rem}.cy-dusk{width:100%;height:100%;min-height:230px;display:block;object-fit:cover}
.cy-nav{background:#efe3e4;display:flex;flex-wrap:wrap;gap:0;padding:0 4px;border-bottom:1px solid #947787}.cy-guide .cy-nav a{display:inline-flex;align-items:center;min-height:44px;padding:4px 11px;font-size:.88rem;font-weight:780}.cy-guide section[id]{scroll-margin-top:16px;margin-top:31px;padding-bottom:4px}.cy-guide h2{font-size:clamp(21px,4vw,34px);line-height:1.25;margin:5px 0 11px}.cy-guide h3{font-size:1rem}.cy-guide section p+p{margin-top:9px}
.cy-prep{list-style:none;padding:0;counter-reset:cy-step;display:grid;gap:9px;margin-top:12px!important}.cy-prep li{counter-increment:cy-step;position:relative;padding:0 0 5px 39px}.cy-prep li::before{content:counter(cy-step);position:absolute;left:0;top:0;width:29px;height:29px;display:grid;place-items:center;background:#e9d3ca;color:#61394a;border-radius:50%;font-weight:800}
.cy-example{background:#2b2942;color:#fff3e4;border:1px solid #806477;border-radius:12px;padding:clamp(10px,3vw,20px)}/* The same seats are read twice, with a different blind spot each time. */
.cy-sight{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(5px,2vw,16px);max-width:45rem;margin:0 auto 6px}
.cy-sight>div{min-width:0;padding:clamp(5px,2vw,13px);background:#3b304d;border:1px solid #ae825f;border-top:3px solid #d8a978;border-radius:5px}
.cy-sight>div+div{background:#303a49;border-color:#789392;border-top-color:#9ec1b6}
.cy-sight h3{font-size:clamp(.85rem,2.8vw,1.12rem);color:#ffe0b5;font-weight:800;line-height:1.25;margin:0 0 8px}
.cy-sight>div+div h3{color:#c8e2d6}
.cy-sight ol{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:3px;padding:0;list-style:none}
.cy-sight li{min-width:0;background:#f0d5b7;color:#2a212c;text-align:center;border:1px solid #f0d5b7;border-radius:3px;line-height:1.13;padding:4px 0 5px}
.cy-sight li.is-hidden{border:1px dashed #e0b59a;background:#50415b;color:#fff5e3}
.cy-sight li b,.cy-sight li span{display:block;font-size:clamp(.68rem,2.35vw,.92rem);font-weight:800}
.cy-sight li span{padding-top:4px;font-variant-numeric:tabular-nums;font-size:clamp(.97rem,3.2vw,1.25rem)}
.cy-sight .cy-sight-total{color:#f9ebd7;margin:7px 0 0;line-height:1.28;font-size:clamp(.75rem,2.6vw,1rem);font-weight:700}
.cy-sight .cy-sight-total b{color:#ffe1ad;font-size:1.19em;font-variant-numeric:tabular-nums}
.cy-sight>div+div .cy-sight-total b{color:#d6f1de}
.cy-example figcaption{margin-top:10px;font-size:.86rem;color:#f4d9ce}
.cy-reckon{display:grid;grid-template-columns:1fr 1fr;gap:11px;margin-top:12px}.cy-reckon>div{background:#f4e3db;border-top:3px solid #895267;padding:10px}.cy-reckon>div+div{background:#e8dce9;border-color:#654970}.cy-reckon h3{line-height:1.3;margin-bottom:5px}.cy-special{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 18px;margin:10px 0}.cy-special>div{display:grid;grid-template-columns:auto 1fr;gap:8px;align-items:baseline;border-bottom:1px solid #baa0a0;padding:6px 0}.cy-special dt{font-weight:800;color:#733d45}.cy-special dd{margin:0}.cy-guide aside{background:#f4e2d6;border-inline-start:4px solid #a36559;padding:10px 12px;margin-top:13px}.cy-guide footer{margin-top:25px;padding-top:12px;border-top:1px solid #a4888d;font-size:.88rem}.cy-guide footer a{min-height:44px;display:inline-flex;align-items:center;margin-right:13px}
/* A static reading order: what you see, what you hear, what the table reveals. */
.cy-sequence{position:relative;max-width:45rem;list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:13px 0 9px;margin:0 auto!important;color:#fff4e5;isolation:isolate}
.cy-sequence::before{content:"";position:absolute;left:14%;right:14%;height:1px;background:#c5956c;top:30px;z-index:-1}
.cy-sequence li{display:grid;justify-items:center;align-content:start;text-align:center;gap:4px;min-width:0;line-height:1.3}
.cy-sequence small{font-weight:750;color:#ecd1b8;font-size:.77rem;white-space:nowrap}
.cy-sequence strong{background:#433349;color:#ffe5bd;display:grid;place-items:center;min-height:36px;padding:4px 8px;border:1px solid #c4946c;border-radius:5px;font-size:clamp(.93rem,2.4vw,1.28rem);font-variant-numeric:tabular-nums;white-space:nowrap}
.cy-sequence li:last-child strong{color:#271d2d;background:#f5cca0;border-color:#f5cca0}
.cy-challenge-peer{font-size:clamp(.87rem,1.8vw,1rem);font-weight:700;color:#ffdcac;margin:.65rem 0 .32rem;text-wrap:balance}.cy-reveal-line{max-width:45rem;display:grid;grid-template-columns:auto 1fr;align-items:center;gap:8px 13px;padding:8px 12px;margin:5px auto 0!important;background:#4b354e;border:1px solid #7d5767;border-radius:5px;line-height:1.29}
.cy-reveal-line b{font-size:.83rem;color:#ffdfae;white-space:nowrap}.cy-reveal-line span{font-weight:700;color:#fff9ee;font-size:clamp(.92rem,2.4vw,1.3rem);font-variant-numeric:tabular-nums}
.cy-reckon .cy-comparison{font-size:.88rem;font-weight:800;color:#714148;letter-spacing:.013em;margin:0 0 4px}.cy-reckon div+div .cy-comparison{color:#4b355f}
.cy-reckon .cy-role{font-size:.92rem;line-height:1.5;margin:0}.cy-reckon .cy-role strong{color:#492f44}
@media(max-width:380px){.cy-sequence{gap:3px}.cy-sequence strong{padding:3px 5px}.cy-sequence small{font-size:.69rem;white-space:normal;overflow-wrap:anywhere;max-width:100%;line-height:1.3}.cy-reveal-line{padding:7px 6px;gap:5px}.cy-reveal-line b{font-size:.73rem}}
.cy-fox-ledger{position:relative;margin-top:16px!important;padding:clamp(12px,3vw,25px);border:1px solid #baa78d;border-radius:5px;background:#f3ead9;color:#272d27;overflow:hidden}
.cy-fox-ledger .cy-fox-title{display:flex;gap:11px;align-items:center;margin:0 0 12px;line-height:1.35;font-size:clamp(1.04rem,2.5vw,1.3rem)}
.cy-fox-mark{color:#853b28;background:#ead8bb;border:1px solid #c9ae8e;padding:4px;border-radius:50%;width:35px;height:35px;flex:0 0 auto}
.cy-fox-ledger .cy-fox-slots{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));list-style:none;padding:0;gap:6px;margin:0;max-width:38rem}
.cy-fox-slots li{min-width:0;display:grid;justify-items:center;align-content:center;gap:1px;background:#fff8e9;border:1px solid #c5b595;min-height:67px;padding:3px 1px;line-height:1.22;text-align:center}
.cy-fox-slots strong{display:block;color:#202822;font-size:clamp(1.38rem,4vw,2.05rem);font-variant-numeric:tabular-nums}
.cy-fox-slots small{font-size:.72rem;font-weight:700;color:#524439}
.cy-fox-slots .cy-fox-zero{color:#812f25;background:#efddc9;border:2px solid #a35c45}
.cy-fox-zero del{color:#553727;text-decoration-thickness:2px;font-size:.95rem;font-weight:750}
.cy-fox-slots .cy-fox-trigger{background:#e5e8dc;border-style:dashed}
.cy-fox-trigger b{color:#38443a;font-size:.88rem}
.cy-fox-ledger .cy-fox-total{margin:10px 0 0;max-width:38rem;padding:8px 10px;background:#334137;color:#fcf4e5;border-radius:2px;font-weight:700;line-height:1.5}
.cy-fox-total strong{color:#ffe9ba;font-size:1.18rem}
.cy-fox-ledger figcaption{font-size:.86rem;color:#534a3c;margin-top:9px;max-width:37rem}
@media(max-width:625px){.cy-hero,.cy-reckon,.cy-special{grid-template-columns:1fr}.cy-hero>div{padding:16px 13px 10px}.cy-dusk{min-height:0;height:auto;aspect-ratio:680/390}.cy-nav a{flex:1 1 30%;justify-content:center}.cy-reckon{gap:6px}}
"""

def _sight(position):
    seat = "ABCD"[position]
    visible = sum(n for i, n in enumerate(FACES) if position != i)
    cells = []
    for i, (label, value) in enumerate(zip("ABCD", FACES)):
        if i == position:
            cells.append(f'<li class="is-hidden"><b>{label}</b><span aria-label="自分には見えない">?</span></li>')
        else:
            cells.append(f'<li><b>{label}</b><span>{value}</span></li>')
    return (f'<div data-seat="{seat}"><h3>{seat}の目線</h3><ol aria-label="{seat}に見える札">'
            f'{"".join(cells)}</ol><p class="cy-sight-total">見える小計 <b>{visible}</b></p></div>')


def render_coyote_rules(shell, u, asset):
    return shell("コヨーテの遊び方｜数字の宣言・コヨーテの判定を図解",
        "ニューゲームズオーダー日本語版『コヨーテ』の基本ルール。額の数字、宣言を上げるか疑うか、同点の判定、特殊札とライフを独自の図で説明します。",
        f'''<article class="cy-guide">
<header class="cy-hero"><div><p class="cy-kicker">月明かりの読み合い / 日本語版・基本</p><h1>コヨーテの遊び方</h1><p><strong>自分の額の数字だけが見えない。</strong> 全員の札の合計を予想し、数字を上げるか、直前の宣言を疑うか。最後までライフを残した人が勝ちです。</p><p class="cy-meta">2〜10人・15〜30分・10歳以上</p></div>{ART}</header>
<nav aria-label="ページ内の目次" class="cy-nav"><a href="#cy-setup">準備</a><a href="#cy-turn">手番</a><a href="#cy-example">判定の図解</a><a href="#cy-special">特殊札</a><a href="#cy-end">終了</a></nav>
<section id="cy-setup"><p class="cy-kicker">01 / 準備</p><h2>数字札は自分に見えない向きで額へ</h2><ol class="cy-prep"><li>ライフカードを1人1枚。基本ゲームではライフは3から始め、仮面カードは使いません。</li><li>ナンバーカードを混ぜて1人に1枚ずつ伏せて配ります。残りは山札。手に取ったら表を見ず、ほかの全員だけが読める向きで額に当てます。</li><li>説明書では、いちばんうまくコヨーテの鳴きまねをした人が最初です。</li></ol></section>
<section id="cy-turn"><p class="cy-kicker">02 / 手番</p><h2>上げるか、直前の人を疑うか</h2><p>最初の人が「この場に少なくともこれだけいる」と<strong>1以上の整数</strong>を宣言します。上限はありません。時計回りに、次の人は<strong>直前より大きい数字</strong>を宣言するか、「コヨーテ！」と宣言します。</p><p>「コヨーテ！」が出たら、その回はそこで止まり、全員の札を公開します。疑うのは卓の誰かではなく、直前に数字を言った人です。</p></section>
<section id="cy-example"><p class="cy-kicker">03 / 宣言と答え合わせ</p><h2>答え合わせは、直前の宣言と全員の合計</h2>
<figure class="cy-example"><div class="cy-sight" role="group" aria-label="同じ卓で見える札の違い">{_sight(0)}{_sight(2)}</div><ol class="cy-sequence" aria-label="公開前の宣言順">
<li><strong>8</strong><small>A：最初の宣言</small></li>
<li><strong>{EXACT}</strong><small>B：さらに上げる</small></li>
<li><strong>コヨーテ！</strong><small>C：Bを疑う</small></li></ol>
<p class="cy-challenge-peer">Cに見える小計は9。Cは直前のBの11を疑いました。</p><p class="cy-reveal-line"><b>全員の札を公開</b><span><strong>{FACES[0]}</strong> ＋ {FACES[1]} ＋ {FACES[2]} ＋ {FACES[3]} ＝ <strong>{EXACT}</strong></span></p>
<figcaption>Aには自分の5が、Cには自分の2が見えません。図の枠は説明用です。</figcaption></figure>
<div class="cy-reckon" aria-label="疑った人と宣言した人のどちらが失点するか">
<div><p class="cy-comparison">{EXACT} ＝ {EXACT} ｜ 同じ</p><h3>Bの宣言が{EXACT}なら</h3><p class="cy-role">合計を超えていない。<strong>疑ったCがライフを1</strong>失います。</p></div>
<div><p class="cy-comparison">{EXACT+1} ＞ {EXACT} ｜ 超えた</p><h3>もしBの宣言が{EXACT+1}なら</h3><p class="cy-role">合計を超えている。<strong>宣言したBがライフを1</strong>失います。</p></div></div>
</section>
<section id="cy-special"><p class="cy-kicker">04 / 公開後の計算</p><h2>見えた数字を足すだけとは限らない</h2>
<dl class="cy-special"><div><dt>兵隊</dt><dd>−5や−10も符号どおり足します。</dd></div><div><dt>おばけ／夜</dt><dd>どちらも合計に加えません。夜が出た回が終わったら、すべてのナンバーカードを混ぜ直します。</dd></div><div><dt>酋長</dt><dd>基本カードの数値を2倍にします。マイナスも倍になります。</dd></div><div><dt>キツネ</dt><dd>この回の最大のコヨーテカードを0に。同じ最大値が複数でも、0になるのは1枚だけです。</dd></div><div><dt>ほらあな</dt><dd>公開後の計算で、持ち主が山札から1枚引き、その数を加えます。</dd></div></dl>
<figure class="cy-fox-ledger" aria-labelledby="cy-fox-title">
<h3 id="cy-fox-title" class="cy-fox-title"><svg class="cy-fox-mark" viewBox="0 0 30 30" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6l9 7h4l9-7-2 13-9 7-9-7zM10 17l2 1m8-1-2 1m-5 4 2 1 2-1"/></svg>最大値が2枚。片方だけ0</h3>
<ol class="cy-fox-slots" aria-label="4人の公開札と計算に使う数字">
<li class="cy-fox-zero"><small><del>{FOX_TIE_NUMBERS[0]}</del> →</small><strong>0</strong><small>片方だけ</small></li>
<li><small>もう片方</small><strong>{FOX_TIE_NUMBERS[1]}</strong><small>そのまま</small></li>
<li><small>別の数字</small><strong>{FOX_TIE_NUMBERS[2]}</strong><small>そのまま</small></li>
<li class="cy-fox-trigger"><b>キツネ</b><small>数字は<br>足さない</small></li>
</ol>
<p class="cy-fox-total">0 ＋ {FOX_TIE_NUMBERS[1]} ＋ {FOX_TIE_NUMBERS[2]} ＝ <strong>{FOX_TIE_TOTAL}</strong> <span>（公開後の合計）</span></p>
<figcaption>この例で宣言が7なら、同じなので疑った人が失点。8なら合計を超えたので、宣言した人が失点。数字の枠は計算用で、実物のカードではありません。</figcaption>
</figure>
<aside><strong>別の計算例：</strong>20、2、−5と酋長の札なら、（20＋2−5）×2＝34。仮面カードを使う追加ルールは、基本に慣れてから公式説明書で確認できます。</aside></section>
<section id="cy-end"><p class="cy-kicker">05 / 次の回と終了</p><h2>3回の負けで脱落。最後の1人が勝ち</h2><p>使った数字札は捨て、全員に新しい札を1枚ずつ。足りなければ捨て札を混ぜ直します。次の回は直前に負けた人から。負けた人が脱落した場合は、その回の勝者から始まります。</p><p>ライフが0になると脱落し、最後まで残った1人が勝ちです。3〜4人で遊ぶときは、公式説明書にライフを増やす遊び方も載っています。</p></section>
<footer><p>ニューゲームズオーダーの日本語版・基本ゲーム。商品画像や購入先は作品情報ページで確認できます。</p><a href="{u('games/coyote/')}">コヨーテの作品情報に戻る</a><a href="{JP}">出版社の製品案内とFAQ</a><a href="{RULES}">出版社公開の日本語説明書</a></footer>
</article>''', PATH, extra=f"<style>{CSS}</style>")
