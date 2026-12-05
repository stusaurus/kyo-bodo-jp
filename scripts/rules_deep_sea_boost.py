"""Publisher-verified Deep Sea Adventure Boost mechanics with original graphics."""
from pathlib import Path

PATH = "guides/rules/deep-sea-adventure-boost/"
PUBLISHER = "https://oinkgames.com/ja/games/analog/deep-sea-adventure-boost/"
ORIGINAL = "https://oinkgames.com/ja/games/analog/deep-sea-adventure/"
ART = (Path(__file__).resolve().parents[1] / "assets" / "rules-deep-sea-section.svg").read_text(encoding="utf-8")
ROLL = (3, 1, 2)
PAIR_TOTALS = tuple(sorted((ROLL[0]+ROLL[1], ROLL[0]+ROLL[2], ROLL[1]+ROLL[2])))

CSS = """
.ds-guide{--ink:#193d47;--gold:#f0ce88;--sea:#142e40;--paper:#edf3eb;color:var(--ink);max-width:1120px;margin:22px auto 54px;padding:0 clamp(12px,3.2vw,32px);font-size:1rem;line-height:1.75}.ds-guide *{box-sizing:border-box}.ds-guide :is(h1,h2,h3,figure,p,ol){margin:0}.ds-guide a{color:#215671;text-underline-offset:.2em}.ds-guide a:focus-visible{outline:3px solid #b77b39;outline-offset:3px}.ds-guide small{font-size:.85em}
.ds-front{display:grid;grid-template-columns:.9fr 1.1fr;border:1px solid #355a64;border-radius:6px 24px 24px 6px;overflow:hidden;background:#112a3b;color:#f5f1dd;align-items:stretch}.ds-front>div{align-self:center;padding:clamp(16px,4.5vw,44px)}.ds-front h1{font-size:clamp(27px,4.5vw,51px);line-height:1.12;letter-spacing:-.025em;margin:12px 0 17px}.ds-front h1 span{font-size:.79em;color:#caddd4;line-height:1.2}.ds-spec span{white-space:nowrap}.ds-front strong{color:var(--gold)}.ds-front .ds-kicker,.ds-front .ds-spec{color:#b9d5c8}.ds-spec{margin-top:14px!important;font-size:.86rem}.ds-dive-map{display:block;width:100%;height:100%;min-height:250px;object-fit:cover}.ds-kicker{color:#466d70;font-weight:800;font-size:.82rem;letter-spacing:.09em}
.ds-nav{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;align-items:stretch;margin:8px 0 0;border-block:1px solid #a0b9b0;background:#e8efe7}.ds-guide .ds-nav a{display:grid;place-items:center;min-height:46px;padding:5px 3px;font-weight:750;font-size:.9rem;text-align:center}.ds-guide section[id]{scroll-margin-top:18px;margin-top:31px}.ds-guide h2{font-size:clamp(21px,3.6vw,32px);line-height:1.28;margin:5px 0 12px}.ds-guide section p+p{margin-top:9px}
.ds-line{list-style:none;padding:0;margin-top:16px!important;display:grid;gap:12px;counter-reset:station}.ds-line li{counter-increment:station;position:relative;padding:0 0 5px 46px}.ds-line li::before{content:counter(station,decimal-leading-zero);position:absolute;left:0;top:3px;color:#1e6363;font-weight:800;line-height:1.7;border-block:1px solid #9eb8ad}.ds-line strong{display:block}
.ds-plot{background:#122e41;color:#f5efdb;border:1px solid #567b83;border-radius:13px;padding:clamp(11px,3vw,26px);overflow:hidden}.ds-cartridges{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;margin-bottom:13px}.ds-cartridges>div{border:1px solid #739391;border-radius:4px;text-align:center;background:#214759;padding:7px 2px}.ds-cartridges b{display:block;font-size:1.48rem;color:#f6d593}.ds-fork{display:grid;grid-template-columns:1fr 1fr;gap:10px}.ds-fork>div{background:#ecf1e5;color:#254653;padding:12px;border-radius:4px}.ds-fork>div+div{background:#f5e4b6;color:#4f3a29}.ds-dash-timing{font-size:.83rem;line-height:1.5;font-weight:700}.ds-fork h3{font-size:1rem}.ds-fork strong{display:block;margin-top:5px}.ds-plot figcaption{margin-top:11px;font-size:.88rem;color:#d8e7d9}
.ds-ledger{display:grid;grid-template-columns:2fr 1fr;gap:12px}.ds-ledger>*{padding:12px;background:#e7eee6;border-left:4px solid #567f7b}.ds-ledger strong{color:#254f58}.ds-ledger aside{background:#f7ead0;border-color:#b78953}.ds-guide footer{margin-top:27px;padding:10px 2px 0;border-top:1px solid #9bb3ac;font-size:.89rem}.ds-guide footer a{display:inline-flex;align-items:center;min-height:44px;margin-right:16px}
@media(max-width:620px){.ds-front,.ds-ledger{grid-template-columns:1fr}.ds-front>div{padding:14px 13px}.ds-dive-map{min-height:0;height:auto;aspect-ratio:700/510}.ds-front h1{margin-top:7px}.ds-fork>div{padding:8px}.ds-fork strong{overflow-wrap:anywhere}.ds-guide .ds-nav a{font-size:.79rem}}
"""

def render_deep_sea_boost_rules(shell, u, asset):
    totals = "・".join(map(str, PAIR_TOTALS))
    return shell(
        "海底探険 深版の遊び方｜空気とダッシュを図解",
        "海底探険 深版の最初の流れを図解。共有の空気、特殊ダイス3つから2つ選ぶ意味、ダッシュを宣言するタイミング、潜水艦への帰還を説明します。",
        f'''<article class="ds-guide">
<header class="ds-front"><div><p class="ds-kicker">深度断面図 / 2024年・深版</p><h1>海底探険 深版<br><span>遊び方ガイド</span></h1><p>欲しいのは海底の財宝。でも、<strong>呼吸に使う空気は全員でひとつ。</strong> 一歩深く進むか、潜水艦へ戻るか。持ち帰って初めて財宝が得点になります。</p><p class="ds-spec">オインクゲームズ・2〜6人・約30分・<span>8歳以上</span></p></div>{ART}</header>
<nav class="ds-nav" aria-label="ページ内の目次"><a href="#ds-prep">準備</a><a href="#ds-turn">手番</a><a href="#ds-example">ダイス図解</a><a href="#ds-return">帰還</a></nav>
<section id="ds-prep"><p class="ds-kicker">01 / 潜る前に</p><h2>潜水艦を起点に、財宝の道を作る</h2><ol class="ds-line"><li><strong>行きも帰りも、同じ道をたどる</strong>潜水艦の先へ、財宝チップを裏向きに並べます。深い方のチップほど高得点が期待できますが、数字はまだ見えません。</li><li><strong>自分のコマと、全員で使う空気</strong>探険家は潜水艦から出発。空気は個別ではなく共有です。深版の追加ルールでは、出る目の違う特殊ダイス3つを使います。</li></ol></section>
<section id="ds-turn"><p class="ds-kicker">02 / 進む・戻る・拾う</p><h2>財宝を拾うと、次の手番の空気に響く</h2><p>探険中は深く進むか、潜水艦へ引き返すかを考えます。止まった場所に財宝があれば、拾うか残すかを選べます。さらに拾えば得点の候補は増えるものの、そのプレイヤーの手番が来るたび、持っている財宝の枚数ぶんだけ共有の空気が減ります。</p><p><strong>ダッシュはダイスを振る前に決めます。</strong> 出た目を見てからの後出しはできません。</p></section>
<section id="ds-example"><p class="ds-kicker">03 / 深版の1手</p><h2>同じ3・1・2でも、選べる合計が違う</h2>
<figure class="ds-plot"><div class="ds-cartridges" aria-label="特殊ダイス3つで、0か3のダイスが3、1か3が1、1か2が2"><div><small>0・3 が出る</small><b>3</b></div><div><small>1・3 が出る</small><b>1</b></div><div><small>1・2 が出る</small><b>2</b></div></div><div class="ds-fork"><div><h3>通常</h3><strong>2つを選ぶ → {totals}</strong><p>例：3と2を選ぶと、出目の合計は5。大きい合計にする義務はありません。</p></div><div><h3>ダッシュ</h3><p class="ds-dash-timing">振る前にダッシュを宣言</p><strong>3つを使う → {sum(ROLL)}</strong><p>3＋1＋2＝6。引き換えに共有の空気を1つ使います。</p></div></div><figcaption>図はダイスの「出目の合計」の比較です。財宝を持って進むときの移動処理までを表す図ではありません。部品は説明用に描いた図です。</figcaption></figure></section>
<section id="ds-return"><p class="ds-kicker">04 / 海面に戻るまで</p><h2>深さではなく、持ち帰った財宝で勝負</h2><div class="ds-ledger"><p><strong>潜水艦に戻れたら：</strong>持ち帰った財宝が得点になります。共有の空気が尽きるまでに戻れなければ、その探険で拾った財宝は自分の得点になりません。</p><aside><strong>よくある取り違え：</strong>ダッシュの空気1つは自分専用ではありません。次の人が利用できる空気も減ります。</aside></div></section>
<footer><p>深版には従来ルール用のダイスも同梱。上は深版の追加ルールで遊ぶときの要点です。移動時の細かな処理、探険の回数、同点時の扱いは、手元の深版の説明書を確認してください。</p><a href="{u('games/deep-sea-adventure-boost/')}">海底探険 深版の作品情報へ</a><a href="{PUBLISHER}">出版社の深版紹介</a><a href="{ORIGINAL}">通常版の紹介と共通の仕組み</a></footer>
</article>''', PATH, extra=f"<style>{CSS}</style>")
