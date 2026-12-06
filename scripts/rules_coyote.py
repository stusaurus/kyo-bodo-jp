"""Coyote NG Order Japanese base rules, original editorial figures only."""
from pathlib import Path

PATH = "guides/rules/coyote/"
JP = "https://www.newgamesorder.jp/games/coyote"
RULES = "https://drive.google.com/file/d/1e_hDDhv3XcnOraZ1tvl4CwpiYiq4a1bT/view"
ART = (Path(__file__).resolve().parent.parent / "assets" / "rules-coyote-dusk.svg").read_text(encoding="utf-8").replace("<svg ", '<svg class="cy-dusk" ', 1)
FACES = (5, 3, 2, 1)
EXACT = sum(FACES)

def challenger_loses(guess, total):
    return guess <= total

CSS = """
.cy-guide{--cy-dark:#28253e;--cy-plum:#513952;--cy-paper:#fbf0df;--cy-rust:#803d33;box-sizing:border-box;color:var(--cy-dark);max-width:1120px;margin:20px auto 50px;padding:0 clamp(10px,3vw,28px);font-size:1rem;line-height:1.65}.cy-guide *{box-sizing:border-box}.cy-guide :is(h1,h2,h3,p,ol,ul,figure){margin:0}.cy-guide a{color:var(--cy-rust);text-underline-offset:.22em}.cy-guide a:focus-visible{outline:3px solid #ac5540;outline-offset:3px}
.cy-hero{display:grid;grid-template-columns:.87fr 1.13fr;align-items:stretch;background:#22253e;color:#fff3dc;border:1px solid #675063;border-radius:20px 20px 3px 3px;overflow:hidden}.cy-hero>div{align-self:center;padding:clamp(18px,4vw,38px)}.cy-hero h1{font-size:clamp(28px,4.2vw,43px);line-height:1.1;margin:8px 0 14px}.cy-hero strong{color:#ffcc99}.cy-kicker{font-size:.82rem;font-weight:800;letter-spacing:.065em;color:#874739}.cy-hero .cy-kicker,.cy-hero .cy-meta{color:#eac5ba}.cy-hero .cy-meta{margin-top:11px;font-size:.86rem}.cy-dusk{width:100%;height:100%;min-height:230px;display:block;object-fit:cover}
.cy-nav{background:#efe3e4;display:flex;flex-wrap:wrap;gap:0;padding:0 4px;border-bottom:1px solid #947787}.cy-guide .cy-nav a{display:inline-flex;align-items:center;min-height:44px;padding:4px 11px;font-size:.88rem;font-weight:780}.cy-guide section[id]{scroll-margin-top:16px;margin-top:31px;padding-bottom:4px}.cy-guide h2{font-size:clamp(21px,4vw,34px);line-height:1.25;margin:5px 0 11px}.cy-guide h3{font-size:1rem}.cy-guide section p+p{margin-top:9px}
.cy-prep{list-style:none;padding:0;counter-reset:cy-step;display:grid;gap:9px;margin-top:12px!important}.cy-prep li{counter-increment:cy-step;position:relative;padding:0 0 5px 39px}.cy-prep li::before{content:counter(cy-step);position:absolute;left:0;top:0;width:29px;height:29px;display:grid;place-items:center;background:#e9d3ca;color:#61394a;border-radius:50%;font-weight:800}
.cy-example{background:#2b2942;color:#fff3e4;border:1px solid #806477;border-radius:12px;padding:clamp(10px,3vw,20px)}.cy-ring{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:auto auto auto;align-items:center;justify-items:center;gap:4px;max-width:640px;margin:auto;background:radial-gradient(ellipse,#6a4655 0%,#48364e 51%,#312b46 52%,transparent 68%);padding:7px 0}.cy-face{min-width:50px;min-height:52px;display:grid;justify-items:center;align-content:center;padding:3px 2px;color:#f9e4cb;font-weight:750;font-size:.8rem}.cy-face strong{display:grid;place-items:center;margin:0;font-size:1.12rem;border-radius:50%;height:30px;width:30px;background:#ffd5a2;color:#402e42}.cy-face:nth-child(1){grid-column:2;grid-row:3}.cy-face:nth-child(1) strong{background:#675574;color:#fff5ee;border:1px dashed #fcceae}.cy-face:nth-child(2){grid-column:1;grid-row:2}.cy-face:nth-child(3){grid-column:2;grid-row:1}.cy-face:nth-child(4){grid-column:3;grid-row:2}.cy-ring p{grid-column:2;grid-row:2;text-align:center;font-size:.81rem;line-height:1.3;color:#ffead9}.cy-ring p strong{display:block;font-size:1.17rem}.cy-example figcaption{margin-top:10px;font-size:.86rem;color:#f4d9ce}
.cy-reckon{display:grid;grid-template-columns:1fr 1fr;gap:11px;margin-top:12px}.cy-reckon>div{background:#f4e3db;border-top:3px solid #895267;padding:10px}.cy-reckon>div+div{background:#e8dce9;border-color:#654970}.cy-reckon h3{line-height:1.3;margin-bottom:5px}.cy-special{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 18px;margin:10px 0}.cy-special>div{display:grid;grid-template-columns:auto 1fr;gap:8px;align-items:baseline;border-bottom:1px solid #baa0a0;padding:6px 0}.cy-special dt{font-weight:800;color:#733d45}.cy-special dd{margin:0}.cy-guide aside{background:#f4e2d6;border-inline-start:4px solid #a36559;padding:10px 12px;margin-top:13px}.cy-guide footer{margin-top:25px;padding-top:12px;border-top:1px solid #a4888d;font-size:.88rem}.cy-guide footer a{min-height:44px;display:inline-flex;align-items:center;margin-right:13px}

.cy-fox{margin:18px 0 11px;padding:clamp(13px,3vw,24px);position:relative;isolation:isolate;overflow:hidden;background:radial-gradient(ellipse at 84% 5%,#584053 0%,transparent 63%),linear-gradient(152deg,#2a2943,#3e3048);border:1px solid #896b78;border-radius:15px;color:#fff4df}
.cy-fox::after{content:"";position:absolute;z-index:-1;inset:0;opacity:.12;pointer-events:none;background:repeating-radial-gradient(ellipse at 110% 135%,transparent 0 16px,#f6d4a6 17px,transparent 18px 28px)}
.cy-fox h3 span{display:inline-block}.cy-fox h3{font-size:clamp(1.17rem,3.1vw,1.46rem);line-height:1.32;margin:0 0 .48rem}.cy-guide .cy-fox a{color:#ffda9f;text-decoration:underline;text-underline-offset:.24em}.cy-fox>p,.cy-fox figcaption{color:#f3dcce}.cy-fox figcaption{margin:.65rem 0 0;font-size:.88rem;line-height:1.55}
.cy-fox-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;margin-top:.7rem}
.cy-fox-stage{min-width:0;border:1px solid #8f7085;padding:11px 12px;border-radius:11px;background:#251f36}.cy-fox-stage.follow{background:#442c40;border-color:#b28483}
.cy-fox-stage h4{font-size:.91rem;margin:0 0 .48rem;color:#ffdfa7;letter-spacing:.045em}.cy-fox-stones{display:flex;align-items:end;flex-wrap:wrap;gap:5px;font-weight:800;font-size:1.15rem;color:#fceac9}
.cy-fox-token{position:relative;z-index:0;min-width:31px;padding:3px 7px 5px;text-align:center;isolation:isolate;color:#231a30}
.cy-fox-token::before{content:"";position:absolute;inset:1px -1px -1px;z-index:-1;background:radial-gradient(ellipse at 31% 20%,#f2c58f,#ac7964 72%,#7d5866);clip-path:polygon(11% 28%,39% 4%,78% 9%,99% 33%,90% 85%,66% 100%,20% 88%,0 61%)}
.cy-fox-token.removed{color:#fff2e5}.cy-fox-token.removed::before{background:#775369}.cy-fox-mark{color:#ffdeb2;font-size:.92rem;padding:0 0 3px 2px}
.cy-fox-result{margin-top:.4rem!important;font-weight:680}.cy-fox-result strong{color:#ffdfa7;font-size:1.12rem}.cy-fox-case-link{display:inline-flex;align-items:center;min-height:44px;line-height:1.45}
@media(max-width:625px){.cy-fox-grid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:625px){.cy-hero,.cy-reckon,.cy-special{grid-template-columns:1fr}.cy-hero>div{padding:16px 13px 10px}.cy-dusk{min-height:0;height:auto;aspect-ratio:680/390}.cy-nav a{flex:1 1 30%;justify-content:center}.cy-reckon{gap:6px}.cy-face{min-width:48px}}
"""

def render_coyote_rules(shell, u, asset):
    return shell("コヨーテの遊び方｜数字の宣言・コヨーテの判定を図解",
        "ニューゲームズオーダー日本語版『コヨーテ』の基本ルール。額の数字、宣言を上げるか疑うか、同点の判定、特殊札とライフを独自の図で説明します。",
        f'''<article class="cy-guide">
<header class="cy-hero"><div><p class="cy-kicker">月明かりの読み合い / 日本語版・基本</p><h1>コヨーテの遊び方</h1><p><strong>自分の額の数字だけが見えない。</strong> 全員の札の合計を予想し、数字を上げるか、直前の宣言を疑うか。最後までライフを残した人が勝ちです。</p><p class="cy-meta">2〜10人・15〜30分・10歳以上</p></div>{ART}</header>
<nav aria-label="ページ内の目次" class="cy-nav"><a href="#cy-setup">準備</a><a href="#cy-turn">手番</a><a href="#cy-example">判定の図解</a><a href="#cy-special">特殊札</a><a href="#cy-end">終了</a></nav>
<section id="cy-setup"><p class="cy-kicker">01 / 準備</p><h2>数字札は自分に見えない向きで額へ</h2><ol class="cy-prep"><li>ライフカードを1人1枚。基本ゲームではライフは3から始め、仮面カードは使いません。</li><li>ナンバーカードを混ぜて1人に1枚ずつ伏せて配ります。残りは山札。手に取ったら表を見ず、ほかの全員だけが読める向きで額に当てます。</li><li>説明書では、いちばんうまくコヨーテの鳴きまねをした人が最初です。</li></ol></section>
<section id="cy-turn"><p class="cy-kicker">02 / 手番</p><h2>上げるか、直前の人を疑うか</h2><p>最初の人が「この場に少なくともこれだけいる」と<strong>1以上の整数</strong>を宣言します。上限はありません。時計回りに、次の人は<strong>直前より大きい数字</strong>を宣言するか、「コヨーテ！」と宣言します。</p><p>「コヨーテ！」が出たら、その回はそこで止まり、全員の札を公開します。疑うのは卓の誰かではなく、直前に数字を言った人です。</p></section>
<section id="cy-example"><p class="cy-kicker">03 / 宣言と答え合わせ</p><h2>直前の数字が合計と同じなら、疑った人が負け</h2>
<figure class="cy-example"><div class="cy-ring" aria-label="4人卓。見る人はA。Bの3、Cの2、Dの1だけ見え、自分の5は公開するまで見えない。"><div class="cy-face"><strong>?</strong>A：自分</div><div class="cy-face"><strong>3</strong>B</div><div class="cy-face"><strong>2</strong>C</div><div class="cy-face"><strong>1</strong>D</div><p>見えている札<strong>3 ＋ 2 ＋ 1</strong></p></div><figcaption>Aの目線では6まで見えますが、自分の札は不明。ここでAが8、Bが11と言い、Cが「コヨーテ！」。公開して初めてAの札が5と分かり、合計は{EXACT}です。数字の丸印は説明用で、実物のカードではありません。</figcaption></figure>
<div class="cy-reckon"><div><h3>Bの宣言が11なら</h3><p>合計{EXACT}と同じなので、Bはオーバーしていません。疑ったCがライフを1失います。</p></div><div><h3>もしBの宣言が12なら</h3><p>合計{EXACT}を超えています。疑いが当たり、宣言したBがライフを1失います。</p></div></div>
</section>
<section id="cy-special"><p class="cy-kicker">04 / 公開後の計算</p><h2>見えた数字を足すだけとは限らない</h2>
<dl class="cy-special"><div><dt>兵隊</dt><dd>−5や−10も符号どおり足します。</dd></div><div><dt>おばけ／夜</dt><dd>どちらも合計に加えません。夜が出た回が終わったら、すべてのナンバーカードを混ぜ直します。</dd></div><div><dt>酋長</dt><dd>基本カードの数値を2倍にします。マイナスも倍になります。</dd></div><div><dt>キツネ</dt><dd>この回の最大のコヨーテカードを0に。同じ最大値が複数でも、0になるのは1枚だけです。</dd></div><div><dt>ほらあな</dt><dd>公開後の計算で、持ち主が山札から1枚引き、その数を加えます。</dd></div></dl>
<figure id="cy-fox" class="cy-fox" aria-labelledby="cy-fox-title">
<h3 id="cy-fox-title"><span>同じ最大値が二つ。</span><span>消えるのは一つだけ</span></h3>
<p>キツネが混ざると、見えていた大きな数字がそのまま残るとは限りません。5が二つ並んだ4人卓で、公開後に見比べます。</p>
<div class="cy-fox-grid"><div class="cy-fox-stage"><h4>公開した札</h4><div class="cy-fox-stones" aria-label="5、5、2、キツネ"><span class="cy-fox-token">5</span><span class="cy-fox-token">5</span><span class="cy-fox-token">2</span><span class="cy-fox-mark">＋ キツネ</span></div><p class="cy-fox-result">最大のコヨーテカードは5。同じ5が2枚。</p></div>
<div class="cy-fox-stage follow"><h4>キツネの効果を反映</h4><div class="cy-fox-stones" aria-label="片方の5を0にして、0足す5足す2"><span class="cy-fox-token removed">0</span><span>＋</span><span class="cy-fox-token">5</span><span>＋</span><span class="cy-fox-token">2</span></div><p class="cy-fox-result">もう一方の5は残り、<strong>合計は7</strong>。</p></div></div>
<figcaption>直前の宣言が8なら合計を超えているので、疑われた宣言者がライフを1失います。数字の石は説明図の記号です。<br><a class="cy-fox-case-link" href="#cy-example">宣言が合計と同じときの判定に戻る</a></figcaption>
</figure>
<aside><strong>計算例：</strong>20、2、−5と酋長の札なら、（20＋2−5）×2＝34。仮面カードを使う追加ルールは、基本に慣れてから公式説明書で確認できます。</aside></section>
<section id="cy-end"><p class="cy-kicker">05 / 次の回と終了</p><h2>3回の負けで脱落。最後の1人が勝ち</h2><p>使った数字札は捨て、全員に新しい札を1枚ずつ。足りなければ捨て札を混ぜ直します。次の回は直前に負けた人から。負けた人が脱落した場合は、その回の勝者から始まります。</p><p>ライフが0になると脱落し、最後まで残った1人が勝ちです。3〜4人で遊ぶときは、公式説明書にライフを増やす遊び方も載っています。</p></section>
<footer><p>ニューゲームズオーダーの日本語版・基本ゲーム。商品画像や購入先は作品情報ページで確認できます。</p><a href="{u('games/coyote/')}">コヨーテの作品情報に戻る</a><a href="{JP}">出版社の製品案内とFAQ</a><a href="{RULES}">出版社公開の日本語説明書</a></footer>
</article>''', PATH, extra=f"<style>{CSS}</style>")
