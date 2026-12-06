"""The Game JP second edition, static original rules diagrams."""
from pathlib import Path

PATH = "guides/rules/the-game/"
RULES = "https://www.arclight.co.jp/ag/data/TheGame2ed_WebRule_JPN.pdf"
JP = "https://arclightgames.jp/product/%E3%82%B6%E3%82%B2%E3%83%BC%E3%83%A0%E7%AC%AC2%E7%89%88/"
ART = (Path(__file__).resolve().parent.parent / "assets" / "rules-the-game-meridian.svg").read_text().replace("<svg ", '<svg class="tg-meridian" ', 1)
CSS = """
.tg-guide{--tg-ink:#28232e;--tg-stone:#f7f0e6;--tg-ruby:#753d3b;--tg-teal:#2d5a56;max-width:1110px;margin:18px auto 60px;padding:0 clamp(10px,3.3vw,29px);line-height:1.65;color:var(--tg-ink);font-size:1rem}.tg-guide *{box-sizing:border-box}.tg-guide :is(h1,h2,h3,p,ol,figure){margin:0}.tg-guide a{color:#702f39;text-underline-offset:.2em}.tg-guide a:focus-visible{outline:3px solid #7c4d44;outline-offset:3px}
.tg-hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.27fr);align-items:center;background:#211f2b;color:#fcf0dc;border:1px solid #65545d;border-radius:15px 15px 4px 4px;overflow:hidden}.tg-hero>div{padding:clamp(18px,4vw,36px)}.tg-hero strong{color:#ffe0a9}.tg-hero h1{font-size:clamp(28px,5vw,56px);line-height:1.12;margin:6px 0 13px}.tg-kicker{font-size:.8rem;font-weight:780;color:#984e49;letter-spacing:.06em}.tg-hero .tg-kicker{color:#e9bd92}.tg-meta{margin-top:11px!important;font-size:.84rem;color:#e5cabb}.tg-meridian{display:block;width:100%;height:auto;aspect-ratio:650/320}
.tg-nav{display:grid;gap:0;grid-template-columns:repeat(5,minmax(0,1fr));border-bottom:1px solid #a88075;background:#f5e7db}.tg-guide .tg-nav a{padding:3px 6px;font-size:.86rem;font-weight:770;min-height:44px;display:grid;place-items:center;text-align:center}.tg-nav a+a{border-left:1px solid #d2b5a6}.tg-guide section[id]{margin-top:29px;scroll-margin-top:18px}.tg-guide h2{font-size:clamp(22px,3.8vw,37px);line-height:1.22;margin:5px 0 12px}.tg-guide section p+p{margin-top:9px}.tg-guide h3{margin-bottom:4px;font-size:1rem}
.tg-four{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px;list-style:none;padding:0;margin:12px 0!important}.tg-four li{border:1px solid #9c735d;border-radius:16px 16px 4px 4px;background:#f2dfcc;padding:8px;text-align:center;font-weight:800}.tg-four li:nth-child(n+3){background:#dce9e2;border-color:#578278;color:#284f4c}.tg-four small{display:block;font-size:.7rem;font-weight:650}.tg-book{background:#f5e9de;border-left:4px solid #91624f;padding:12px 14px;margin:13px 0!important}.tg-steps{padding-left:1.4em;margin:8px 0!important}.tg-steps>li{margin:5px 0}
.tg-rail{border:1px solid #6c5c68;background:#f8efe8;border-radius:9px;padding:clamp(9px,3vw,18px);margin:12px 0!important}.tg-paths{display:grid;grid-template-columns:1fr 1fr;gap:10px}.tg-paths>div{padding:8px;background:#eeddd1;border-radius:5px}.tg-paths>div+div{background:#e1ece5}.tg-chain{display:flex;align-items:center;gap:6px;white-space:normal;font-size:clamp(16px,3vw,25px);font-weight:800;flex-wrap:wrap}.tg-chain b{min-width:32px;min-height:34px;padding:2px 4px;display:inline-grid;place-items:center;border:1px solid #80564d;border-radius:50%;background:#fff6e7}.tg-chain strong{color:#75363a}.tg-rail figcaption{font-size:.84rem;margin-top:8px}
.tg-last{margin:17px 0 0!important;padding:clamp(12px,3vw,25px);background:#282632;color:#f7ead9;border:1px solid #70626a;border-radius:10px;position:relative;overflow:hidden}.tg-last>figcaption{display:grid;gap:5px;border-bottom:1px solid #7a6459;padding-bottom:11px}.tg-last>figcaption strong{color:#ffe1ae;font-size:clamp(17px,3vw,23px)}.tg-last>figcaption small{font-size:.85rem;color:#ead5bb}.tg-last-stages{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(8px,2vw,16px);list-style:none;padding:0;margin:14px 0 0!important}.tg-last-stages li{min-width:0;padding:12px 12px 11px;background:#35313d;border-top:3px solid #b97c68;border-radius:2px 2px 6px 6px;display:grid;grid-template-columns:1fr auto;gap:7px 10px;align-items:center}.tg-last-stages li:last-child{background:#293a3a;border-color:#87b1a5}.tg-last-stages h3{font-size:.98rem;color:#f6e5ce;margin:0}.tg-last-stages .tg-last-count{font:800 1.16rem/1.15 system-ui;color:#ffe0ad;white-space:nowrap}.tg-last-stages p{grid-column:1/-1;color:#f7eadb;font-size:.91rem;margin:0}.tg-last-stages svg{width:100%;max-width:164px;grid-column:1/-1;height:auto;align-self:center;justify-self:center}.tg-last-note{font-size:.84rem;color:#e7d5c3;margin-top:13px!important}@media(max-width:700px){.tg-last-stages{grid-template-columns:minmax(0,1fr)}.tg-last-stages li{grid-template-columns:60px minmax(0,1fr) auto;gap:6px 8px;padding:10px 8px}.tg-last-stages svg{width:100%;grid-area:1/1/3/2}.tg-last-stages .tg-last-count{font-size:1.01rem}.tg-last-stages p{grid-column:2/-1;font-size:.85rem}}@media(max-width:360px){.tg-last-stages li{grid-template-columns:43px minmax(0,1fr) auto}.tg-last-stages h3{font-size:.88rem}}
#tg-signal{margin-top:15px;scroll-margin-top:102px;background:#262532;color:#f8eddf;border:1px solid #796573;border-radius:13px;padding:clamp(11px,3vw,21px)}
#tg-signal figcaption{display:grid;gap:4px;border-bottom:1px solid #827164;padding-bottom:8px}
#tg-signal figcaption strong{color:#ffe0ae;font-size:clamp(1.04rem,2.4vw,1.35rem)}
#tg-signal figcaption small{color:#eddbbf;font-size:.84rem}
.tg-signal-rail{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:9px 0!important}
.tg-signal-number{padding:.2rem .47rem;border:1px solid #d6b58d;border-radius:50%;min-width:37px;text-align:center;font-weight:800;color:#f9dfb5}
.tg-signal-voices{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:12px 0}
.tg-signal-voices>section{padding:10px 12px!important;margin:0!important;border-radius:4px;background:#30453f;border-left:3px solid #a5cbb2;color:#f5efe1}
.tg-signal-voices>section:last-child{background:#553337;border-color:#e9a38d}
.tg-signal-voices h3{color:#ffeecb}.tg-signal-voices p{font-size:.9rem;margin-top:5px}
#tg-signal .tg-signal-end{font-size:.84rem;color:#eddbbf;line-height:1.63}
@media(max-width:650px){.tg-signal-voices{grid-template-columns:1fr}}
.tg-finish{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:0;list-style:none;margin:12px 0!important}.tg-finish li{padding:8px;background:#eeded5;border-top:3px solid #85554f}.tg-finish strong{display:block}.tg-guide footer{margin-top:29px;border-top:1px solid #aa857b;padding-top:12px;font-size:.87rem}.tg-guide footer a{min-height:44px;display:inline-flex;align-items:center;margin-right:12px}
@media(max-width:620px){.tg-hero,.tg-paths{grid-template-columns:1fr}.tg-hero>div{padding-bottom:10px}.tg-meridian{max-height:179px}.tg-nav{grid-template-columns:repeat(3,minmax(0,1fr))}.tg-nav a:nth-child(4){border-left:0}.tg-nav a:nth-child(n+4){border-top:1px solid #d2b5a6}.tg-four li{padding:7px 3px}.tg-finish li{padding:7px 4px;font-size:.86rem}}
"""

def render_the_game_rules(shell, u, asset):
    return shell("ザ・ゲーム第2版の遊び方｜10戻しと9枚以下の勝利を図解",
        "ザ・ゲーム第2版 完全日本語版の基本ルール。4つの列、人数別の手札、10戻し、数字を言わない相談、9枚以下の勝利を図解します。",
        f'''<article class="tg-guide">
<header class="tg-hero"><div><p class="tg-kicker">四つの結界 / 日本語第2版・基本</p><h1>ザ・ゲームの遊び方</h1><p>チームで数字札を出し、<strong>残り9枚以下</strong>を目指します。進めすぎると仲間の出し先をふさぎますが、ちょうど10の差で列を戻せることがあります。</p><p class="tg-meta">1〜5人・8歳以上。時間は商品案内で15〜20分、説明書で15〜30分。</p></div>{ART}</header>
<nav class="tg-nav" aria-label="このページの目次"><a href="#tg-setup">準備</a><a href="#tg-turn">手番</a><a href="#tg-example">10戻し</a><a href="#tg-talk">相談</a><a href="#tg-end">終了と勝敗</a></nav>
<section id="tg-setup"><p class="tg-kicker">01 / 準備</p><h2>上り2列、下り2列を共有する</h2><p>出し先となる4枚の結界カードを並べます。2〜99の数字札を混ぜ、下の枚数を1人ずつ伏せて配ります。残りは山札です。基本ゲームでは、青い拡張カード6枚は使いません。</p>
<ol class="tg-four" aria-label="共有する四つの列の出発点"><li>1<small>上り1</small></li><li>1<small>上り2</small></li><li>100<small>下り1</small></li><li>100<small>下り2</small></li></ol>
<p class="tg-book"><strong>初めの手札：</strong>1人なら8枚・2人なら7枚ずつ・3〜5人なら6枚ずつ。手札は見せず、最初の人だけ相談して決めます。</p></section>
<section id="tg-turn"><p class="tg-kicker">02 / 手番</p><h2>山札がある間は2枚以上</h2><ol class="tg-steps"><li>1枚ずつ、好きな列の一番上へ置きます。上りはより大きく、下りはより小さく。2枚を同じ列へ続けて置いても構いません。</li><li>出し終えたら元の手札枚数まで補充し、時計回りに次の人へ。</li><li>山札がなくなったら補充せず、次の手番から1枚以上で続けます。手札を出し切った人の手番は飛ばします。</li></ol><figure class="tg-last" id="tg-last-draw" aria-labelledby="tg-last-caption">
<figcaption id="tg-last-caption"><strong>山札があと1枚。いつ「1枚以上」に変わる？</strong><small>2人で遊ぶときの例。山札がない状態で迎える手番が切り替わりです。</small></figcaption>
<ol class="tg-last-stages">
<li><h3>自分の番</h3><b class="tg-last-count">2枚以上</b>
<svg viewBox="0 0 164 55" aria-hidden="true" focusable="false"><path d="M8 42H153" fill="none" stroke="#8f7364" stroke-width="2"/><path d="M25 38V15q15-17 30 0v23m12 0V15q15-17 30 0v23" fill="#55393d" stroke="#efad8e" stroke-width="2.2"/><path d="M114 14h24v24h-24Z" fill="#ab7755" stroke="#ffe4b4" stroke-width="2"/><path d="M126 19v12m-5 0h10" fill="none" stroke="#422c34" stroke-width="2.2"/></svg>
<p>山札に1枚でもあれば、いつもどおり2枚以上。例では手札7枚から2枚出し、残りは5枚。</p></li>
<li><h3>出してから補充</h3><b class="tg-last-count">1枚だけ引く</b>
<svg viewBox="0 0 164 55" aria-hidden="true" focusable="false"><path d="M8 42H153" fill="none" stroke="#8f7364" stroke-width="2"/><path d="M25 14h24v24H25Z" fill="#ab7755" stroke="#ffe4b4" stroke-width="2"/><path d="M57 26h42m-8-7 8 7-8 7m24-15h25m-25 9h25m-19 9h19" fill="none" stroke="#efc39d" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/><circle cx="127" cy="24" r="18" fill="none" stroke="#ad8d7b" stroke-width="1.4" stroke-dasharray="3 4"/></svg>
<p>7枚まで戻せなくても、山札の最後の1枚を引いて終わり。手札は6枚に。</p></li>
<li><h3>次の人の番</h3><b class="tg-last-count">1枚以上</b>
<svg viewBox="0 0 164 55" aria-hidden="true" focusable="false"><path d="M8 42H153" fill="none" stroke="#819b91" stroke-width="2"/><path d="M62 38V18q20-23 40 0v20Z" fill="#395e54" stroke="#b2d6bd" stroke-width="2.4"/><path d="M82 14v18m-9-9h18" fill="none" stroke="#b2d6bd" stroke-width="2.2"/><path d="M114 15h25v23h-25Z" fill="none" stroke="#a7b7a6" stroke-width="2" stroke-dasharray="3 4"/></svg>
<p>山札は空。ここから1枚以上出せばよく、補充もしません。1枚も置けなければ終了です。</p></li>
</ol><p class="tg-last-note">石の扉と札は手順を説明するためのオリジナル図解です。商品画像や実際のカードではありません。</p></figure></section>
<section id="tg-example"><p class="tg-kicker">03 / ある1手</p><h2>43から33へ。ちょうど10だけ戻る</h2><figure class="tg-rail"><div class="tg-paths"><div><h3>上り列：本来の向きと逆へ</h3><div class="tg-chain" aria-label="43の上に33を出し、次に36を出す"><b>43</b><strong>−10 →</strong><b>33</b><span>→</span><b>36</b></div><p>33はちょうど10小さいので置けます。次の36は33より大きいので、同じ手番に置けます。</p></div><div><h3>下り列：逆はプラス10</h3><div class="tg-chain" aria-label="72の上に82を出し、次に78を出す"><b>72</b><strong>＋10 →</strong><b>82</b><span>→</span><b>78</b></div><p>82を置いたら、下り列の基準は82。78を続けて置けます。</p></div></div><figcaption>数字と矢印は仕組みを示す独自の模式図です。実物のカードではありません。</figcaption></figure><p>43から34は差が9なので戻せません。戻しは、条件を満たせば同じ手番に何度でも使えます。</p></section>
<section id="tg-talk"><p class="tg-kicker">04 / 相談</p><h2>仲間に残してほしい列は伝えられる</h2><p>手札の正確な数字を教えたり尋ねたり、数字が一つに決まる合図を出したりはできません。列について相談することまで禁止ではありません。</p>
<figure id="tg-signal" aria-labelledby="tg-signal-caption">
<figcaption id="tg-signal-caption"><strong>場の上り列は62。相談で言えるのはどこまで？</strong><small>図では理由を知るために52を表示しています。実際に遊ぶとき、手札の52は本人だけが知っています。</small></figcaption>
<p class="tg-signal-rail"><span>全員から見える数字</span><b class="tg-signal-number">62</b><span>／ 本人だけが知っている手札</span><b class="tg-signal-number">52</b></p>
<div class="tg-signal-voices">
<section><h3>言える：「この上り列は進めすぎないで」</h3><p>列についてのお願いだけなら、手札が何かまでは分かりません。</p></section>
<section><h3>言えない：「この上り列を10戻せる」</h3><p>数字を直接言わなくても、62から10戻せる札は52だけ。何を持っているかが伝わってしまいます。</p></section>
</div>
<p class="tg-signal-end">列が62のまま自分の番が来れば、52を置いて戻せます。その列が52のままなら、たとえば仲間は次の手番に56を置けます。山札がある間は、自分も仲間もそれぞれの手番で2枚以上が必要です。</p>
</figure></section>
<section id="tg-end"><p class="tg-kicker">05 / 終了と勝敗</p><h2>出せなければ、全員の残りを数える</h2><p>手番で必要な枚数を出せなくなったら終了です。誰か1人の手札だけでなく、全員の手札と山札の未配置分を合計します。</p><ol class="tg-finish" aria-label="残り枚数による結果"><li><strong>0枚</strong>完全勝利</li><li><strong>1〜9枚</strong>全員勝利</li><li><strong>10枚以上</strong>全員敗北</li></ol></section>
<footer><p>アークライトの第2版 完全日本語版。青い「オン・ファイア」と上級ルールは対象外です。</p><a href="{u('games/the-game/')}">ザ・ゲームの作品情報</a><a href="{JP}">アークライトの作品案内</a><a href="{RULES}">第2版の公式ルール（日本語PDF）</a></footer>
</article>''', PATH, extra=f"<style>{CSS}</style>")
