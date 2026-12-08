"""Original editorial art and worked example for the 2025 Japanese edition."""
PATH = "guides/rules/just-one/"
JP = "https://arclightgames.jp/product/707sjh/"
RULE = "https://cdn.svc.asmodee.net/production-rprod/storage/games/justone/NEW/rules/jo-ja02-rules-mkt-1794562008wImxG.pdf"

def render_just_one_rules(shell, u, asset):
    return shell("ジャスト・ワンの遊び方｜ふたつの「星」が消える",
        "2025年日本語版。重複ヒントが消える例、3〜4人用ルール、正解・パス・誤答の扱いを図解。",f"""
<style>
.jo-page{{max-width:62rem;margin:auto;background:#f6f0e9;color:#281b39;border:1px solid #baa7bd}}
.jo-desk{{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,6fr);align-items:center;background:#2e223e;color:#fdf1de;padding:clamp(.85rem,4vw,2.65rem);gap:.8rem}}
.jo-desk h1{{font-size:clamp(1.4rem,3.8vw,2.8rem);line-height:1.13;color:#fff4e5;margin:.25em 0 .45em}}.jo-desk h1 span{{display:block;font-size:.73em;margin-top:.28em}}
.jo-desk img{{width:100%;height:auto;display:block;aspect-ratio:2/1}}.jo-kicker{{font-size:.73rem;letter-spacing:.12em;font-weight:800}}.jo-desk .jo-kicker{{color:#f4bfa9}}
.jo-page a{{color:#603968;text-underline-offset:.2em}}.jo-page a:focus-visible{{outline:3px solid #a13e54;outline-offset:2px}}
.jo-nav,.jo-sources{{display:flex;gap:0 1.15rem;flex-wrap:wrap;padding:0 clamp(.85rem,4vw,2.1rem);border-bottom:1px solid #cbbccc}}
.jo-nav a,.jo-sources a{{display:inline-flex;align-items:center;min-height:44px;font-weight:720}}.jo-nav a:nth-child(3){{display:inline-flex}}
.jo-copy{{padding:clamp(.85rem,4vw,2.35rem)}}.jo-copy section{{scroll-margin-top:7rem}}.jo-copy h2{{font-size:clamp(1.16rem,3.4vw,1.9rem);line-height:1.38;margin:.2rem 0 .65rem}}.jo-page p{{line-height:1.62}}
.jo-steps{{padding:0!important;margin:1rem 0!important;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.65rem;counter-reset:jo;list-style:none!important}}
.jo-steps li{{counter-increment:jo;border-top:2px solid #907697;border-bottom:1px solid #d2c4d2;padding:.56rem;line-height:1.6}}.jo-steps li::before{{content:"0" counter(jo);display:block;color:#795275;font-size:.75rem;font-weight:780}}
.jo-steps strong{{display:block}}.jo-compare{{display:grid;grid-template-columns:1fr auto 1fr;gap:.55rem;align-items:center;margin:.8rem 0;padding:clamp(.65rem,3vw,1.1rem);background:#eee4ec;border:1px solid #b8a0bb;line-height:1.55}}
.jo-compare dl{{margin:0}}.jo-compare dt{{font-size:.8rem;font-weight:780;margin-bottom:.25rem}}.jo-compare dd{{margin:0;font-size:clamp(.9rem,3vw,1.25rem);font-weight:750}}.jo-compare del{{color:#87364c;text-decoration-thickness:.15em}}.jo-compare .keep{{color:#2e5656}}
.jo-score{{width:100%;border-collapse:collapse;margin:.6rem 0;table-layout:fixed;background:#fff9f2;line-height:1.46}}.jo-score th,.jo-score td{{padding:.5rem;border-bottom:1px solid #cbbccc;text-align:left;vertical-align:middle}}
.jo-score th:first-child{{width:28%}}.jo-score thead{{background:#403151;color:#fff6e5}}.jo-sources{{padding:0;border-bottom:none;border-top:1px solid #cbbccc}}
@media(max-width:660px){{.jo-desk{{grid-template-columns:1fr;gap:.5rem}}.jo-desk img{{max-height:13rem;object-fit:contain}}.jo-steps{{grid-template-columns:1fr;gap:.18rem}}}}
@media(max-width:365px){{.jo-compare{{grid-template-columns:1fr;gap:.4rem}}.jo-compare b{{display:none}}}}
</style>
<article class="jo-page">
<header class="jo-desk"><div><p class="jo-kicker">連想の校正室</p><h1>ジャスト・ワン<span>の遊び方</span></h1><p>言いやすいヒントほど、仲間も書いているかもしれない。</p><p>2025年日本語版<br>3〜7人・20分・8歳以上</p></div>
<img class="jo-desk-art" src="{asset('rules/just-one-proofing-desk.svg')}" width="960" height="480" decoding="async" alt="薄明かりの校正机。重なった二つの筆跡に赤い取り消し線が入り、別の筆跡が残る。実物のカードや商品画像ではありません。"></header>
<nav class="jo-nav" aria-label="遊び方の目次"><a href="#jo-turn">準備と手順</a><a href="#jo-cut">消えるヒントの例</a><a href="#jo-score">得点と出典</a></nav>
<div class="jo-copy"><section id="jo-turn"><h2>13枚の山札から、みんなで正解を集める</h2><p>カードを混ぜ、無作為に13枚で山札にします。最初の回答者を決め、イーゼルを配ります。</p>
<ol class="jo-steps"><li><strong>お題を選ぶ</strong>回答者はカードを自分だけ見ずに立て、1〜5の番号を指定します。</li><li><strong>ヒントを書く</strong>ほかの人は相談せず、イーゼルごとに一語をこっそり書きます。</li><li><strong>見せる前に比べる</strong>回答者は目を閉じ、ほかの人がヒントを照合します。同じものと無効なものを伏せてから、残りだけを見せます。</li></ol>
<p><strong>2025年日本語版の3〜4人用：</strong>回答者以外はイーゼルを2つ使い、それぞれに一語ずつ書きます。5〜7人では、ヒントを書く人は1つです。</p></section>
<section id="jo-cut"><p class="jo-kicker">5人で遊ぶときの架空の例</p><h2>「星」が二つなら、両方消える</h2><p>お題は「望遠鏡」。回答者以外の4人のうち、2人が「星」を選びました。</p>
<div class="jo-compare"><dl><dt>回答者が目を閉じている間</dt><dd><del>星</del>・<del>星</del>・月・天文台</dd></dl><b aria-hidden="true">→</b><dl class="keep"><dt>回答者に見せる</dt><dd>月・天文台</dd></dl></div>
<p>同じヒントを一つだけ残すことはありません。表記違いの同じ語や同義語も消えます。お題そのものの外国語訳や、お題と同音の別の語は無効です。すべて消えたら回答せず、そのお題カードだけを箱に戻します。</p></section>
<section id="jo-score"><h2>答えるのは一度。わからなければパスもできる</h2>
<table class="jo-score" aria-label="回答ごとのカードの行き先"><thead><tr><th scope="col">結果</th><th scope="col">カードの行き先</th></tr></thead><tbody>
<tr><th scope="row">正解</th><td>お題のカードを成功の山へ。終わりに1点になる。</td></tr><tr><th scope="row">パス</th><td>お題のカード1枚だけを箱へ。</td></tr><tr><th scope="row">誤答</th><td>お題に加えて、山札の上からもう1枚を箱へ。山札が空なら、可能なときは成功の山から1枚を箱へ。</td></tr>
</tbody></table><p>次は左隣の人が回答者です。山札が空になったら終了し、成功の山の枚数が全員の得点です。満点は13点です。</p>
<div class="jo-sources"><a href="{JP}">アークライト 2025年日本語版</a><a href="{RULE}">出版社公式・日本語ルール（PDF）</a><a href="{u('games/just-one/')}">作品情報に戻る</a></div></section></div></article>""",PATH)
