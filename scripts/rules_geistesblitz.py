"""静的、独自の例と挿絵による通常版おばけキャッチの案内。"""
PATH = "guides/rules/geistesblitz/"
JP = "https://mobiusgames.shop-pro.jp/?pid=144928683"
RULES = "https://pim.simba-dickie.com/Product/Zoch/Young%20%26%20Wild/601129800%20Geistesblitz/099%20Middleware%20%28Import%20only%29/601129800_Geistesblitz_Rules-online_DE-EN-FR-IT.pdf#page=7"
PIECES = (("オバケ", "白"), ("ネズミ", "灰色"), ("いす", "赤"), ("ボトル", "緑"), ("本", "青"))
SWATCH = {"白": "#fffdfa", "灰色": "#777580", "赤": "#a13745", "緑": "#3d7150", "青": "#345e8d"}
MATCH_EXAMPLE = (("本", "青"), ("ボトル", "白"))
MISSING_EXAMPLE = (("ネズミ", "緑"), ("オバケ", "青"))


def example_decision(pictures):
    exact = set(PIECES) & set(pictures)
    if exact:
        return exact
    forms, colors = zip(*pictures)
    return {(obj, hue) for obj, hue in PIECES if obj not in forms and hue not in colors}


def skip_rows(pictures):
    forms, colors = zip(*pictures)
    out = []
    for obj, hue in PIECES:
        reason = "形が写っている" if obj in forms else "色が写っている" if hue in colors else "色も形も写っていない"
        out.append(f'<li><span><i style="--gb-ink:{SWATCH[hue]}" aria-hidden="true"></i>{hue}・{obj}</span><b>{reason}</b></li>')
    return "".join(out)


def render_geistesblitz_rules(shell, u, asset):
    return shell(
        "おばけキャッチの遊び方｜写ったものと、写らなかったもの",
        "通常版のおばけキャッチ（2〜8人・20〜30分・8歳以上）。写真に正しい色があれば取る。なければ写っていない色と形を探す。二通りの見分け方を図解。",
        f"""
<style>
.gb-sheet{{max-width:66rem;margin:auto;color:#302536;background:#fff6ea;border:1px solid #b39881}}
.gb-hero{{position:relative;isolation:isolate;display:grid;grid-template-columns:minmax(0,.77fr) minmax(0,1.23fr);align-items:stretch;background:#261d30;color:#fbe9d6}}
.gb-cover{{display:block;width:100%;height:100%;min-height:15rem;object-fit:cover}}
.gb-head{{padding:clamp(.95rem,3.7vw,2.7rem);align-self:center}}
.gb-head h1{{font-size:clamp(1.75rem,3.25vw,2.6rem);line-height:1.15;margin:.2rem 0 .65rem;color:#fff0db}}
.gb-head h1 span{{display:inline-block;white-space:nowrap}}.gb-head p{{margin:.36rem 0;line-height:1.6}}.gb-head small{{color:#ecd0af;letter-spacing:.13em;font-weight:700}}
.gb-head strong{{display:block;margin-top:.8rem;font-size:.95rem;color:#fbdbac}}
.gb-tape{{display:flex;gap:0 1rem;flex-wrap:wrap;padding:0 clamp(.9rem,3vw,2rem);background:#e8b998;border-top:1px solid #c99878}}
.gb-sheet a{{text-decoration:underline;text-underline-offset:.19em;color:#642c49}}
.gb-sheet a:focus-visible{{outline:3px solid #82432c;outline-offset:2px}}
.gb-sheet .gb-tape a,.gb-credits a{{display:inline-flex;min-height:44px;align-items:center}}
.gb-main{{max-width:55rem;margin:auto;padding:clamp(.78rem,3.4vw,2.7rem)}}
.gb-main section{{scroll-margin-top:6rem}}.gb-main h2{{line-height:1.34;font-size:clamp(1.3rem,3vw,2rem);margin:.85em 0 .55em}}.gb-main p,.gb-main li{{line-height:1.75}}
.gb-examples{{margin:1.1rem 0;padding:clamp(.65rem,3vw,1.35rem);background:#eee0d6;border:1px solid #ac8c88}}
.gb-examples figcaption{{padding-bottom:.6rem;font-weight:750;color:#503548}}
.gb-decision{{display:grid;grid-template-columns:minmax(0,.82fr) minmax(0,1.18fr);gap:.85rem}}
.gb-branch{{border:1px solid #b99796;background:#fff9ec;padding:clamp(.58rem,2vw,1rem);border-top:4px solid #794658}}
.gb-branch h3{{font-size:1.09rem;margin:0 0 .45rem;line-height:1.45}}.gb-branch p{{margin:.44rem 0}}
.gb-examples .gb-evidence{{background:#40304a;color:#fff0dc;padding:.38rem .56rem;border-radius:.16rem;font-size:.9rem}}
.gb-results{{padding:0;margin:.55rem 0 0;list-style:none}}
.gb-results li{{display:flex;justify-content:space-between;align-items:baseline;gap:.55rem .35rem;flex-wrap:wrap;padding:.23rem .04rem;border-bottom:1px dashed #b9a1a0;font-size:.88rem}}
.gb-results span{{display:inline-flex;gap:.35rem;align-items:center;font-weight:650}}
.gb-results i{{width:.92rem;height:.92rem;display:inline-block;border:1px solid #645263;border-radius:50%;background:var(--gb-ink)}}
.gb-results li:nth-child(3){{background:#e9dfad;border-color:#9b8663;padding-inline:.24rem;color:#3d302d}}
.gb-setup{{margin-bottom:1.1rem;padding:.1rem 0 .5rem;border-bottom:1px solid #b79c98}}.gb-setup ol{{padding-left:1.3rem}}.gb-setup li+li{{margin-top:.35rem}}
.gb-credits{{display:flex;flex-wrap:wrap;gap:0 .9rem;border-top:1px solid #b79c98;margin-top:1rem}}
@media(max-width:680px){{.gb-hero{{grid-template-columns:1fr}}.gb-head{{padding:.88rem .88rem .36rem}}.gb-cover{{width:100%;height:auto;min-height:0;object-fit:contain}}.gb-decision{{grid-template-columns:1fr}}.gb-tape{{column-gap:.7rem}}.gb-tape a{{font-size:.84rem}}}}
</style>
<article class="gb-sheet">
<header class="gb-hero"><div class="gb-head"><small>きょうボド　夜の写真室</small><h1><span>おばけキャッチ</span><wbr><span>の遊び方</span></h1><p>一枚の写真で、見るところが逆になる。手を伸ばす前の一瞬が勝負です。</p><strong>通常版 ｜ 2〜8人・20〜30分・8歳以上</strong></div><img class="gb-cover" src="{asset('rules/geistesblitz-darkroom.svg')}" width="1000" height="530" decoding="async" alt="夜の写真室に閃光が走り、揺れる布と赤い椅子が浮かぶオリジナルの挿絵。実物のカードや商品画像ではありません。"></header>
<nav class="gb-tape" aria-label="遊び方の目次"><a href="#gb-eliminate">写真の見分け方</a><a href="#gb-start">置き方と進め方</a><a href="#gb-score">勝ち方と間違い</a></nav>
<div class="gb-main">
<section id="gb-eliminate"><h2>色も形も写っていない</h2><p>写真にコマと<strong>形も色も同じ</strong>ものが一つあれば、そのコマへ。なければ逆で、対象になるのは<strong>写真に形も色も出てこない</strong>コマです。</p>
<figure class="gb-examples"><figcaption>二通りの判断を比べる説明図。実物のカードを再現したものではありません。</figcaption>
<div class="gb-decision">
 <div class="gb-branch"><h3>1　ぴったり写っている</h3><p class="gb-evidence">写真：青い本 ／ 白いボトル</p><p><strong>取るのは青い本。</strong>ボトルの形だけでは取れません。写真のボトルは白、実際のコマは緑です。</p></div>
 <div class="gb-branch"><h3>2　ぴったり写っていない</h3><p class="gb-evidence">写真：緑のネズミ ／ 青いオバケ</p><ul class="gb-results" aria-label="五つのコマを形と色で確認">{skip_rows(MISSING_EXAMPLE)}</ul><p><strong>取るのは赤いいす。</strong>「いす」も「赤」も、どちらも写っていません。</p></div>
</div></figure></section>
<section class="gb-setup" id="gb-start"><h2>写真が開いたら、全員が同時に考える</h2><ol>
<li>オバケ・ネズミ・いす・ボトル・本の五つのコマを中央に輪にして置き、写真カード60枚を混ぜて裏向きの山にします。</li>
<li>最初の人が、全員が同時に見られるように山の一枚を表にします。順番に取るのではなく、みんな同時に片手で、一つのコマだけをねらいます。</li>
<li>最初に正しいコマを取った人が、表になったカードを受け取り、次のカードをめくります。</li></ol></section>
<section id="gb-score"><h2>急いで取るほど、見落としが効いてくる</h2>
<p>違うコマを取った人は、すでに獲得したカードがあれば一枚渡します。正しいコマを取った人は、表の一枚に加え、そのカードも受け取ります。山がなくなったら終了。手元のカードがいちばん多い人が勝ちです。</p>
<p>ここでは通常版の「取る」遊び方を紹介しています。本が写真にあるときだけ答えを声に出すルールは公式の別の遊び方なので、まずは混ぜずに遊んでみてください。</p>
<div class="gb-credits"><a href="{JP}">メビウスゲームズ：国内向け商品情報</a><a href="{RULES}">Zoch：通常版の公式ルール（英語ほかPDF）</a><a href="{u('games/geistesblitz/')}">作品情報に戻る</a></div></section>
</div></article>""",
        PATH,
    )
