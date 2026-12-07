"""Dixit 2021 refresh: an original theatre programme, not product art."""
PATH = "guides/rules/dixit/"
JP = "https://hobbyjapan.games/dixit/"
RULES = "https://cdn.svc.asmodee.net/production-libelludv2/uploads/2026/08/DIXIT_REFRESH_RULES_US-UK-AU_BD.pdf"


def example_points(voters, found, decoy_votes):
    last = len(voters)
    hit = set(found)
    assert hit <= set(voters)
    balanced = 0 < len(hit) < last
    return (3 if balanced else 0, *( (3 if p in hit else 0) + decoy_votes.get(p, 0)
            if balanced else 2 + decoy_votes.get(p, 0) for p in voters ))


def render_dixit_rules(shell,u,asset):
    a,b,c,d=example_points(("B","C","D"),("B",),{"B":2})
    return shell("ディクシットの遊び方｜ヒントと投票、3人用の違い",
    "2021年日本語版ディクシットの準備・絵のヒント・投票と得点、3人だけの手順を、独自の劇場図解付きで紹介。", f'''
<style>
.dx-theatre{{--vellum:#faf1de;--ink:#26243b;--plum:#382f50;--line:#c6ad98;max-width:68rem;margin:auto;border-radius:18px;overflow:hidden;background:var(--vellum);color:var(--ink);border:1px solid #cab6a1}}
.dx-stage{{background:#1f253d;position:relative;text-align:center;color:#fff3d9}}
.dx-hero{{display:block;width:100%;height:auto;aspect-ratio:1120/420}}
.dx-heading{{position:relative;margin:-.1rem auto 0;padding:.82rem clamp(.85rem,4vw,2.8rem) 1.3rem;background:#222439}}
.dx-heading a{{color:#f4c894}}
.dx-heading h1{{margin:.28rem 0 .48rem;color:#fff2d3;font-size:clamp(1.63rem,6.4vw,3.5rem);line-height:1.18;letter-spacing:-.052em}}
.dx-heading p{{margin:.34rem 0;line-height:1.65}}
.dx-program{{font-size:.8rem;color:#f1c7a1;letter-spacing:.08em;font-weight:750}}
.dx-cast{{font-size:.87rem;color:#ffdda6}}
.dx-nav{{display:flex;justify-content:center;flex-wrap:wrap;column-gap:clamp(.6rem,4vw,2.4rem);background:#eee0cd;border-bottom:1px solid var(--line);padding:.15rem .65rem}}
.dx-nav a:nth-child(3){{display:inline-flex}}
.dx-nav a,.dx-src a{{display:inline-flex;align-items:center;min-height:44px;font-weight:720;color:#473250;text-underline-offset:.23em}}
.dx-theatre a:focus-visible{{outline:3px solid #995a3d;outline-offset:3px}}
.dx-acts{{max-width:58rem;margin:auto;padding:clamp(1rem,4vw,3rem);display:grid;gap:1.7rem}}
.dx-acts section,.dx-acts footer{{border-top:1px solid var(--line);padding-top:.75rem;scroll-margin-top:104px}}
.dx-acts h2{{font-size:clamp(1.25rem,4.5vw,1.85rem);letter-spacing:-.022em;color:#382a49;line-height:1.35;margin:.24rem 0 .55rem}}
.dx-acts p{{line-height:1.72;margin:.4rem 0}}
.dx-tag{{color:#724931;font-size:.77rem;font-weight:800;letter-spacing:.09em}}
.dx-steps{{padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.7rem}}
.dx-steps li{{background:#f2e2cb;padding:.7rem .75rem;border-top:4px solid #84555b;line-height:1.64;min-width:0}}
.dx-score{{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,5fr);gap:1rem;background:#f0e1ce;padding:.85rem;border-radius:11px;align-items:center}}
.dx-plot{{width:100%;height:auto;display:block;max-width:29rem;margin:auto}}
.dx-note{{background:#f0dfcc;padding:.6rem .7rem;border-left:4px solid #925f4a}}
.dx-src{{display:flex;flex-wrap:wrap;gap:.1rem 1rem}}
@media(max-width:650px){{.dx-score,.dx-steps{{grid-template-columns:1fr}}.dx-nav a{{font-size:.9rem}}}}
</style>
<article class="dx-theatre" aria-labelledby="dx-title">
<header class="dx-stage">
<img class="dx-hero" src="{asset('rules/dixit-thread-of-night.webp')}" width="1120" height="420" decoding="async" alt="星空の下で一本の糸が月と小さな灯台を結ぶ、独自の切り絵。製品やカードの絵ではありません。">
<div class="dx-heading"><p class="dx-program">夜のことば劇場 ／ PLAY GUIDE</p><h1 id="dx-title">ディクシットの遊び方</h1><p>一人には伝わってほしい。でも全員に伝わりすぎると、語り手は0点。</p><p class="dx-cast">2021年日本語版 / 3〜8人 / 約30分 / 8歳以上</p><a href="{u('games/dixit/')}">ディクシットの作品情報</a></div>
</header>
<nav class="dx-nav" aria-label="遊び方の目次"><a href="#dx-setup">準備</a><a href="#dx-turn">進め方</a><a href="#dx-score">得点の例</a><a href="#dx-three">3人のとき</a><a href="#dx-end">勝敗</a></nav>
<div class="dx-acts">
<section id="dx-setup"><p class="dx-tag">幕が開く前</p><h2>手札は6枚。3人なら7枚</h2><p>色を選び、その色のコマを得点ボードのスタートへ。投票ダイヤルを手元に置きます。絵の札を混ぜて手札を配り、残りは山札に。最初にヒントを思いついた人が最初の語り手です。</p></section>
<section id="dx-turn"><p class="dx-tag">第一幕 / 一つの言葉</p><h2>絵を伏せてヒントを出し、似た絵を混ぜる</h2>
<ol class="dx-steps"><li><strong>語り手：</strong>手札1枚を見せずに選び、連想した言葉や短い文を言います。</li><li><strong>ほかの人：</strong>ヒントに合いそうな絵を1枚ずつ伏せて渡します。語り手は自分の絵も加えて混ぜ、番号の位置に表向きで並べます。</li><li><strong>みんなで開票：</strong>語り手以外は本人の絵だと思う番号に秘密で投票。自分が出した絵には投票できません。</li></ol>
<p>得点のあと場の絵を捨て札にし、手札を補充。語り手の左隣が次を担当します。補充に足りなければ、残った山札と捨て札を混ぜて新しい山札にします。</p></section>
<section id="dx-score"><p class="dx-tag">第二幕 / 当てる点と惑わせる点</p><h2>正解3点と、まぎらわしい絵の票は別</h2>
<div class="dx-score"><svg class="dx-plot" viewBox="0 0 310 203" role="img" aria-label="4人の例。語り手Aが3点。Bは正解3点と自分の絵への2票で5点。CとDは0点。">
<rect width="310" height="203" rx="13" fill="#25304a"/><path d="M18 42H292M18 83H292M18 124H292M18 165H292" fill="none" stroke="#636983" stroke-dasharray="4 5"/>
<g fill="#fff1d4" font-size="17" font-weight="700"><text x="17" y="31">A・語り手</text><text x="17" y="72">B・正解</text><text x="17" y="113">C・別の絵へ</text><text x="17" y="154">D・別の絵へ</text></g>
<g fill="#e5b781" font-weight="800" font-size="19" text-anchor="end"><text x="286" y="31">{a}点</text><text x="286" y="72">3＋2＝{b}点</text><text x="286" y="113">{c}点</text><text x="286" y="154">{d}点</text></g><text x="17" y="187" fill="#ead7b7" font-size="14">正解1人、Bの絵には2票</text>
</svg><div><p>「夜をつなぐ糸」。BだけがAの絵を選び、CとDはBの絵へ。Aは3点、Bは正解3点に自分の絵への2票を足して5点です。</p><p>全員正解か全員不正解なら、語り手は0点。ほかの人はそれぞれ2点。どちらの場合も、語り手以外は自分の絵に入った票1つにつき1点を加えます。</p></div></div></section>
<section id="dx-three"><p class="dx-tag">3人専用の読み替え</p><h2>7枚から2枚出す人が二人。場は5枚になる</h2><p>語り手の絵は1枚。ほかの二人は各2枚ずつまぎらわせます。投票は一人1票のままで、自分の2枚には投票できません。補充は語り手が1枚、ほかの二人が各2枚。どちらの絵に票が入っても、持ち主に得点が入ります。</p></section>
<section id="dx-end"><p class="dx-tag">閉幕</p><h2>手番の採点後、30点以上が出たら終了</h2><p>いちばん点が高い人の勝ち。同点首位なら同時に勝ちます。山札切れだけで終了にはなりません。</p></section>
<footer><p class="dx-tag">版と出典</p><p>2021年発売の日本語基本版を対象に、同世代の版元説明書で確認。『オデッセイ』や別テーマの版はこのページの対象外です。</p><div class="dx-src"><a href="{JP}">ホビージャパンの製品情報</a><a href="{RULES}">Libelludの公式ルール（英語PDF）</a><a href="{u('games/dixit/')}">作品情報へ戻る</a></div></footer>
</div></article>''',PATH)
