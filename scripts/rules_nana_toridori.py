"""Static editorial illustration and rules for Arclight's ナナトリドリ."""
from pathlib import Path

PATH = "guides/rules/nana-toridori/"
OFFICIAL = "https://arclightgames.jp/product/767toridori/"
ART = (Path(__file__).resolve().parents[1] / "assets/rules/nana-dusk-aviary.svg").read_text(encoding="utf-8")
CSS = """
.nt-guide{--ink:#18343e;--cream:#faf3e3;max-width:1000px;margin:auto;color:var(--ink);line-height:1.68}
.nt-guide :is(p,h1,h2,h3,figure){margin:0}.nt-guide a{color:#19505a;text-underline-offset:.18em}
.nt-hero{display:grid;grid-template-columns:5fr 6fr;align-items:center;background:#183743;color:#fff1cf;border-radius:15px 15px 0 0;overflow:hidden}
.nt-intro{padding:clamp(14px,3vw,32px);min-width:0}.nt-intro h1{color:#fff1cf;font-size:clamp(25px,4vw,42px);line-height:1.22;margin:7px 0 10px}
.nt-facts{margin-top:10px!important;font-size:.85rem;color:#f4d6aa}
.nt-eyebrow{color:#516e70;font-weight:800;letter-spacing:.06em;font-size:.76rem}.nt-intro .nt-eyebrow{color:#efd0a2}
.nt-cover-art{position:relative;min-width:0;align-self:stretch;display:grid;background:#224956}.nt-cover-art svg{width:100%;height:auto;margin:auto;display:block}
.nt-cover-art figcaption{position:absolute;bottom:0;right:0;padding:3px 7px;background:#234151;color:#ffedc5;font-size:.68rem}
.nt-index{display:flex;flex-wrap:wrap;gap:0 16px;padding:0 10px;background:#eee0c3;border-bottom:1px solid #baaa87}
.nt-index a,.nt-back{min-height:44px;display:inline-flex;align-items:center;font-weight:750}
.nt-guide section{margin-top:25px;scroll-margin-top:100px}.nt-guide h2{font-size:clamp(21px,3.8vw,34px);line-height:1.28;margin:4px 0 8px}
.nt-guide section p+p{margin-top:8px}.nt-guide h3{font-size:1rem}
.nt-example{padding:clamp(13px,3vw,24px);background:var(--cream);border-top:5px solid #54827f}
.nt-steps{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}
.nt-step{padding:9px 12px;border:1px solid #b7a782;min-width:0;background:#fff9ed}.nt-step:last-child{grid-column:1/-1;background:#e1eade;border-color:#748c80}
.nt-pips{display:flex;flex-wrap:wrap;gap:5px;margin:6px 0!important;font-weight:800}.nt-pips span{display:grid;place-content:center;width:1.6rem;height:1.6rem;border:1px solid #816f55;border-radius:50%;background:#e9dabe}.nt-pips .nt-match{background:#37645c;color:#fff4d4;border-color:#19453d}.nt-pips .nt-new{background:#fff2c3;color:#214e44;border:2px dashed #265a50}
.nt-duel{background:#f2e8db;border-left:5px solid #aa734f;padding:clamp(13px,3vw,24px)}.nt-footer{margin-top:25px;border-top:1px solid #b4a389;padding-top:8px}
@media(max-width:620px){.nt-hero,.nt-steps{grid-template-columns:1fr}.nt-cover-art svg{height:clamp(130px,48vw,220px)}}
"""
def pips(numbers, match=(), added=()):
    return '<p class="nt-pips" aria-label="手札の順：'+'、'.join(map(str,numbers))+'">' + ''.join(
        f'<span class="{"nt-new" if i in added else "nt-match" if i in match else ""}" aria-hidden="true">{n}</span>'
        for i,n in enumerate(numbers))+'</p>'
def render_nana_toridori_rules(shell,u,asset):
    return shell("ナナトリドリの遊び方｜手札を動かさずにそろえる","ナナトリドリの3〜6人用の準備、場の札を回収して組を育てる実例、勝敗、2人用のパスを独自の図で解説します。",f"""
<article class="nt-guide" aria-labelledby="nt-title">
<header class="nt-hero"><div class="nt-intro"><span class="nt-eyebrow">夕暮れの止まり木 ／ アークライト版</span><h1 id="nt-title">ナナトリドリの遊び方</h1>
<p>離れた2枚の間から1枚抜くと、次の手が育つ。手札を並べ替えない大富豪系のカードゲームです。</p><p class="nt-facts">2〜6人・10〜20分・6歳以上<br>3〜6人は基本ルール、2人はデュエル</p></div>
<figure class="nt-cover-art">{ART}<figcaption>当サイト独自のイメージイラスト</figcaption></figure></header>
<nav class="nt-index" aria-label="ナナトリドリ目次"><a href="#nt-setup">準備・手番</a><a href="#nt-join">手札の実例</a><a href="#nt-end">勝敗</a><a href="#nt-duel">2人の場合</a></nav>
<section id="nt-setup"><span class="nt-eyebrow">01 ／ 3〜6人の基本ルール</span><h2>8枚ずつ配り、手札の順番を変えない</h2>
<p>数字カードを混ぜ、各自に8枚配ります。残りは山札にし、場と捨て札の場所を空けます。各自の色のペンギンコマ2個とサマリー1枚を受け取り、最初の人を決めて時計回りに進みます。</p>
<p>手番には、札を出すかパスします。空の場には好きな1枚か、手札で隣り合う同じ数字の組を出せます。場に札があるなら、まず<strong>枚数が多い組</strong>が強く、同じ枚数なら数字が大きい組が強くなります。場と同じ強さの組は出せません。</p>
<p>出した人は、直前に場にあった組をまとめて手札の好きな場所へ差し込むか、捨てます。基本ルールでパスした人は山札から1枚引き、手札に入れるか捨てます。</p></section>
<section id="nt-join" class="nt-example"><span class="nt-eyebrow">02 ／ 今の一手で、次の組を育てる</span><h2>間の3を出せば、2がつながる</h2>
<p>場は2が1枚。あなたの手札の一部に、2・3・2がこの順で並んでいます。</p>
<div class="nt-steps">
<div class="nt-step"><h3>1　まだ2はまとめて出せない</h3>{pips((2,3,2),(0,2))}<p>同じ数字でも、3を挟んでいるからです。</p></div>
<div class="nt-step"><h3>2　場の2より強い3を1枚出す</h3>{pips((2,2),(0,1))}<p>手札から3が抜け、残った2が隣り合います。</p></div>
<div class="nt-step"><h3>3　前の2を横に差して、2が3枚に</h3>{pips((2,2,2),(0,1),(2,))}<p>この手番に出したのは3だけ。そろえた2の組は、次の手番以降に出せる機会を待ちます。</p></div></div>
<a class="nt-back" href="{u('scenes/family/')}#experience-nana-toridori">家族で遊ぶ候補へ戻る</a></section>
<section id="nt-end"><span class="nt-eyebrow">03 ／ 最後の一人を避ける</span><h2>最後に残った人だけ、ペンギンを1個返す</h2>
<p>出した札に誰も続かず、最後に出した人まで手番が戻ったら場を捨てます。その人（すでに上がったなら次の人）から、空の場に出し直します。</p>
<p>手札を出し切った人から上がり、残りが一人になったらその回は終了。その人はペンギンを1個箱に返し、次の回を始めます。ペンギンが0個になった人が負け、ほかの全員が勝ちです。</p></section>
<section id="nt-duel" class="nt-duel"><span class="nt-eyebrow">04 ／ 基本ルールとは別の2人戦</span><h2>パスに使うのは、手前の表向き2枚</h2>
<p>各自の手札は11枚。別に2枚を自分の手前に表向きに置き、残り37枚は使いません。パスするなら手前の1枚を手札に入れるか捨てます。<strong>手前の札がなければ、パスした時点で負け</strong>です。</p>
<p>札を出すとき、同じ数字なら手前の札も一緒に出せます。今の組を強くする代わりに、パスに使える札を消費します。手札を出し切るか、相手がパスで脱落すれば勝ちです。</p></section>
<footer class="nt-footer"><a class="nt-back" href="{u('games/nana-toridori/')}">ナナトリドリの商品情報に戻る</a><p>出典：<a href="{OFFICIAL}">アークライトの遊び方と商品情報</a>。丸い数字と挿絵は当サイト独自の図解で、製品の写真やカード絵ではありません。</p></footer>
</article>""",PATH,extra=f"<style>{CSS}</style>")
