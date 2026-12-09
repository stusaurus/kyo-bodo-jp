"""An original editorial trading folio for GP's Japanese base game."""
PATH = "guides/rules/catan/"
JP = "https://gp-inc.biz/items/catan-standard/"
HOW = "https://catan.jp/guide/howto/"
FAQ = "https://gp-inc.biz/catan-faq/"


def render_catan_rules(shell, u, asset):
    return shell(
        "カタンの遊び方｜木材を渡すか、街道を伸ばすか",
        "ジーピーの日本語スタンダード版。3〜4人・約60分・8歳以上。資源を受け取る仕組み、交易で建て方が変わる一手、10点の勝利条件を、オリジナルの図で紹介。",
        f"""
<style>
.ct-folio{{max-width:68rem;margin:auto;border:1px solid #c0ad8c;background:#f9f2df;color:#263b3e}}
.ct-cover{{position:relative;background:#143a43;color:#f8edcf;overflow:hidden;isolation:isolate;min-height:320px;display:grid;align-items:end}}
.ct-cover img{{width:100%;height:100%;position:absolute;inset:0;object-fit:cover;object-position:62% 56%;z-index:-2}}
.ct-cover::before{{content:"";position:absolute;inset:0;background:linear-gradient(91deg,#122d38 0%,#142f3ae9 26%,#15364132 68%,transparent);z-index:-1}}
.ct-cover>div{{padding:clamp(1.2rem,4vw,2.65rem);width:min(100%,32rem);box-sizing:border-box}}
.ct-cover h1{{font-size:clamp(2rem,4.9vw,3.25rem);line-height:1.15;margin:.16em 0 .24em;color:#fff2d0;letter-spacing:.02em}}
.ct-kicker{{font-size:.81rem;letter-spacing:.16em;color:#efc68e;font-weight:800;margin:0}}
.ct-cover p{{line-height:1.64}}.ct-spec{{display:flex;flex-wrap:wrap;column-gap:.62rem;row-gap:.01rem;font-weight:760;color:#ffe4ac;margin:.65rem 0 0}}.ct-spec span{{white-space:nowrap}}
.ct-read{{margin:auto;padding:clamp(.8rem,3vw,2rem);max-width:52rem}}
.ct-read section{{scroll-margin-top:7rem;margin:0 0 1.55rem;border-top:1px solid #bda582;padding-top:.85rem}}
.ct-read h2{{font-size:clamp(1.25rem,3.6vw,1.8rem);color:#173c49;margin:.3rem 0;line-height:1.45}}
.ct-read h3{{color:#254650;font-size:1.07rem;margin:.36rem 0}}
.ct-read p,.ct-read li{{line-height:1.73;margin:.3rem 0 .65rem}}
.ct-nav{{display:flex;flex-wrap:wrap;column-gap:1.12rem;padding:0 clamp(.82rem,4vw,2.65rem);background:#e9dbbb;border-bottom:1px solid #bba681}}
.ct-folio a{{color:#174753;text-underline-offset:.22em}}
.ct-folio a:focus-visible{{outline:3px solid #8c3f27;outline-offset:2px}}
.ct-folio .ct-nav a,.ct-folio .ct-source a{{min-height:44px;display:inline-flex;align-items:center}}
.ct-trade{{margin:.95rem 0;background:#fffdf1;border:1px solid #bba481}}
.ct-trade figcaption{{background:#204751;color:#fff5d4;font-size:1rem;padding:.56rem .83rem;font-weight:770}}
.ct-flow{{list-style:none;padding:0 .75rem;margin:0}}
.ct-flow li{{padding:.61rem 0;margin:0;border-bottom:1px solid #d8c8ac;display:grid;grid-template-columns:minmax(5.4rem,1fr) 2.8fr;gap:.55rem}}
.ct-flow b{{color:#70412e;font-size:.95rem}}
.ct-flow strong{{color:#1f4952}}
.ct-choice{{display:grid;grid-template-columns:1fr 1fr;gap:.7rem;padding:.75rem}}
.ct-choice>div{{background:#e6eada;border-left:4px solid #547669;padding:.55rem .7rem}}
.ct-choice>div:last-child{{background:#f4e5d0;border-color:#a16746}}
.ct-route-cells{{display:flex;align-items:center;flex-wrap:wrap;gap:.4rem;margin:.65rem 0;padding:.61rem;border:1px dashed #b09875;color:#234a51}}
.ct-route-cells span{{padding:.25rem .41rem;background:#fff8e6;font-weight:760}}.ct-route-cells span[aria-label="不可"]{{background:#f5ded0;color:#773722}}
.ct-source{{display:flex;flex-wrap:wrap;gap:0 1rem}}
@media(max-width:640px){{.ct-cover{{min-height:auto;padding-top:clamp(112px,41vw,210px)}}.ct-cover img{{height:clamp(145px,50vw,240px);object-position:60% 43%}}.ct-cover::before{{background:linear-gradient(0deg,#122f3b 50%,#102d3900 100%);top:clamp(80px,32vw,135px)}}.ct-cover>div{{padding:.9rem;max-width:none}}.ct-cover h1{{font-size:clamp(1.65rem,7vw,2.3rem)}}.ct-choice{{grid-template-columns:1fr}}.ct-flow li{{grid-template-columns:4.9rem minmax(0,1fr);gap:.39rem}}}}
</style>
<article class="ct-folio">
<header class="ct-cover"><img class="ct-coast" src="{asset('rules/catan-copper-estuary.svg')}" width="1000" height="560" decoding="async" alt="海へ開く入り江と、林から集落へ続く道を描いたオリジナルの版画。商品画像や実際の盤面ではありません。">
<div><p class="ct-kicker">交渉で、行ける場所が変わる</p><h1>カタンの遊び方</h1><p>手元に木材が一枚余ったとき。その木を渡して家を建てるのか、次の場所へ向かう道に使うのか。</p><p class="ct-spec"><span>日本語スタンダード版</span><span>3〜4人</span><span>約60分</span><span>8歳以上</span></p></div></header>
<nav class="ct-nav" aria-label="遊び方の目次"><a href="#ct-market">木材を交換する一手</a><a href="#ct-settlement">建て方と勝ち方</a><a href="#ct-seven">7が出たら</a></nav>
<div class="ct-read">
<section id="ct-market"><h2>同じ「8」で、二人に木材。道が分かれるのはそのあと</h2>
<p>サイコロ2個の合計に合う土地から、その土地に接する<strong>全員</strong>が資源を受け取ります。開拓地は1枚、都市は2枚。自分の番だけの収入ではありません。</p>
<figure class="ct-trade"><figcaption>一手の図解：木材を1枚渡すと、開拓地の材料がそろう</figcaption>
<ol class="ct-flow"><li><b>① 収入</b><div>あなたが8を出した。8の森林に接するあなたの開拓地は<strong>木材1枚</strong>、相手の都市は木材2枚。盗賊はいない例です。</div></li>
<li><b>② 交渉</b><div>あなたの手元は木材2、レンガ1、小麦1。相手が応じれば、<strong>木材1枚を渡して羊毛1枚を受け取る</strong>。</div></li>
<li><b>③ 建設</b><div>木材・レンガ・小麦・羊毛が1枚ずつ。自分の街道につながり、間隔ルールを満たす空いた交差点に開拓地を建てられます。</div></li></ol>
<div class="ct-choice"><div><h3>木材を渡す</h3><p>この手番に開拓地を建てて1点。接する土地の、次の出目から収入が増えます。</p></div><div><h3>木材を取っておく</h3><p>交易を断ることもできます。木材とレンガで街道を1本伸ばし、別の行き先を目指します。</p></div></div>
</figure><p>他の人と取引できるのは手番の人。まとまらなくても、銀行では原則として同じ資源4枚を別の資源1枚に交換でき、対応する港に拠点があれば交換比率が変わります。</p></section>
<section id="ct-settlement"><h2>土地の真ん中でなく、角に建てる</h2><p>最初は地形と数字を並べ、砂漠に盗賊を置きます。初めてなら説明書の推奨配置から。自分で配置を選ぶ場合は、全員が順に開拓地とそれに接する街道を1組ずつ置き、逆順でもう1組を置きます。最初の資源は2つ目の開拓地に接する資源地形から1枚ずつ。</p>
<div class="ct-route-cells" aria-label="隣接の間隔ルール。既存の家から一つ隣は不可。二つ先は条件次第。"><span>建物のある角</span><i aria-hidden="true">―</i><span aria-label="不可">すぐ隣は不可</span><i aria-hidden="true">―</i><span>その先は候補</span></div>
<p>実際の手番では、空き地でも自分の街道とつながっていなければ建てられません。周囲すぐ隣の角に他の建物が一つでもあれば、そこも不可です。</p>
<p>開拓地1点、都市は合計2点。開拓地から都市へ変えても1点と2点を足しません。最長交易路、最大騎士力、勝利ポイントの発展カードもあり、<strong>自分の手番で10点以上</strong>になった人が勝ちです。</p></section>
<section id="ct-seven"><h2>7は収入の数字ではない</h2><p>資源は産出せず、資源を8枚以上持つ人は自分で半分（端数は切り捨て）を戻します。手番の人は盗賊を別の土地へ動かし、その土地に接する相手のうち一人から、資源があれば見ずに1枚引きます。盗賊がいる間、その土地は出目が合っても産出しません。</p><p>発展カードや港の細部、拡張版との違いは手元の版の説明書を確認してください。このページは日本語スタンダード版の3〜4人での遊び方です。</p>
<div class="ct-source"><a href="{JP}">ジーピー：日本語版の仕様</a><a href="{HOW}">日本カタン協会：初期配置・手番</a><a href="{FAQ}">ジーピー：取引と盗賊のFAQ</a><a href="{u('games/catan/')}">作品情報に戻る</a></div></section>
</div></article>""",
        PATH,
    )
