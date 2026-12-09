"""Static editorial walkthrough for the 2025 Hobby Japan Japanese core game."""
PATH = "guides/rules/codenames/"
JP = "https://hobbyjapan.games/codename/"
RULES = "https://filemanager.czechgames.com/storage/files/codenames/rules/codenames-rules-en.pdf#page=4"
EDITION = "https://www.czechgames.com/games/codenames"


def render_codenames_rules(shell, u, asset):
    return shell("コードネームの遊び方｜「惑星・2」をどう伝える？",
    "コードネーム2025年新版日本語版の標準チーム戦。1語と数字のヒント、推理の回数、間違えたときの違いを図で紹介。",f'''
<style>
.cn-dossier{{--night:#192c32;--ink:#182d32;--paper:#f2eddf;--stamp:#853f37;--teal:#235b55;--line:#bdaf9a;max-width:68rem;margin:auto;color:var(--ink);background:var(--paper);border:1px solid var(--line);overflow:hidden;border-radius:1rem}}
.cn-dossier a:focus-visible{{outline:3px solid #955029;outline-offset:2px}}
.cn-head{{position:relative;display:grid;grid-template-columns:1.05fr 1fr;background:#1a3036;color:#fff0cc;isolation:isolate}}
.cn-head img{{display:block;width:100%;height:100%;object-fit:cover;aspect-ratio:960/500;object-position:58%;min-width:0}}
.cn-brief{{padding:clamp(1rem,4vw,3rem);align-self:center}}
.cn-eyebrow,.cn-section-label{{font-size:.76rem;letter-spacing:.15em;font-weight:820}}
.cn-eyebrow{{color:#f2bf85}}
.cn-dossier h1{{color:#fff3d1;font-size:clamp(1.6rem,4vw,2.65rem);line-height:1.16;letter-spacing:-.025em;margin:.4rem 0 .8rem}}
.cn-dossier h1 span{{display:block}}
.cn-head p{{margin:.4rem 0;line-height:1.56}}
.cn-edition{{font-size:.86rem;color:#d9dfba}}
.cn-links{{display:flex;flex-wrap:wrap;column-gap:1.2rem;padding:0 clamp(1rem,4vw,2.65rem);border-bottom:1px solid var(--line)}}
.cn-links a:nth-child(3){{display:inline-flex}}
.cn-dossier a{{color:#215754;text-underline-offset:.22em}}
.cn-links a,.cn-endlinks a{{display:inline-flex;align-items:center;min-height:44px;font-weight:740}}
.cn-file{{padding:clamp(.88rem,4vw,2.65rem);display:grid;grid-template-columns:minmax(0,1.65fr) minmax(0,1fr);gap:clamp(.9rem,2.7vw,1.7rem);align-items:start}}
.cn-file section{{scroll-margin-top:6rem}}
.cn-file p{{line-height:1.7;margin:.35rem 0 .6rem}}
.cn-file h2{{font-size:clamp(1.2rem,3.24vw,1.82rem);line-height:1.37;margin:.17rem 0 .61rem}}
.cn-file h3{{font-size:1rem;line-height:1.48;margin:.3rem 0}}
.cn-section-label{{color:#824740}}
.cn-file .cn-case,.cn-file .cn-notes{{grid-column:1/-1}}
.cn-case{{padding:clamp(.8rem,3vw,1.4rem);background:#e7e0d1;border-left:4px solid #476c65}}
.cn-compare{{margin:.7rem 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.6rem}}
.cn-compare div{{border:1px solid #ac9b83;background:#faf2e4;padding:.62rem .72rem}}
.cn-compare div:last-child{{background:#203438;color:#fff3d6;border-color:#203438}}
.cn-compare div strong{{display:block;font-size:1.15rem;line-height:1.45;margin:.15rem 0}}
.cn-compare .cn-words{{list-style:none;padding:0;margin:.5rem 0 0;display:flex;flex-wrap:wrap;gap:.35rem}}
.cn-words li{{padding:.14rem .45rem;border:1px dashed currentColor;font-size:.85rem}}
.cn-tape{{display:grid;grid-template-columns:repeat(3,1fr);list-style:none;margin:.55rem 0 0;padding:0;gap:.45rem}}
.cn-tape li{{padding:.5rem;border-top:2px solid #48766b;line-height:1.56;background:#f7edde}}
.cn-tape li:last-child{{border-color:#8d4841}}
.cn-tape li b{{display:block}}
.cn-callout{{border-top:2px solid #974f43;padding:.7rem .75rem;background:#ebe2cf}}
.cn-notes{{border-top:1px solid var(--line);padding-top:.82rem}}
.cn-endlinks{{display:flex;flex-wrap:wrap;column-gap:1rem}}
@media(max-width:700px){{.cn-head,.cn-file{{grid-template-columns:1fr}}.cn-head img{{height:auto}}.cn-links{{column-gap:.8rem}}}}
@media(max-width:470px){{.cn-tape{{grid-template-columns:1fr}}}}
@media(max-width:380px){{.cn-compare div{{padding:.45rem}}.cn-compare .cn-words{{gap:.24rem}}}}
</style>
<article class="cn-dossier" aria-labelledby="cn-title">
<header class="cn-head"><div class="cn-brief"><p class="cn-eyebrow">連想通信室 / 同じ言葉、違う景色</p><h1 id="cn-title">コードネームの<span>遊び方</span></h1><p>ひとことで、仲間だけに二つの正解を伝えたい。</p><p class="cn-edition">2025年新版 日本語版の標準チーム戦<br>4人以上で2チーム・約15分・10歳以上</p></div>
<img class="cn-room-art" src="{asset('rules/codenames-dispatch-room.svg')}" width="960" height="500" decoding="async" alt="夜の通信室で、ばらばらの星を一本の通信線がつなぐ。製品の絵ではありません。"></header>
<nav class="cn-links" aria-label="遊び方の目次"><a href="#cn-start">準備</a><a href="#cn-turn">手番</a><a href="#cn-example">一手の図解</a><a href="#cn-end">勝敗と版</a></nav>
<div class="cn-file">
<section id="cn-start"><p class="cn-section-label">01 / 見えるものが違う</p><h2>言葉は全員に、色の地図はヒント役だけに</h2><p>2チームに分かれ、それぞれから1人ずつヒント役（スパイマスター）を選びます。言葉の札25枚を5×5に並べ、2人のヒント役だけが鍵の表を見ます。表が示す側が先攻で味方9枚、後攻は8枚です。ほかに一般人7枚と暗殺者1枚があります。</p></section>
<section class="cn-callout" id="cn-turn"><p class="cn-section-label">02 / 通信は一言と数字</p><h2>「何を思う？」と「いくつ？」</h2><p>ヒント役は意味でつながる単語を一つ言い、当ててほしい枚数を数字で添えます。場に残る言葉そのものや、列・位置・文字数で答えを教えない。指さしや表情の合図もしません。</p><p>味方は相談し、少なくとも1枚を選びます。味方を当て続けた場合、好きな時点で止めるか、ヒントの数より1枚多いところまで選べます。</p></section>
<section class="cn-case" id="cn-example"><p class="cn-section-label">03 / 惑星・2</p><h2>「望遠鏡」も宇宙っぽい。でも、惑星ではない</h2><p>説明のために4語だけ抜き出した架空例です。実際の札・鍵は再現していません。</p>
<div class="cn-compare">
<div><h3>当てる側に見えるのは言葉だけ</h3><strong>ヒント：<span style="white-space:nowrap">惑星・2</span></strong><ul class="cn-words"><li>土星</li><li>木星</li><li>望遠鏡</li><li>コンパス</li></ul></div>
<div><h3>ヒント役には答えも見える</h3><strong>土星・木星 → 味方</strong><p>望遠鏡は一般人。コンパスは相手。どちらも今は指さないでほしい。</p></div>
</div>
<ol class="cn-tape"><li><b>1枚目：土星</b>味方。続けても、ここで止めてもよい。</li><li><b>2枚目：木星</b>味方。ふつうはここで止める。前のヒントに心当たりがあれば3枚目まで選べる。</li><li><b>別の展開：望遠鏡</b>一般人を選んだ時点で手番が終わり、木星が残っても次のチームへ。</li></ol>
</section>
<section class="cn-notes" id="cn-end"><p class="cn-section-label">04 / 終了と確認</p><h2>先に味方を全員見つけたチームが勝ち</h2><p>相手の札を選ぶと、相手の発見枚数に数えられて手番終了。相手の最後の1枚なら、その場で相手の勝ちです。暗殺者を選ぶと、そのチームはすぐ負けます。</p><p>ここではホビージャパンの2025年新版に対応した標準の2チーム戦を扱います。少人数の別ルールや、別作品『デュエット』『ピクチャーズ』は扱いません。</p>
<div class="cn-endlinks"><a href="{JP}">ホビージャパンの製品情報・正誤</a><a href="{RULES}">CGEの新版ルール（英語PDF）</a><a href="{u('games/codenames/')}">作品情報に戻る</a></div></section>
</div></article>
''',PATH)
