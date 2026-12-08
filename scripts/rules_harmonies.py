"""Independent field notebook for the Japanese Harmonies base game."""

PATH = "guides/rules/harmonies/"
JP = "https://hobbyjapan.games/harmonies/"
RULES = "https://cdn.svc.asmodee.net/production-libelludv2/uploads/2026/08/LIBELLUD_HARMONIES_RULES_JP_compressed.pdf"
FAQ = "https://www.libellud.com/game/harmonies/"


def render_harmonies_rules(shell, u, asset):
    return shell(
        "ハーモニーズの遊び方｜樹木の高さ・動物の生息地を図解",
        "ハーモニーズ日本語版の基本ルール。地形3個の取り方、重ね方、木の高さで動物が来るかを図解。得点・終了・1人用も解説。",
        f"""
<style>
.ha-survey{{max-width:68rem;margin:auto;background:#f9f5e9;color:#293d32;border:1px solid #c4c6ac}}
.ha-survey-hero{{position:relative;margin:0;background:#2b4b3d;min-width:0}}
.ha-survey-hero img{{width:100%;display:block;height:clamp(200px,36vw,405px);object-fit:cover;object-position:51% 67%}}
.ha-survey-hero figcaption{{color:#fff1d3;background:#34493b;line-height:1.4;font-size:.82rem;padding:.45rem clamp(.9rem,4vw,2.7rem)}}
.ha-head{{padding:clamp(1rem,4.8vw,2.65rem) clamp(.92rem,5vw,3rem);border-bottom:1px solid #a8b69b;background:#f3ecd9}}
.ha-headgrid{{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:end;gap:1rem}}
.ha-kicker{{color:#615630;font-size:.81rem;letter-spacing:.12em;font-weight:850;margin:0 0 .35rem}}
.ha-head h1{{font:800 clamp(1.9rem,5.7vw,3.4rem)/1.16 Georgia,"Hiragino Mincho ProN","Noto Serif JP",serif;color:#284637;margin:0}}
.ha-head h1 small{{display:block;font:inherit;font-size:.47em;margin-top:.22rem;line-height:1.45}}
.ha-intro{{font-size:clamp(.98rem,2.1vw,1.13rem);line-height:1.7;max-width:36rem;margin:.64rem 0 0}}
.ha-stamp{{display:flex;gap:.4rem .72rem;flex-wrap:wrap;align-self:end;max-width:16rem;margin:0;padding:.65rem .7rem;border-top:2px solid #867b4f;border-bottom:1px solid #aa9b77;line-height:1.5;color:#4d502e;font-size:.93rem}}
.ha-map-nav{{display:flex;flex-wrap:wrap;column-gap:1.08rem;background:#e0e9d9;padding:0 clamp(.82rem,4.8vw,3rem)}}
.ha-survey :is(.ha-map-nav,.ha-sources) a{{display:inline-flex;align-items:center;min-height:44px;color:#245344;text-underline-offset:.2em}}
.ha-survey a:focus-visible{{outline:2px solid #8d572e;outline-offset:3px}}
.ha-guide{{max-width:53rem;margin:auto;padding:clamp(.84rem,4vw,2.3rem)}}
.ha-guide section{{padding:0 0 1.1rem;margin:0 0 1.24rem;border-bottom:1px solid #bcc5ac;scroll-margin-top:7rem}}
.ha-guide h2{{font:800 clamp(1.32rem,3.4vw,2.1rem)/1.35 Georgia,"Hiragino Mincho ProN",serif;color:#264e3b;margin:.25rem 0 .42rem}}
.ha-guide h3{{color:#3b5940;margin:.78rem 0 .37rem;line-height:1.45;font-size:1.06rem}}
.ha-guide p,.ha-guide li{{line-height:1.73;margin:.35rem 0}}
.ha-field-steps{{list-style:none;padding:0;display:grid;gap:.54rem}}
.ha-field-steps li{{padding:.58rem .65rem;border-left:4px solid #778a5a;background:#e9eedf}}
.ha-field-steps strong{{display:block;color:#315840}}
.ha-cutaway{{background:#f0ecdc;border:1px solid #bbb394;padding:clamp(.7rem,2.7vw,1.2rem);margin:.9rem 0 1.1rem}}
.ha-cutaway figcaption{{font-weight:850;color:#315042;font-size:1.08rem;line-height:1.45}}
.ha-altitudemap{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:.62rem 0 0;border:1px solid #c7c1a7;background:#f8f4e9}}
.ha-column{{min-width:0;padding:.45rem .48rem .57rem;border-right:1px solid #d3c9ad;text-align:center;color:#434731}}
.ha-column:last-child{{border-right:none}}
.ha-column[data-target=true]{{background:#e0ead7;color:#2e553d}}
.ha-column strong{{display:block;font-size:.95rem;line-height:1.35}}
.ha-column small{{display:block;font-size:.78rem;line-height:1.5;margin-top:.25rem}}
.ha-column svg{{display:block;width:100%;height:auto;max-width:8rem;margin:auto}}
.ha-soilnote{{padding:.54rem .7rem;background:#e8e0c3;color:#483f2c;border-left:4px solid #a18b55}}
.ha-scores{{padding-left:1.2rem}}
.ha-sources{{display:flex;flex-wrap:wrap;column-gap:1.02rem}}
@media(max-width:680px){{.ha-headgrid{{grid-template-columns:1fr;gap:.66rem}}.ha-stamp{{padding:.3rem 0;max-width:none;border-top:1px solid #a19770;column-gap:.54rem}}.ha-survey-hero img{{height:clamp(174px,61vw,340px);object-position:49% 66%}}}}
</style>
<article class="ha-survey">
<figure class="ha-survey-hero"><img class="ha-riparian-art" src="{asset('rules/harmonies-riparian-field-note.webp')}" width="1080" height="720" decoding="async" alt="日が差す川辺と、土手の上に立つ木。手前にカワセミがとまるオリジナル挿絵。商品や盤面の画像ではありません。"><figcaption>川辺の風景を描いたオリジナル挿絵。実際のカードや盤面は再現していません。</figcaption></figure>
<header class="ha-head"><div class="ha-headgrid"><div>
<p class="ha-kicker">川辺の観察帖 / 地形と生息地</p>
<h1>ハーモニーズ<small>遊び方ガイド</small></h1>
<p class="ha-intro">高い木を作るだけでは、狙った動物は来ない。川と木の位置がぴたりとかみ合ったとき、自分の景色に一つ居場所が増えます。</p>
</div><p class="ha-stamp" aria-label="日本語基本セットの仕様"><b>1〜4人</b><b>10歳以上</b><span>公式目安 約30分</span></p></div></header>
<nav class="ha-map-nav" aria-label="遊び方の目次"><a href="#ha-grove">準備と手番</a><a href="#ha-height">樹木の高さを図で見る</a><a href="#ha-settle">動物の置き方</a><a href="#ha-score">得点と1人用</a></nav>
<div class="ha-guide">
<section id="ha-grove"><h2>まず、三つまとめて地形を選ぶ</h2>
<p>2〜4人では中央ボードの5か所に袋からトークンを3個ずつ置き、動物カードを5枚並べます。個人ボードは全員同じ面に。初回はA面で、自然の精霊カードは使わず始めると分かりやすいです。</p>
<ol class="ha-field-steps"><li><strong>必ず1回：同じ場所のトークンを3個取って置く</strong>別の場所から好きな1個ずつを集めるのではありません。自分の景色へ3個を置きます。</li><li><strong>任意・1回まで：並んだ動物カードを1枚取る</strong>カードの枠に動物駒を置いておきます。個人ボードの上に置く未完了のカードは、同時に4枚まで。</li><li><strong>任意・何回でも：条件がそろった動物駒を置く</strong>トークンを一つ置くたび、次を置く前に動物を迎えることもできます。</li></ol>
<p>手番の最後に取った枠へトークン3個を補充し、動物の列も必要なら5枚に戻します。</p>
</section>
<section id="ha-height"><h2>同じ緑でも、枝の下に何枚あるかを見る</h2>
<p>空いているマスならどの色も置けます。重ねるのは山岳・建物・樹木の決まった積み方だけ。既にあるトークンの下へ差し込んだり、動物駒のマスに追加したりはできません。</p>
<figure class="ha-cutaway"><figcaption>高さ2の樹木なら、茶1枚の上に緑1枚。</figcaption>
<div class="ha-altitudemap" aria-label="同じ緑を使う3種類の樹木の断面">
<div class="ha-column"><svg viewBox="0 0 85 85" aria-hidden="true"><path d="M9 72h67" stroke="#8b805c" stroke-width="1.5"/><path d="M21 69v-13h43v13z" fill="#689953" stroke="#325744" stroke-width="1.2"/><path d="M27 60h31" stroke="#bfd98a" stroke-width="1.6"/><path d="M72 56v13m-3-13h6m-6 13h6" stroke="#51694e"/></svg><strong>高さ1</strong><small>緑だけ</small></div>
<div class="ha-column" data-target="true"><svg viewBox="0 0 85 85" aria-hidden="true"><path d="M9 72h67" stroke="#8b805c" stroke-width="1.5"/><path d="M21 69v-13h43v13z" fill="#9a7356" stroke="#6b4939" stroke-width="1.2"/><path d="M25 60h35" stroke="#c59970" stroke-width="1.6"/><path d="M21 56V43h43v13z" fill="#689953" stroke="#325744" stroke-width="1.2"/><path d="M27 47h31" stroke="#c2d78b" stroke-width="1.6"/><path d="M72 43v26m-3-26h6m-6 26h6" stroke="#446d4a"/></svg><strong>高さ2</strong><small>茶1＋緑1</small></div>
<div class="ha-column"><svg viewBox="0 0 85 85" aria-hidden="true"><path d="M9 72h67" stroke="#8b805c" stroke-width="1.5"/><path d="M21 69V43h43v26z" fill="#9a7356" stroke="#6b4939" stroke-width="1.2"/><path d="M21 56h43" stroke="#674b36"/><path d="M25 47h35m-35 13h35" stroke="#c59970" stroke-width="1.6"/><path d="M21 43V30h43v13z" fill="#689953" stroke="#325744" stroke-width="1.2"/><path d="M27 34h31" stroke="#bfd98a" stroke-width="1.6"/><path d="M72 30v39m-3-39h6m-6 39h6" stroke="#51694e"/></svg><strong>高さ3</strong><small>茶2＋緑1</small></div></div>
<p>カードが高さ2の木を求めていたら、高さ1でも3でも置けません。ここは条件の一部を取り出した図です。実際は木の高さに加えて、周囲のマスの並びや駒を置く場所も確かめます。</p>
</figure>
<p>灰の山岳は灰を最大3個、赤を頂く建物は赤・茶・灰のどれか1個を下に。樹木は茶を2個まで重ねて幹にでき、緑を載せたらそれ以上は積みません。青い水域と黄色い平野は重ねません。積み方は公式ルール4・12ページの図も参照してください。</p>
</section>
<section id="ha-settle"><h2>地形がそろったら、指定された場所に動物を迎える</h2>
<p>カードのパターンは回転できますが、反転して初めて一致する配置は基本セットでは使えません。高さ指定のある樹木・山岳はぴったりに。条件を満たし、指定マスのいちばん上に対象のトークンがあって動物駒がなければ、カードのいちばん下の駒をそのマスへ動かします。</p>
<p class="ha-soilnote">同じ地形は、別の生息地の一部としても使えます。ただし、同じマスに動物駒を2個は置けません。いったん置いた動物駒は、後で周囲の地形が変わっても取り除きません。</p>
<p>最後の駒を置いた動物カードは、個人ボードの横に移します。以後、それは未完了4枚の制限に数えません。</p>
</section>
<section id="ha-score"><h2>動物と景色の両方で点を数える</h2>
<p>中央の補充に必要なトークンが切れるか、だれかの手番終了時に空きマスが2つ以下なら最終ラウンドです。必要な分を続け、全員が同じ手番数で終了。最も得点の多い人の勝ちです。同点は置いた動物駒の多さ、それも同じなら同時に勝ちます。</p>
<ul class="ha-scores"><li><strong>景観</strong>：樹木・山岳は高さ、平野は黄色2個以上でつながったまとまりごとに数えます。孤立した山岳は0点です。A面では一番長い河川だけ。B面では河川の長さではなく、青で分かれた島を数えます。建物の周囲の色も得点になります。</li><li><strong>動物</strong>：カードを取り切らなくても、置いた分までの点が入ります。駒を一つも置かなかったカードは0点です。</li></ul>
<h3>1人なら、選ばなかった地形も残らない</h3>
<p>中央ボードはソロ面を使い、動物カードは3枚。手番後、選ばなかった6個は袋ではなく箱へ戻し、3つの枠を各3個で補充します。その手番で動物カードを取っていなければ、並んでいる1枚を交換できます。採点の太陽については、日本語版ルール11ページを参照してください。</p>
<p class="ha-soilnote">自然の精霊を使う場合、ホビージャパンの正誤表では<strong>「コウノトリ」は6点</strong>です。初回は精霊なしの基本ルールだけで遊べます。</p>
<div class="ha-sources"><a href="{JP}">ホビージャパン：日本語版仕様と正誤</a><a href="{RULES}">Libellud：公式日本語ルールPDF</a><a href="{FAQ}">版元FAQ：河川などの数え方</a><a href="{u('games/harmonies/')}">作品情報に戻る</a></div>
</section></div></article>""",
        PATH,
    )
