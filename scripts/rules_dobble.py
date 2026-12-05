"""A static, original editorial guide for base Japanese Dobble, 2023 edition."""
PATH="guides/rules/dobble/"
JP_RULES="https://cdn.svc.asmodee.net/production-zygomatic/uploads/2026/08/DOBB07JA_RULES_1langue_220x275mm_JP.pdf"
HJ="https://hobbyjapan.games/dobble/"
HJ_EDITION="https://item.rakuten.co.jp/hobbyjapan/3558380111436/"

# These are abstract diagram ink marks, not cards, product samples, or publisher marks.
WAVES='<path d="M0 5q8-12 16 0t16 0M0 15q8-12 16 0t16 0M0 25q8-12 16 0t16 0" fill="none" stroke="#2859b0" stroke-width="3.5" stroke-linecap="round"/>'
MATCH=f'''<svg role="img" aria-label="色と形が同じ青い三本波だけが、左右の見本の両方にある。大きさは異なる。" viewBox="0 0 484 225" xmlns="http://www.w3.org/2000/svg">
 <defs><pattern id="db-grain" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 0h1m2 4h1" stroke="#6b5770" opacity=".17"/></pattern></defs>
 <g transform="rotate(-7 125 111)"><rect x="32" y="30" width="171" height="160" rx="3" fill="#362647" opacity=".22"/><rect x="27" y="23" width="171" height="160" rx="3" fill="#fff9e4"/><path d="M39 35h147v135H39z" fill="url(#db-grain)" stroke="#c2a88f" stroke-dasharray="2 5"/>
  <g transform="translate(57 65)"><path d="M0 22h47L29 0 17 11z" fill="#eb755d"/><path d="m8 19 21-13 10 13" fill="none" stroke="#7d392d" stroke-width="2"/></g>
  <g transform="translate(107 98) scale(1.75)">{WAVES}</g><path d="M54 137q9-15 19-4q-1 15-16 19z" fill="#b79b50"/>
 </g>
 <g transform="rotate(8 358 105)"><rect x="285" y="30" width="171" height="160" rx="3" fill="#362647" opacity=".22"/><rect x="281" y="22" width="171" height="160" rx="3" fill="#fff9e4"/><path d="M293 34h146v135H293z" fill="url(#db-grain)" stroke="#c2a88f" stroke-dasharray="2 5"/>
  <g transform="translate(311 105)">{WAVES}</g>
  <path d="M349 53q20-25 42 0l-18 22z" fill="#bb8058"/><path d="M369 126l17-18 13 8 4 19-25 7z" fill="#8d6ead"/><path d="m381 131 16-12" stroke="#4e3c69" stroke-width="2"/>
 </g>
 <path d="M165 120q65-50 146-6" fill="none" stroke="#2859b0" stroke-width="2.5" stroke-dasharray="4 5"/>
 <path d="m300 102 13 13-17 5" fill="none" stroke="#2859b0" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
 <g stroke="#fff2c1" stroke-width="2"><path d="M233 40v20m-10-10h20m-28 113v18m-9-9h18m21-28v12m-6-6h12"/></g>
</svg>'''

# Each diagram shows only the relevant markers, not all eight printed symbols.
THREE_MARKS = {
    "wave": ("青い三本波", '<path d="M2 5q4-5 8 0t8 0 M2 10q4-5 8 0t8 0 M2 15q4-5 8 0t8 0" stroke="#2454a6" stroke-width="2" fill="none" stroke-linecap="round"/>'),
    "diamond": ("赤いひし形", '<path d="M10 1 19 10 10 19 1 10Z" fill="#a24545"/><path d="M10 5 15 10 10 15 5 10Z" fill="none" stroke="#fff4e5"/>'),
    "ring": ("金色の二重輪", '<path d="M10 1a9 9 0 1 0 0 18 9 9 0 0 0 0-18Zm0 3a6 6 0 1 1 0 12 6 6 0 0 1 0-12Zm0 2a4 4 0 1 0 0 8 4 4 0 0 0 0-8Z" fill="#86601b" fill-rule="evenodd"/>'),
}
THREE_MISMATCH = (("wave", "diamond"), ("wave", "ring"), ("diamond", "ring"))
THREE_MATCH = (("wave",), ("wave",), ("wave",))


def _three_mark(key):
    name, drawing = THREE_MARKS[key]
    return f'<svg class="db-proof-mark" data-symbol="{key}" role="img" aria-label="{name}" viewBox="0 0 20 20">{drawing}</svg>'


def _three_sample(rows):
    return '<ol class="db-proof-rows" aria-label="関連する印だけを抜き出した3枚の見本">' + ''.join(
        f'<li><b>{label}</b><span>{"".join(_three_mark(key) for key in keys)}</span></li>'
        for label, keys in zip("ABC", rows)
    ) + '</ol>'


def _three_proof():
    return f"""<figure class="db-proof" aria-labelledby="db-proof-title">
<h3 id="db-proof-title">「2枚ずつ一致」と「3枚すべてで一致」は別</h3>
<div class="db-proof-pair">
<section class="db-proof-panel"><h4>不成立：組ごとに印が違う</h4>{_three_sample(THREE_MISMATCH)}
<ul class="db-proof-links"><li>AとB：青い三本波</li><li>AとC：赤いひし形</li><li>BとC：金色の二重輪</li></ul>
<p><strong>どの印も3枚すべてにはない</strong>ので、札は取りません。</p></section>
<section class="db-proof-panel"><h4>成立：同じ印が3枚にある</h4>{_three_sample(THREE_MATCH)}
<p class="db-proof-result">A・B・C：青い三本波</p>
<p><strong>青い三本波は3枚すべてにある</strong>ので、声に出して3枚を取ります。</p></section>
</div><figcaption>比べる印だけを抜き出しています。実物の札や実際の図柄ではありません。</figcaption></figure>"""


CSS="""
.db-guide{--db-ink:#322339;--db-invert:#fff9ef;--db-purple:#563f67;--db-blue:#224f9f;--db-edge:#cdb9cb;margin:26px auto 55px;max-width:1010px;padding:0 clamp(10px,3.2vw,32px);font-size:16px;line-height:1.66;color:var(--db-ink)}
.db-guide *{box-sizing:border-box}.db-guide :is(h1,h2,h3,p,figure,dl,dd){margin:0}
.db-guide a{color:#264d92;text-decoration:underline;text-underline-offset:.22em}.db-guide a:focus-visible{outline:3px solid #245cb2;outline-offset:4px}
.db-guide .db-mast{position:relative;overflow:hidden;color:var(--db-invert);background:radial-gradient(ellipse at 75% 0,#8b689e,#563e69 58%,#392844);border-radius:22px 22px 6px 6px;padding:clamp(16px,4vw,40px);display:grid;gap:4px}
.db-mast a{color:#ffe5bc}.db-crumb,.db-kicker{font-size:.8rem;font-weight:720;letter-spacing:.08em}.db-kicker{color:#663b69}.db-mast .db-kicker{color:#ffe1b4;margin-top:12px}
.db-mast h1{font-size:clamp(29px,6vw,53px);line-height:1.17;letter-spacing:-.035em}
.db-cover{display:grid;grid-template-columns:minmax(0,.84fr) minmax(0,1.16fr);align-items:center;gap:5px 20px}
.db-cover strong{display:block;font-size:clamp(18px,3vw,27px);line-height:1.42;margin:10px 0}
.db-cover svg{width:100%;height:auto;display:block}.db-cover figcaption{font-size:.77rem;line-height:1.45;text-align:center;color:#fff2d0;margin-top:-9px}
.db-toc{display:flex;flex-wrap:wrap;gap:0 13px;padding:5px;border-bottom:1px solid var(--db-edge)}
.db-toc a:nth-child(n){display:flex;min-height:44px;align-items:center;font-size:.89rem}
.db-section{padding:clamp(18px,4vw,36px) 0;border-bottom:1px solid var(--db-edge);scroll-margin-top:105px}
.db-section h2{font-size:clamp(24px,4.3vw,38px);line-height:1.32;margin:5px 0 10px}.db-section h3{font-size:1.1rem;line-height:1.4}
.db-move{margin-top:15px!important;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}
.db-lane{padding:clamp(10px,3vw,23px);border:1px solid #bca7c6;border-radius:5px 17px;background:#f6edf5;min-width:0}
.db-lane+.db-lane{background:#eaf2fd;border-color:#a3afcf}.db-lane .db-way{font-size:.85rem;color:#40406e;font-weight:800}
.db-flow{display:flex;flex-wrap:wrap;align-items:center;gap:6px;border-block:1px solid #bdb1cd;margin:9px 0;padding:8px 0;color:#302649;font-size:.89rem}
.db-flow span{border-radius:3px;padding:3px 5px;background:white;font-weight:750}.db-flow i{font-style:normal;color:#264b91;font-weight:800}
.db-lane p+p{margin-top:6px}.db-steps{margin:12px 0 0;padding:0;list-style:none;counter-reset:db-index}
.db-steps li{counter-increment:db-index;display:grid;grid-template-columns:32px minmax(0,1fr);gap:9px;align-items:start;padding:10px 0;border-bottom:1px dotted #bda9bf}
.db-steps li:before{content:counter(db-index);display:grid;place-items:center;width:29px;height:29px;background:#563e69;color:#fff4db;border-radius:50%;font-weight:750}
.db-other{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:14px}.db-other>div{padding:10px 0 10px 10px;border-left:3px solid #a987a9}
.db-other .db-flow{border-block-start:0;margin:6px 0;font-size:.79rem;min-height:38px}.db-other h3{color:#563d67;margin-bottom:4px}.db-guide .db-sources{padding:14px 0;background:none;border:0;font-size:.84rem;color:#473951}
.db-sources a{display:inline-flex;align-items:center;min-height:44px;margin-right:12px}.db-note{margin-top:10px!important;color:#53415b}.db-guide summary{min-height:44px;display:list-item;padding-block:8px;cursor:pointer;text-decoration:underline;text-underline-offset:.2em}.db-guide summary:focus-visible{outline:3px solid #245cb2;outline-offset:2px}
.db-proof{margin:20px 0 0!important;padding:clamp(11px,2.5vw,24px);border:1px solid #cab3cb;background:#f5edf3;border-radius:4px 23px 4px 4px}
.db-proof h3{margin:0 0 12px}.db-proof-pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.db-proof-panel{padding:12px;background:#fffaf2;border-top:3px solid #a24545;min-width:0}
.db-proof-panel+.db-proof-panel{border-color:#365d9b;background:#f6f8fd}
.db-proof h4{font-size:1rem;line-height:1.4;margin:0 0 10px;color:#593548}
.db-proof-rows{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));list-style:none;margin:0;padding:0;gap:5px}
.db-proof-rows li{border-bottom:2px solid #ccc1c8;background:#fff;display:grid;justify-items:center;min-width:0;padding:4px 2px 7px}
.db-proof-rows b{font-size:.8rem;text-align:center}.db-proof-rows span{display:flex;align-items:center;justify-content:center;gap:4px;width:100%;min-height:24px}
.db-proof-mark{display:block;width:clamp(14px,4.8vw,22px);height:clamp(14px,4.8vw,22px);flex:0 0 auto}
.db-proof-panel+.db-proof-panel li:nth-child(2) svg{transform:scale(.74)}.db-proof-panel+.db-proof-panel li:nth-child(3) svg{transform:scale(.86) rotate(-6deg)}
.db-proof-links{font-size:.875rem;padding-left:1.25em;margin:8px 0}.db-proof-result{margin:8px 0!important;font-weight:770;color:#254e99}.db-proof-panel p{font-size:.95rem}
.db-proof figcaption{font-size:.82rem;margin-top:9px;color:#534052}
@media(max-width:580px){.db-proof-pair{grid-template-columns:minmax(0,1fr)}}
@media(max-width:580px){.db-guide{margin-top:14px}.db-cover{grid-template-columns:minmax(0,1fr)}.db-cover svg{max-height:165px}.db-cover figcaption{margin-top:-4px}.db-move,.db-other{grid-template-columns:minmax(0,1fr)}.db-toc{gap:0 11px}.db-toc a:nth-child(n){font-size:.83rem}.db-section{scroll-margin-top:93px}.db-guide .db-mast{padding:13px}}
"""
def render_dobble_rules(shell,u,asset):
    return shell("ドブルの遊び方を詳しく｜ザ・タワー・井戸掘りと全5種","2023年新版の日本語ドブル。共通マークの見分け方、取り札と捨て札の違い、5つのミニゲームの終了・勝ち方をオリジナル図解で確認。",f'''
<article class="db-guide" aria-labelledby="db-title">
<header class="db-mast">
 <p class="db-crumb"><a href="{u('games/dobble/')}">ドブルの作品情報</a> / 遊び方</p>
 <div class="db-cover">
  <div><p class="db-kicker">図案の見本帳 / 通常の日本語版</p><h1 id="db-title">ドブルの遊び方</h1><strong>同じマークは、ひとつだけ。</strong><p>先に見つけて、声に出す。そこから「取る」か「出す」かは、選んだルールで変わります。</p></div>
  <figure id="db-match">{MATCH}<figcaption>青い三本波は、サイズが違っても同じ印。図は仕組みの説明用で、実物のカードではありません。</figcaption></figure>
 </div>
</header>
<nav class="db-toc" aria-label="遊び方の目次"><a href="#db-common">共通ルール</a><a href="#db-example">一手を図解</a><a href="#db-modes">ほかの遊び方</a><a href="#db-finish">同時・同点</a></nav>
<section id="db-common" class="db-section" aria-labelledby="db-common-title">
<p class="db-kicker">01 / 始める前に</p><h2 id="db-common-title">見分けるのは、色と形。</h2>
<p>通常版は55枚。1枚に8つのマークがあり、どの2枚にも共通するものが1種類だけあります。大きさが違っても、色も形も同じなら一致です。</p>
<ol class="db-steps"><li><div><b>最初に遊び方を一つ選ぶ。</b> 初回は、取るカードが中央にある「ザ・タワー」から始めると説明しやすいです。</div></li><li><div><b>順番は待たない。</b> 全員が同時に見比べます。カードを動かす前に、共通のマークの名前を声に出します。</div></li><li><div><b>誰かが動かしたら、新しい一番上を見る。</b> 自分側と中央、どちらの一番上が変わったかに注目します。</div></li></ol>
</section>
<section id="db-example" class="db-section" aria-labelledby="db-example-title">
<p class="db-kicker">02 / 同じ「見つけた！」でも</p><h2 id="db-example-title">カードの行き先が逆になる。</h2>
<p>たとえば自分と中央の一番上で青い三本波が一致。「三本波！」と宣言したら、遊び方に合わせて次のように動かします。</p>
<div class="db-move">
 <section class="db-lane"><p class="db-way">A / 集める</p><h3>ザ・タワー</h3><p>一人に1枚ずつ裏向きで配り、残りは中央に表向きの山にします。合図で手元の1枚を表に。</p><div class="db-flow" aria-label="中央から自分へ"><span>中央の一番上</span><i aria-hidden="true">→</i><span>自分の上へ</span></div><p>中央の一番上を取り、自分の札の上へ。手元と中央の両方が新しくなります。<strong>中央の山が空になったら終了。最も多く取った人が勝ち。</strong></p></section>
 <section class="db-lane"><p class="db-way">B / なくす</p><h3>井戸掘り</h3><p>1枚だけ中央に表向きで置き、残りを全員にできるだけ等しく裏向きに配ります。合図で各自の山を表向きに。</p><div class="db-flow" aria-label="自分から中央へ"><span>自分の一番上</span><i aria-hidden="true">→</i><span>中央の上へ</span></div><p>自分の一番上を中央の札に重ねます。中央のマークが入れ替わるので、全員が見直します。<strong>最初に自分の山をなくした人が勝ち。</strong></p></section>
</div>
</section>
<section id="db-modes" class="db-section" aria-labelledby="db-modes-title"><p class="db-kicker">03 / 次のラウンド</p><h2 id="db-modes-title">違う札を見比べる三つの遊び方。</h2>
<div class="db-other">
 <div><h3>アツアツポテト</h3><div class="db-flow" aria-label="自分の束を相手の手へ"><span>自分の束</span><i aria-hidden="true">→</i><span>相手の手へ</span></div><p>1枚ずつ裏向きで配り、同時に表にして手のひらに置きます。自分と相手の共通マークを言い、持っている束をすべて相手に渡します。最後に残った人がその束を受け取ります。5ラウンド以上遊び、受け取った合計が最少なら勝ち。</p></div>
 <div><h3>毒された贈り物</h3><div class="db-flow" aria-label="中央から相手の上へ"><span>中央</span><i aria-hidden="true">→</i><span>相手の上へ</span></div><p>各自1枚を裏向き、残りは中央に表向き。合図で手元の札を表にします。自分の札ではなく、中央と相手の一番上を見ます。宣言できたら中央の札をその相手に重ねます。中央が空になった時、目の前の枚数が最少なら勝ち。</p></div>
 <div><h3>スリーカード</h3><div class="db-flow" aria-label="場の3枚を自分の得点へ"><span>場の3枚</span><i aria-hidden="true">→</i><span>自分の得点へ</span></div><p>裏向きの山から9枚を表に並べます。同じ印がある3枚を見つけて宣言し、確認してから3枚を取って補充。表の札が8枚以下になった時、または共通する3枚がなくなった時に終了。最も多く取った人が勝ち。</p></div>
</div>
{_three_proof()}
</section>
<section id="db-finish" class="db-section" aria-labelledby="db-end-title"><p class="db-kicker">04 / 判定に迷ったら</p><h2 id="db-end-title">声が重なったら？</h2>
<p>宣言が同時なら、その遊び方で先に札を取る・置く動作をした人が優先です。5種すべてを順に遊ぶ必要はありません。</p>
<details><summary>ミニゲームの勝者が同点のとき</summary><p>同点が2人なら、1枚ずつ同時に表向きにし、共通マークを先に言った方が勝ちます。3人以上の同点は「アツアツポテト」を1ラウンド行う扱いです。複数のミニゲームで遊ぶ場合は、勝利回数を比べます。</p></details></section>
<footer class="db-sources"><p>対象：ホビージャパン『ドブル』2023年新版（通常の日本語版）。キッズ版やコネクトなどは別のルールです。</p><a href="{JP_RULES}">Zygomatic：日本語ルールPDF</a><a href="{HJ}">ホビージャパン公式：ドブル</a><a href="{HJ_EDITION}">ホビージャパン公式店：2023年新版の版情報</a></footer>
</article>''',PATH,extra=f"<style>{CSS}</style>")
