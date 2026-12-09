"""Standalone original reader for 2025 JP Codenames Duet; no game simulation."""
PATH = "guides/rules/codenames-duet/"
JP = "https://hobbyjapan.games/codename_duet/"
CGE = "https://www.czechgames.com/games/codenames-duet"


def render_codenames_duet_rules(shell, u, asset):
    return shell("コードネーム：デュエットの遊び方｜同じ言葉の、違う答え",
        "2025年新版日本語版のコードネーム：デュエット。2人から遊べる協力ゲームの準備、一語のヒント、同じ言葉の判定が逆になる理由を図解。", f"""
<style>
.du-record{{max-width:64rem;margin:auto;border:1px solid #91a097;background:#f3f0e3;color:#25383a}}
.du-front{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.07fr);gap:0;background:#102d31;color:#fff8df;align-items:center}}
.du-header{{padding:clamp(1.1rem,4vw,3rem)}}.du-header h1{{color:#fff8ea;font-size:clamp(1.57rem,4.0vw,3rem);line-height:1.16;margin:.6rem 0 1.1rem}}
.du-header h1 span{{display:block;font-size:.56em;margin-top:.45rem}}.du-meta{{color:#d4e7c2;font-weight:800;line-height:1.55}}
.du-kicker{{color:#f1c98a;font-size:.81rem;letter-spacing:.14em;font-weight:850}}
.du-art{{width:100%;height:100%;min-height:0;object-fit:cover;display:block}}
.du-nav{{display:flex;flex-wrap:wrap;gap:0 1.01rem;padding:0 clamp(.8rem,4vw,2.65rem);background:#cfe2d4;border-bottom:1px solid #91a097}}
.du-nav a:nth-child(n),.du-source a{{display:inline-flex;align-items:center;min-height:44px}}.du-record a{{color:#17495c;text-decoration:underline;text-underline-offset:.2em}}
.du-record a:focus-visible{{outline:3px solid #7d341e;outline-offset:3px}}.du-reading{{max-width:48rem;margin:auto;padding:clamp(.9rem,4.2vw,2.5rem)}}
.du-reading section{{scroll-margin-top:7rem}}.du-reading h2{{color:#15363c;font-size:clamp(1.22rem,3.4vw,1.87rem);line-height:1.34}}
.du-reading p,.du-reading li{{line-height:1.72}}.du-plan{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.5rem;list-style:none;padding:0}}
.du-plan li{{padding:.6rem .8rem;border-top:3px solid #567d66;background:#fbfaf2}}.du-plan strong{{display:block}}
.du-two-views{{margin:1rem 0;padding:clamp(.7rem,3vw,1.4rem);background:#dbe4d6;border:1px solid #aebaa6;border-radius:.35rem}}
.du-two-views figcaption{{color:#2f493e;margin-bottom:.6rem}}
.du-word{{font-size:1.28rem;letter-spacing:.12em;text-align:center;padding:.4rem;background:#153439;color:#fff9e5}}
.du-inspect{{display:grid;grid-template-columns:1fr 1fr;gap:.5rem;margin-top:.5rem}}
.du-inspect div{{padding:.55rem .75rem;background:#f9f7eb;border-top:4px solid #45794c}}
.du-inspect div:first-child{{border-top-color:#8a4840}}.du-inspect b{{display:block;color:#193937}}.du-inspect p{{margin:.25rem 0}}
.du-source{{display:flex;flex-wrap:wrap;gap:0 1.15rem;border-top:1px solid #bdc3ad}}
@media(max-width:660px){{.du-front{{display:flex;flex-direction:column-reverse;align-items:stretch}}.du-art{{height:auto;aspect-ratio:2/1}}.du-plan{{grid-template-columns:1fr}}}}
</style>
<article class="du-record">
<header class="du-front"><div class="du-header"><p class="du-kicker">協力任務・二通の報告書</p>
<h1>コードネーム：デュエット<span>の遊び方</span></h1>
<p>同じ言葉。同じ机。でも、相手の答えは自分の答えと違う。</p><p class="du-meta">2025年新版 日本語版<br>2人から・約15分・11歳以上</p></div>
<img class="du-art" src="{asset('rules/duet-two-windows.svg')}" width="960" height="480" decoding="async" alt="雨の街を道の向こう側と手前の二つの窓から眺める、オリジナルの挿絵。実物のカード・商品画像ではありません。"></header>
<nav class="du-nav" aria-label="遊び方の目次"><a href="#du-prep">準備と進め方</a><a href="#du-facing">向きで変わる図</a><a href="#du-finish">任務の終わり</a></nav>
<div class="du-reading"><section id="du-prep"><h2>対面に座って、片面ずつ見る</h2>
<p>相手と対戦するのではなく、同じチームで場の15語を見つけます。ワードカード25枚を5×5に並べ、キーカードはスタンドに立てて、二人が向かい合ったまま自分の面だけ見ます。遠いほうが自分の図の上です。</p>
<ol class="du-plan"><li><strong>ヒントを一語と数字で</strong>自分の面で緑の言葉をまとめて示します。数字は関連する語の数。</li><li><strong>相手が言葉を一つ選ぶ</strong>選択の判定はヒントを出した人の面。緑なら当たりで、そのまま追加で選べます。</li><li><strong>役を入れ替える</strong>一般人に当たるとそこで手番終了。暗殺者なら手番だけでなく任務が終了します。</li></ol></section>
<section id="du-facing"><h2>「灯台」が当たりになるのは、どちらが出したとき？</h2>
<figure class="du-two-views"><figcaption>仕組みを説明するための架空の一語。図はキーカード・カードの外観を再現したものではありません。</figcaption>
<div class="du-word">灯台</div>
<div class="du-inspect"><div><b>Aがヒントを出す</b><p>Aの面では暗殺者。Bが選ぶと二人とも敗北。</p></div>
<div><b>Bがヒントを出す</b><p>Bの面では味方。Aが選ぶと緑のタイルを置く。</p></div></div></figure>
<p>選んだ人の面では判定しません。「自分には危なく見えるから」と思っても、相手の出すヒントは相手の面に従います。二人はそれぞれ緑を9語ずつ知っていますが、3語は共通なので、探すのは18語ではなく15語です。</p></section>
<section id="du-finish"><h2>時間は時計ではなく、残りの手番</h2>
<p>標準は時間トークン9枚で始め、慣れるまでは11枚で遊べます。ヒントを出せる回数は限られるので、複数の言葉を一語でつなげていきます。一度のヒントで拾いきれなかった言葉を、あとから選ぶこともできます。</p>
<p>15語にすべて緑のタイルを置けば二人とも成功です。時間トークンを使い切ったときの最後の推測や、特殊なヒントの扱いは同梱の説明書で確認してください。チーム内では協力し、チーム同士で競う通常版とは別のゲームです。</p>
<div class="du-source"><a href="{JP}">ホビージャパン：新版・旧版の違いとFAQ</a><a href="{CGE}">Czech Games Edition：新版の情報</a><a href="{u('games/codenames-duet/')}">作品情報に戻る</a></div>
</section></div></article>""", PATH)
