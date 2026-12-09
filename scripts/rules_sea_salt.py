"""Static rules editorial based on the 2023 Japanese base edition, no trial."""
PATH = "guides/rules/sea-salt-paper/"
JP = "https://hobbyjapan.games/sea_solt_and_paper/"
RULE = "https://studiobombyx.com/assets/SSAP_rulebook_EN-3.pdf"


def render_sea_salt_rules(shell,u,asset):
    return shell("シーソルト＆ペーパーの遊び方｜8点で止める？",
    "2023年日本語版の基本ルール。ペアの効果、7点からの終了宣言、ストップとラストチャンスの得点の差を図解。", f'''
<style>
.ss-chart{{--paper:#f7f0df;--ink:#173b46;--sea:#224955;--warm:#763e2d;max-width:65rem;margin:auto;background:var(--paper);color:var(--ink);border:1px solid #a6a58b}}
.ss-sky{{display:grid;grid-template-columns:1fr 1.2fr;background:#183442;color:#fdefd2;align-items:center;border-bottom:4px double #aa8868}}
.ss-sky div{{padding:clamp(.95rem,4vw,2.7rem)}}.ss-sky h1{{color:#fff2d6;font-size:clamp(1.45rem,3.8vw,2.72rem);line-height:1.18;letter-spacing:-.035em;margin:.4rem 0 .65rem}}
.ss-sky h1 span{{display:block;font-size:.79em;margin-top:.25em}}.ss-sky img{{width:100%;height:auto;display:block;aspect-ratio:48/25}}.ss-sky p{{line-height:1.62;margin:.42rem 0}}
.ss-kicker{{letter-spacing:.13em;font-size:.76rem;font-weight:780;color:var(--warm)}}.ss-sky .ss-kicker{{color:#f7bb83}}
.ss-chart a{{color:#225763;text-underline-offset:.2em}}.ss-chart a:focus-visible{{outline:3px solid #883f2d;outline-offset:2px}}
.ss-nav,.ss-links{{display:flex;flex-wrap:wrap;gap:0 1.1rem;padding:0 clamp(.9rem,4vw,2.2rem);border-bottom:1px solid #cdc0a7}}
.ss-nav a,.ss-links a{{display:inline-flex;min-height:44px;align-items:center;font-weight:720}}
.ss-nav a:nth-child(3){{display:inline-flex}}
.ss-sheet{{padding:clamp(.82rem,4vw,2.5rem)}}.ss-sheet section{{scroll-margin-top:6rem}}
.ss-sheet h2{{font-size:clamp(1.13rem,3vw,1.77rem);line-height:1.36;margin:.2rem 0 .6rem}}.ss-sheet h3{{font-size:1rem;line-height:1.4;margin:.1rem 0 .45rem}}
.ss-sheet p{{line-height:1.65;margin:.45rem 0 .65rem}}.ss-picks{{display:grid;grid-template-columns:1fr 1fr;gap:.7rem}}
.ss-picks div{{padding:.65rem .8rem;background:#eee5ce;border-top:3px solid #ab7a53}}
.ss-fork{{margin:1.1rem 0;padding:clamp(.72rem,3.2vw,1.35rem);background:#e3eae2;border-left:4px solid #4d7780}}
.ss-fork .ss-legend{{display:flex;gap:.45rem 1rem;flex-wrap:wrap;font-size:.86rem}}
.ss-plot{{margin:.65rem 0;border-collapse:collapse;width:100%;table-layout:fixed;background:#faf8ed;font-size:.93rem}}
.ss-plot th,.ss-plot td{{padding:.55rem .41rem;border-bottom:1px solid #bbc3b0;text-align:center;overflow-wrap:anywhere;vertical-align:middle}}
.ss-plot th:first-child{{width:49%;text-align:left}}.ss-plot thead{{color:#fff0d3;background:#284753}}
.ss-plot tbody th{{font-weight:720;color:#283f40}}.ss-plot td strong{{font-size:1.22em;display:block}}.ss-plot small{{display:block;font-size:.81em;line-height:1.4}}
.ss-links{{padding:0;border:0;border-top:1px solid #cdbd9e}}
@media(max-width:650px){{.ss-sky{{grid-template-columns:1fr}}.ss-sky img{{object-fit:cover;max-height:13rem}}}}
@media(max-width:375px){{.ss-picks{{grid-template-columns:1fr}}.ss-plot{{font-size:.83rem}}}}
</style>
<article class="ss-chart" aria-labelledby="ss-title">
<header class="ss-sky"><div><p class="ss-kicker">潮位図 / 一手ぶん、潮が変わる</p><h1 id="ss-title">シーソルト＆ペーパー<span>の遊び方</span></h1>
<p>いま勝っていそうな8点。ここで止めるか、相手にもう一手を渡すか。</p><p>2023年日本語版・基本ゲーム<br>2〜4人・約30分・8歳以上</p></div>
<img class="ss-tide-art" src="{asset('rules/sea-salt-tidal-evening.svg')}" width="960" height="500" decoding="async" alt="夕暮れの入り江と、海岸で潮の高さを測る棒。実物のカードや商品画像ではありません。"></header>
<nav class="ss-nav" aria-label="遊び方の目次"><a href="#ss-turn">準備と手番</a><a href="#ss-tide">8点の得点例</a><a href="#ss-end">勝敗と出典</a></nav>
<div class="ss-sheet"><section id="ss-turn"><p class="ss-kicker">01 / まだ見せないか、わかって取るか</p><h2>カードを1枚手札に加えてから、ペアを出すか選ぶ</h2><p>山札を作り、上の2枚を1枚ずつ表にして、二つの捨て札の山を始めます。手番では次のどちらかで手札を加えます。</p>
<div class="ss-picks"><div><h3>山札から選ぶ</h3><p>上の2枚を見て1枚を残し、もう1枚は表向きに捨てます。空の捨て札置き場があれば、そちらへ。</p></div>
<div><h3>捨て札から選ぶ</h3><p>どちらか一方の捨て札の山から、いちばん上の1枚だけを取ります。ふだんは山をめくって探せません。</p></div></div>
<p>たとえばカニのペアを表にして出すと、捨て札の山一つからカードを選んで手札に加えられます。ペアの点は手札に残していても数えますが、効果は出したときだけです。</p>
</section>
<section class="ss-fork" id="ss-tide"><p class="ss-kicker">02 / 7点から選べる終わり方</p><h2>同じ8点でも、もらえる点は8・11・3に分かれる</h2>
<p>自分の手札と自分の前に出したカードを足して7点以上なら、手札を見せて「ストップ」か「ラストチャンス」を宣言できます。待つこともできます。</p>
<p>下は2人戦の仮の数字です。あなたの通常点は8、相手は宣言時点で6。最多色の枚数は、あなたが3枚、相手が最後の手番後も2枚とします。</p>
<table class="ss-plot" aria-label="宣言ごとのラウンド得点"><thead><tr><th scope="col">選び方と結果</th><th scope="col">あなた</th><th scope="col">相手</th></tr></thead>
<tbody><tr><th scope="row">ストップ<br><small>すぐに全員が通常点</small></th><td><strong>8点</strong><small>通常点</small></td><td><strong>6点</strong><small>通常点</small></td></tr>
<tr><th scope="row">ラストチャンス<br><small>相手が8点。同点なら賭けに勝つ</small></th><td><strong>11点</strong><small>8＋色3</small></td><td><strong>2点</strong><small>色だけ</small></td></tr>
<tr><th scope="row">ラストチャンス<br><small>相手が9点。超えられたら賭けに負ける</small></th><td><strong>3点</strong><small>色だけ</small></td><td><strong>9点</strong><small>通常点</small></td></tr></tbody></table>
<p>ラストチャンスでは他の全員が最後の1手番を取り、手札を公開して比べます。賭けの勝敗は<strong>色ボーナスを足す前の通常点</strong>で判定し、追加の色ボーナスは各自のいちばん多い一色の枚数です。ひとりにでも上回られれば宣言者は負け、ほかの人は全員が通常点を得ます。</p>
</section>
<section id="ss-end"><p class="ss-kicker">03 / ゲームの決着</p><h2>人数に応じた合計点。人魚4枚ならその場で勝つ</h2>
<p>合計が2人なら40点、3人なら35点、4人なら30点以上に誰かが達したら終了。合計点の首位が勝ち、同点なら最後のラウンドで得た点を比べます。人魚4枚を自分の前に出せば点数に関係なく即勝利です。手番の終わりに山札が空になった特殊ケースは、そのラウンドを得点せず終えます。</p>
<div class="ss-links"><a href="{JP}">ホビージャパン日本語版</a><a href="{RULE}">Bombyx公式ルール（英語PDF）</a><a href="{u('games/sea-salt-paper/')}">作品情報に戻る</a></div>
</section></div></article>''',PATH)
