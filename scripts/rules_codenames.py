"""Static editorial dossier for the team game in the 2025 Japanese retail edition."""
PATH="guides/rules/codenames/"
HJ="https://hobbyjapan.games/codename/"
EDITION="https://item.rakuten.co.jp/hobbyjapan/4981932028163/"
CGE="https://www.czechgames.com/games/codenames"
BOOK="https://www.youtube.com/watch?v=9BSi6Gi3Bzo"
# Original notation and illustrative words, not a scan or reconstruction of the publisher's kit.
ART='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 550 240" role="img" aria-label="古い通信机に置かれた暗号通信票。赤い二本の線が別の印から同じ通信票へ集まる。">
<defs>
 <pattern id="cn-mesh" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M0 16V0h16" fill="none" stroke="#d2cbb0" stroke-opacity=".19"/></pattern>
 <linearGradient id="cn-paper" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#fcf0ca"/><stop offset="1" stop-color="#d9c69c"/></linearGradient>
 <pattern id="cn-stripe" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6 6 0" stroke="#b04f3d" stroke-width="1"/></pattern>
</defs>
<path d="M10 230V0h528v230z" fill="url(#cn-mesh)"/>
<g transform="rotate(-8 135 132)">
 <path d="M26 160 90 56l132 10 39 115-82 47z" fill="#152533" stroke="#809485"/>
 <path d="m34 160 101-7 88 21m-85-20 22-80m-31 80-43-63m66 50 91-14m-59 79-48-53" stroke="#a3a485" fill="none" opacity=".7"/>
 <circle cx="135" cy="153" r="21" fill="none" stroke="#e4b576" stroke-dasharray="2 3"/>
 <circle cx="135" cy="153" r="5" fill="#e4b576"/>
</g>
<path d="M165 175c88 12 87-96 159-74m-91 44c29 5 43 40 87 37" stroke="#d4836c" stroke-width="2.8" stroke-dasharray="6 5" fill="none"/>
<g transform="rotate(7 396 115)">
 <rect x="311" y="45" width="193" height="145" rx="3" fill="#111e26" opacity=".65"/>
 <path d="M306 39h193v132l-11 12H306z" fill="url(#cn-paper)" stroke="#c6ac7f"/>
 <path d="M315 48h174v104H315z" stroke="#92886d" fill="none" stroke-dasharray="3 3"/>
 <path d="M325 69h154m-154 16h154m-154 67h154" stroke="#ae9871"/>
 <path d="M326 107h68m-68 13h45m-45 13h54" stroke="#38515c" stroke-width="4" opacity=".76"/>
 <circle cx="450" cy="113" r="25" fill="url(#cn-stripe)" stroke="#994637" stroke-width="2"/>
 <path d="m437 114 9 7 14-16" fill="none" stroke="#783c36" stroke-width="4"/>
 <path d="M324 168h90" stroke="#825647" stroke-width="3"/>
</g>
<path d="M458 219h54m-28-8h35M41 38h59m-68 8h48" stroke="#c9a97d" stroke-width="2"/>
</svg>'''
CSS="""
.cn-guide{max-width:1040px;margin:25px auto 50px;padding-inline:clamp(10px,3vw,27px);line-height:1.7;color:#293239;font-size:16px}
.cn-guide *{box-sizing:border-box}.cn-guide :is(p,h1,h2,h3,figure,dl,dd){margin:0}
.cn-guide a{color:#164f67;text-decoration-thickness:1.5px;text-underline-offset:3px}.cn-guide :is(a,summary):focus-visible{outline:3px solid #b6631b;outline-offset:3px}
.cn-cover{display:grid;grid-template-columns:1fr 1.02fr;gap:10px 20px;padding:clamp(14px,4vw,37px);align-items:center;background:#233747;color:#fef1d3;border-radius:4px 4px 22px 4px}
.cn-cover a{color:#ffe7b1}.cn-cover svg{width:100%;height:auto;display:block}.cn-cover h1{font-size:clamp(29px,5.2vw,51px);letter-spacing:-.042em;line-height:1.16;margin:8px 0}.cn-cover strong{display:block;font-size:clamp(20px,3vw,27px);line-height:1.4;margin:12px 0 6px}.cn-note,.cn-stamp{font-size:.8rem;letter-spacing:.06em}.cn-stamp{color:#855433;font-weight:800}.cn-cover .cn-stamp{color:#ffd19b}
.cn-toc{display:flex;gap:0 16px;flex-wrap:wrap;border-bottom:1px solid #c4b89e}.cn-toc a:nth-child(n),.cn-sources a{display:inline-flex;align-items:center;min-height:44px}.cn-toc a{font-size:.88rem}
.cn-file{padding:clamp(18px,4vw,35px) 0;border-bottom:1px solid #c4b89e;scroll-margin-top:105px}.cn-file h2{font-size:clamp(24px,4vw,34px);line-height:1.3;margin:5px 0 12px}.cn-file h3{font-size:1.05rem;margin-bottom:4px}
.cn-roles,.cn-branch{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:14px}.cn-roles>div,.cn-branch>div{border-left:3px solid #787f66;background:#f4eee0;padding:11px 12px}.cn-roles>div+div{border-color:#4b7589;background:#eef3f1}
.cn-strip{margin-top:12px!important;background:#efe7d6;border:1px solid #baa88c;padding:clamp(11px,3vw,22px);border-radius:3px 14px 4px 4px}.cn-strip strong{display:inline-flex;background:#254656;color:#fff0ce;padding:4px 11px;border-radius:3px}
.cn-strip dl{margin-block:10px}.cn-strip dl>div{display:grid;grid-template-columns:minmax(84px,.45fr) 1.55fr;gap:8px;padding:8px 0;border-bottom:1px dashed #bba885}.cn-strip dt{font-weight:800}.cn-branch>div:last-child{border-color:#852f29}.cn-guide summary{cursor:pointer;min-height:44px;padding-block:8px;text-decoration:underline;text-underline-offset:4px}.cn-sources a{margin-right:13px}.cn-sources{margin-top:9px!important;font-size:.86rem}
@media(max-width:590px){.cn-guide{margin-top:14px}.cn-cover,.cn-roles,.cn-branch{grid-template-columns:minmax(0,1fr)}.cn-cover svg{max-height:161px}.cn-toc{gap:0 11px}.cn-file{scroll-margin-top:92px}.cn-note{letter-spacing:0}}
"""
def render_codenames_rules(shell,u,asset):
    return shell("コードネームの遊び方｜ヒントと回答を図解","通常のコードネーム2025年新版・日本語版。チーム戦の準備、ヒント1語＋数字、回答の＋1回と暗殺者を独自の通信記録で解説。",f'''
<article class="cn-guide" aria-labelledby="cn-title">
<header class="cn-cover">
<div><p class="cn-note"><a href="{u('games/codenames/')}">コードネームの作品情報</a> / 遊び方</p><p class="cn-stamp">暗号通信記録 01 / 2025年新版・日本語版</p><h1 id="cn-title">コードネームの遊び方</h1><strong>一言で、味方を何人見つけられる？</strong><p>味方の言葉を先にすべて当てるチーム戦。まとめて伝えるほど有利ですが、同じヒントが危険な言葉にもつながるかもしれません。</p></div>
<figure>{ART}<figcaption class="cn-note">通信票は編集部によるイメージ。商品の箱やカードではありません。</figcaption></figure></header>
<nav class="cn-toc" aria-label="遊び方の目次"><a href="#cn-setup">準備</a><a href="#cn-example">一手を図解</a><a href="#cn-end">勝ち負け</a><a href="#cn-clues">ヒントの約束</a></nav>
<section class="cn-file" id="cn-setup"><p class="cn-stamp">01 / 二つの視点</p><h2>見える情報が、役割で違う。</h2>
<p>通常の対戦では赤・青の2チームに分かれ、各チームからスパイマスターを1人選びます。言葉カードを無作為に25枚選び、表向きに5×5に並べます。</p>
<div class="cn-roles"><div><h3>スパイマスター：正体を知っている</h3><p>両チームのスパイマスターだけが、同じ向きのキーカードを見ます。キーカードの縁に示された色が先攻。そのチームは9枚、もう一方は8枚が目標です。</p></div><div><h3>現場諜報員：言葉だけが見える</h3><p>キーカードは見ません。仲間と考え、決めた言葉に1枚ずつ触れます。触れたカードの正体はタイルで全員に公開します。</p></div></div>
<p class="cn-note" style="margin-top:8px">ここでは通常のチーム対戦を解説します。少人数向けの遊び方は同梱ルールを参照してください。「デュエット」とは別タイトルです。</p></section>
<section class="cn-file" id="cn-example"><p class="cn-stamp">02 / 通信を傍受する</p><h2>「海、2」の「2」は、何の数？</h2><p>スパイマスターが伝えるのは、意味で結びつく<b>1語</b>と、そのヒントに結びつけた<b>味方の枚数</b>。答えは一度に宣言せず、1枚ごとに結果を確かめます。</p>
<figure class="cn-strip"><figcaption><strong>通信：海、2</strong></figcaption><dl>
<div><dt>1枚目</dt><dd>「潜水艦」→ 味方を公開。もう1枚選べます。</dd></div>
<div><dt>2枚目</dt><dd>「灯台」→ 味方を公開。この時点で手番を終えても構いません。</dd></div>
<div><dt>3枚目は任意</dt><dd>通常のヒントでは、味方を当て続ける間だけ数字＋1回まで。例えば前の手番で残った味方候補をここで選べます。</dd></div>
</dl><p class="cn-note">図解用の作例。実物の収録語やカードの配置を示すものではありません。</p></figure>
<p style="margin-top:8px">回答は少なくとも1回。ヒントを出した人は、選び直させたり、表情や追加の一言で助けたりせず、結果だけを示します。</p></section>
<section class="cn-file" id="cn-end"><p class="cn-stamp">03 / 通信の結果</p><h2>一手が終わる場合と、ゲームが終わる場合。</h2>
<div class="cn-branch"><div><h3>一般人・相手のチーム</h3><p>どちらも手番終了。相手の言葉を選んだときは相手の発見になるため、それが相手の最後の1枚ならその場で相手が勝ちます。</p></div><div><h3>暗殺者</h3><p>選んだチームが即敗北。通常は、暗殺者を避けながら味方の言葉すべてが公開されたチームが勝ちます。</p></div></div></section>
<section class="cn-file" id="cn-clues"><p class="cn-stamp">04 / 机に残す約束</p><h2>文字や位置ではなく、言葉の意味で。</h2><details><summary>場にある言葉を、そのままヒントにしていい？</summary><p>まだ表に出ている言葉そのものは使いません。カードの並び順、位置、文字数で答えを示すのも避け、意味のつながりを使います。言い方が曖昧なら、答える人に聞こえないよう相手のスパイマスターに確認します。</p></details>
<p class="cn-sources"><a href="{HJ}">日本語版の発売元</a><a href="{EDITION}">日本語新版の版識別</a><a href="{CGE}">原版の出版社</a><a href="{BOOK}">出版社の公式解説（英語動画）</a></p><p><a href="{u('games/codenames/')}">作品情報と購入先に戻る</a></p></section>
</article>''',PATH,extra=f"<style>{CSS}</style>")
