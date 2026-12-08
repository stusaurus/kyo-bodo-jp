"""日本語版。公式素材に依存しない静的な説明図。"""
PATH = "guides/rules/the-crew-deep-sea/"
JP = "https://gp-inc.biz/items/thecrew_deepseamission/"
MANUAL = "https://cdn.shopify.com/s/files/1/0104/6331/3977/files/691869_Crew_Deep_20Sea_Manual.pdf?v=1780594072"
SONAR = ((1, "上", "その色で一番大きい"), (2, "中央", "その色はこの一枚だけ"), (3, "下", "その色で一番小さい"))
DIVE = (("A", "緑", 2), ("B", "緑", 4), ("C", "緑", 1), ("D", "青", 9))
DIVERT = (("A", "緑", 2), ("B", "緑", 4), ("C", "緑", 7), ("D", "青", 9))


def illustrative_winner(sequence):
    """説明用の、すでに合法と分かっている出札を一巡だけ判定。ゲームUIではない。"""
    first = sequence[0][1]
    submarines = [r for r in sequence if r[1] == "潜水艦"]
    return max(submarines or [r for r in sequence if r[1] == first], key=lambda r: r[2])[0]


def _stages(values):
    win = illustrative_winner(values)
    return "".join(
        f'<li class="cd-suit-{"green" if suit == "緑" else "blue"}{" cd-winner" if seat == win else ""}">'
        f'<b>{seat}席</b><span>{suit}の<strong>{number}</strong></span>'
        + ('<em>この一巡を取る</em>' if seat == win else '') + '</li>'
        for seat, suit, number in values
    )


def render_crew_deep_sea_rules(shell, u, asset):
    return shell(
        "ザ・クルー 深海に眠る遺跡の遊び方｜勝つ一巡を仲間に渡す",
        "ジーピーの完全日本語版は2〜5人（通常は3〜5人、2人は特別ルール）、約20分、10歳以上。色に従う一巡と通信の読み方を、四人の説明図で紹介。",
        f"""
<style>
.cd-dive{{max-width:64rem;margin-inline:auto;color:#20393e;background:#f3f6ef;border:1px solid #abbbab}}
.cd-mast{{position:relative;background:#081822;color:#eaf2db;overflow:hidden;border-bottom:5px solid #ae9364}}
.cd-cover{{display:block;width:100%;height:auto;aspect-ratio:1000/550;object-fit:cover}}
.cd-title{{position:absolute;z-index:1;inset:0 auto 0 0;width:54%;padding:clamp(1rem,4vw,3rem) clamp(1rem,4vw,3rem);background:linear-gradient(90deg,#081822 37%,#081822ed 65%,transparent);display:flex;flex-direction:column;justify-content:center}}
.cd-title p{{line-height:1.6;margin:.5rem 0}}.cd-title .cd-brief{{font-size:clamp(.85rem,1.8vw,1.15rem);color:#cbe0d2}}
.cd-title .cd-log{{letter-spacing:.18em;color:#edcf94;font-weight:750;font-size:.8rem;border-bottom:1px solid #8e956f;display:inline-block;align-self:flex-start;padding-bottom:.35em}}
.cd-title h1{{font-size:clamp(1.78rem,4vw,3.1rem);line-height:1.15;letter-spacing:.015em;margin:.5em 0 .36em;color:#f6f3db}}
.cd-title h1 span{{display:block}}.cd-title h1 small{{font-size:.59em;color:#d9ded1}}
.cd-title .cd-edition{{color:#f5dba0;font-weight:700;font-size:clamp(.81rem,1.45vw,1rem)}}
.cd-title .cd-edition span{{white-space:nowrap}}
.cd-waypoints{{display:flex;flex-wrap:wrap;gap:0 .95rem;background:#dbe7dc;padding:0 clamp(.8rem,4vw,2.6rem);border-bottom:1px solid #b7cdbd}}
.cd-dive a{{color:#255260;text-underline-offset:.19em}}.cd-dive a:focus-visible{{outline:3px solid #8c5625;outline-offset:3px}}
.cd-dive .cd-waypoints a,.cd-dive .cd-sources a{{display:inline-flex;min-height:44px;align-items:center}}
.cd-deck{{padding:clamp(.8rem,4vw,2.8rem);max-width:55rem;margin:auto}}
.cd-deck section{{scroll-margin-top:7rem}}.cd-deck h2{{font-size:clamp(1.35rem,3.6vw,2.15rem);line-height:1.32;margin:.35em 0 .6em;color:#18383e}}
.cd-deck p,.cd-deck li{{line-height:1.72}}
.cd-decision{{margin:1.15rem 0 1.55rem;border:1px solid #8daba1;background:#e0ede4}}
.cd-ticket{{background:#12343e;color:#e7f4e5;padding:.65rem .85rem;font-weight:700}}
.cd-branch{{padding:clamp(.65rem,2vw,1.1rem);border-top:1px solid #8daba1}}
.cd-branch h3{{margin:0;color:#193b40;font-size:1.05rem}}
.cd-profile{{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.4rem;margin:.55rem 0;padding:0}}
.cd-profile li{{display:grid;align-content:start;grid-template-rows:auto auto 1fr;background:#f7fbf4;color:#234239;border:1px solid #86a695;border-top:5px solid #4b825c;padding:.3rem .45rem;font-size:.86rem}}
.cd-profile li.cd-suit-blue{{color:#123e5b;border-top-color:#4a7eab}}
.cd-profile li.cd-winner{{background:#fff2cb;border-color:#9a782e;border-top-color:#9a782e}}
.cd-profile li strong{{font-size:1.15rem;margin-left:.1em}}
.cd-profile li em{{font-style:normal;font-weight:750;font-size:.78rem}}
.cd-divider{{border-top:1px solid #a7b8ae;margin-top:1.65rem;padding-top:.7rem}}
.cd-sonar{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.55rem;margin:.8rem 0;padding:0;list-style:none}}
.cd-sonar li{{display:grid;grid-template-columns:2.7rem 1fr;align-items:center;min-height:4rem;gap:.55rem;background:#e3efe6;border:1px solid #a0baaa;padding:.55rem;font-size:.91rem}}
.cd-sonar li b{{display:grid;place-items:center;width:2.4rem;height:2.4rem;border-radius:50%;border:1px solid #5c8470;background:#204b49;color:#e7f1d9}}
.cd-sources{{display:flex;flex-wrap:wrap;gap:0 .85rem;border-top:1px solid #8daba1;margin-top:1.35rem}}
@media(max-width:700px){{.cd-title{{position:relative;width:auto;padding:1rem .9rem .45rem;background:none}}.cd-title h1{{font-size:clamp(1.54rem,6vw,2.05rem);overflow-wrap:anywhere}}.cd-cover{{object-fit:contain}}.cd-profile{{grid-template-columns:repeat(2,minmax(0,1fr))}}.cd-sonar{{grid-template-columns:1fr}}.cd-sonar li{{min-height:3rem}}}}
</style>
<article class="cd-dive">
<header class="cd-mast"><div class="cd-title"><p class="cd-log">航海記録 / 深度01</p><h1><span>ザ・クルー</span><span>深海に眠る遺跡</span><small>の遊び方</small></h1><p class="cd-brief">自分が勝てる一巡を、勝つべき仲間へ渡す。沈黙の中で、一枚だけの通信が手がかりになります。</p><p class="cd-edition">完全日本語版・<span>2〜5人（2人は特別ルール）</span>・<span>約20分・10歳以上</span></p></div>
<img class="cd-cover" src="{asset('rules/crew-deep-sea-pressure-station.svg')}" width="1000" height="550" decoding="async" alt="潜水艇の窓から深海の遺跡を眺めるオリジナルの挿絵。実物のカードや商品画像ではありません。"></header>
<nav class="cd-waypoints" aria-label="遊び方の目次"><a href="#cd-pass">一巡の取り方</a><a href="#cd-sonar">通信の意味</a><a href="#cd-prep">準備とクリア</a></nav>
<div class="cd-deck">
<section id="cd-pass"><h2>勝てるときに、勝たない</h2>
<p>順番に一枚ずつ出す一巡を「トリック」と呼びます。先頭と同じ色が手札にあれば、その色の中から出します。先頭の色で数字がいちばん大きい人が、原則として場の札を全部取ります。<strong>勝った人が次の先頭</strong>です。</p>
<figure class="cd-decision"><figcaption class="cd-ticket">四人の説明図：この例の目標は「B席が緑の2を取る」</figcaption>
<div class="cd-branch"><h3>成功：C席が小さい札を出して譲る</h3><ol class="cd-profile" aria-label="成功する四席の出札">{_stages(DIVE)}</ol><p>緑を持たないD席は青の9を出せますが、今回は緑で始まりました。B席の緑の4が勝ち、緑の2もB席に渡ります。</p></div>
<div class="cd-branch"><h3>失敗：C席が一巡を取ってしまう</h3><ol class="cd-profile" aria-label="失敗する四席の出札">{_stages(DIVERT)}</ol><p>C席にも緑の1と7の両方があります。7を出すのも正しい手ですが、この目標では緑の2がC席に渡った時点で、達成できなくなります。</p></div></figure>
<p><strong>潜水艦は切り札。</strong>先頭の色を持っていなければ、別の色のほか潜水艦も出せます。潜水艦が出た一巡は数字の大きい潜水艦が勝ちます。潜水艦から始まれば、持っている人は潜水艦を出します。</p>
</section>
<section id="cd-sonar" class="cd-divider"><h2>伝えられるのは、一枚と三つの置き所</h2>
<p>通常は1人につき一度、ミッション中の一巡が始まる前に、手札から色札1枚を表にして通信できます。通信した札も手札の一部です。自由に手札の内容を話したり、潜水艦で通信したりはできません。</p>
<ul class="cd-sonar" aria-label="通信の位置が示す意味">{"".join(f'<li><b>{pos}</b><span>{meaning}</span></li>' for _,pos,meaning in SONAR)}</ul>
<p>上の図でB席の緑が4だけなら、中央の印は「B席にはほかの緑がない」と伝えます。緑の2を渡せるタイミングが見えてきます。一巡の途中や、通信条件が変わるミッションでは、ログブックの指示に従ってください。</p></section>
<section id="cd-prep" class="cd-divider"><h2>航海日誌を開き、全員の任務をそろえる</h2>
<ol><li>ログブックからミッションを選びます。通常の3〜5人はプレイ用の札を40枚すべて配り、潜水艦の4を持つ人を司令官にします。</li><li>指定の難度があるときは、その人数の欄を使ってタスク難度を足し、指定値に合わせます。ログブックに従ってタスクを割り振ります。</li><li>司令官が最初の札を出します。誰かの条件が達成不能になれば全員で失敗。全員の条件を満たせば全員で成功です。札の獲得だけでなく、取る回数や順番などが問われる任務もあります。</li></ol>
<p>2人では通常手順をそのまま使わず、もう一つの手札を使う公式バリエーションを参照。第9惑星の探索やファミリー版とは別の作品です。20分は版元の目安で、全ミッションを一度に終える時間ではありません。国内版のJANは4543471003461です。</p>
<div class="cd-sources"><a href="{JP}">ジーピー：完全日本語版の商品情報</a><a href="{MANUAL}#page=3">公式ルールの基本（英語PDF）</a><a href="{MANUAL}#page=21">公式の2人ルール（英語PDF）</a><a href="{u('games/the-crew-deep-sea/')}">作品情報に戻る</a></div></section>
</div></article>""",
        PATH,
    )
