from pathlib import Path

PATH = "guides/rules/geistesblitz/"
ART = (Path(__file__).resolve().parent.parent / "assets" / "rules-geistesblitz-loft.svg").read_text().replace("<svg ", '<svg class="gb-art" ', 1)
RULES = "https://pim.simba-dickie.com/Product/Zoch/Young%20%26%20Wild/601129800%20Geistesblitz/099%20Middleware%20%28Import%20only%29/601129800_Geistesblitz_Rules-online_DE-EN-FR-IT.pdf"
JP = "https://www.mobius-games.co.jp/Zoch/GeistersBlitz.html"

GLYPHS = {
 "mouse": '<circle cx="8" cy="8" r="3"/><circle cx="14" cy="7" r="2.5"/><path d="M6 12q4-6 11-2l6 3-5 4H9q-3 1-5 0"/><circle cx="17" cy="12" r="1" fill="#26243a"/>',
 "book": '<path d="M12 5C9 3 5 4 2 5v13c5-2 8-2 10 0 3-2 6-2 10 0V5c-4-2-7-1-10 0zm0 0v12" fill-rule="evenodd"/>',
 "chair": '<path d="M7 12V5q0-2 3-2h5q3 0 3 2v7c4-2 6 0 5 3l-2 5H5l-2-5c-1-3 1-5 4-3Z"/><path d="M7 20v3m12-3v3" fill="none" stroke="#29233a" stroke-width="1.5"/>',
}
def exposure(label, kind, color):
    return f'<span><svg aria-hidden="true" viewBox="0 0 24 24" style="--gb-icon:{color}">{GLYPHS[kind]}</svg>{label}</span>'

def render_geistesblitz_rules(shell, u, asset):
    body = """
<style>
.gb{--night:#22223b;--paper:#fcf8f0;--ink:#25243c;--plum:#663f58;--line:#ccbccc;--accent:#eac889;width:min(1050px,calc(100% - 28px));margin:auto;color:var(--ink)}
.gb :is(h1,h2,h3,p){margin:0}
.gb h1{color:#ffedcf;font-size:clamp(2.1rem,5.7vw,3.9rem);letter-spacing:-.035em;line-height:1.12}
.gb h2{font-size:clamp(1.28rem,3.4vw,2rem);line-height:1.25;color:#27273d}
.gb p,.gb li{font-size:.96rem;line-height:1.75}
.gb .gb-kicker{font-size:.75rem;letter-spacing:.1em;text-transform:uppercase;font-weight:760}
.gb-hero{display:grid;grid-template-columns:1fr 1.06fr;align-items:center;overflow:hidden;background:var(--night);border-radius:16px;color:#f7eadb}
.gb-hero section{padding:clamp(20px,4vw,42px)}
.gb-hero section p{margin-top:9px}
.gb-art{display:block;width:100%;height:auto}
.gb nav.gb-toc{display:flex;flex-wrap:wrap;gap:6px 12px;padding:13px 2px;border-bottom:1px solid var(--line)}
.gb-toc a,.gb-foot a{color:#5a3250;text-decoration-thickness:1px;text-underline-offset:.24em}
.gb .gb-toc a{display:inline-flex;align-items:center;min-height:44px;font-size:.86rem;font-weight:720}
.gb-step{padding:clamp(18px,4vw,34px) 0;border-bottom:1px solid var(--line);scroll-margin-top:20px}
.gb-step .gb-kicker{color:#6c4159;margin-bottom:6px}
.gb-step p{margin-top:9px}
.gb-strip{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:7px;padding:0;list-style:none;margin:14px 0 0}
.gb-strip li{min-width:0;display:grid;align-content:start;justify-items:center;gap:4px;padding:8px 3px;text-align:center;background:#f6eddf;border:1px solid #d5bdb9;border-radius:9px;font-size:.81rem;font-weight:730}
.gb-swatch{width:24px;height:16px;background:var(--swatch);border:1px solid #3d3748;border-radius:7px}
.gb-flow{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:13px}
.gb-flow article{min-width:0;padding:14px;background:#f0e7ec;border:1px solid #cdb8c7;border-radius:12px}
.gb-flow article h3{font-size:1.04rem;color:#4c2846}
.gb-example{border:1px solid #c5b2c4;border-radius:13px;overflow:hidden;margin:16px 0;background:#fffaf0}
.gb-example header{display:flex;gap:9px;align-items:center;padding:11px 13px;background:#342844;color:#ffedd5;font-weight:740}
.gb-example .gb-example-body{padding:13px}
.gb-example .gb-exposure{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.gb-exposure span{display:inline-flex;align-items:center;gap:6px;border:1px dashed #8d6986;background:#f1e6eb;color:#4f2b48;border-radius:30px;font-size:.86rem;font-weight:700;padding:6px 10px}
.gb-exposure svg{width:22px;height:22px;fill:var(--gb-icon);stroke:#322840;stroke-width:.8;flex:none}
.gb-ruling{padding:8px 11px;background:#e5eddf;color:#294631;border:1px solid #bdcbb2;border-radius:8px;font-weight:760}
.gb-cross{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;padding:0;list-style:none;margin:12px 0}
.gb-cross li{padding:6px 8px;border:1px solid #d5c3ca;border-radius:6px;font-size:.86rem;background:#f3ebe9}
.gb-foot{padding:18px 0;display:flex;flex-wrap:wrap;gap:8px 13px}.gb-foot p{flex:1 0 100%;font-size:.88rem}
@media(max-width:700px){.gb-h1-tail{display:block}.gb-hero{grid-template-columns:1fr}.gb-hero section{padding:19px 17px}.gb-flow{grid-template-columns:1fr}.gb-strip{grid-template-columns:repeat(3,minmax(0,1fr))}}
</style>
<article class="gb">
<header class="gb-hero"><section><p class="gb-kicker">夜の写真室 / 日本語通常版</p><h1>おばけキャッチ<span class="gb-h1-tail">の遊び方</span></h1><p>同じものを取ると思ったら、次の写真では「ないもの」を探す。切り替えの速さが勝負になる、観察と反射神経のゲームです。</p><p>2〜8人・8歳以上</p></section>__ART__</header>
<nav class="gb-toc" aria-label="遊び方の目次"><a href="#gb-setup">準備</a><a href="#gb-switch">2つの判断</a><a href="#gb-compare">見分ける例</a><a href="#gb-finish">間違いと勝敗</a></nav>
<section class="gb-step" id="gb-setup"><p class="gb-kicker">01 / 準備</p><h2>机の真ん中に、色の決まった5つのコマ</h2><ul class="gb-strip">
<li><i class="gb-swatch" style="--swatch:#fff" aria-hidden="true"></i>白いおばけ</li><li><i class="gb-swatch" style="--swatch:#969298" aria-hidden="true"></i>灰色のネズミ</li><li><i class="gb-swatch" style="--swatch:#bb3c4a" aria-hidden="true"></i>赤いいす</li><li><i class="gb-swatch" style="--swatch:#438154" aria-hidden="true"></i>緑のボトル</li><li><i class="gb-swatch" style="--swatch:#4067a7" aria-hidden="true"></i>青い本</li></ul>
<p>5つのコマを全員が届くように並べ、60枚のカードはよく混ぜて裏向きの山札にします。</p></section>
<section class="gb-step" id="gb-switch"><p class="gb-kicker">02 / 判断の切り替え</p><h2>写真をめくったら、まず「色も形も同じ？」</h2><p>カードを1枚、全員に同時に見えるようにめくります。写っているのは2つのもの。全員が同時に判断します。</p>
<div class="gb-flow"><article><h3>両方同じ → そのコマ</h3><p>形も色も本来のコマと一致するものが写っていれば、それを1つ取ります。</p></article><article><h3>一致なし → 色も形もないコマ</h3><p>写真にある2つの形と2つの色を別々に除きます。本来の形も色も写真に出ていないコマが、取る1つです。</p></article></div></section>
<section class="gb-step" id="gb-compare"><p class="gb-kicker">03 / 2枚を見比べる</p><h2>形だけ似ていても、取るものとは限らない</h2>
<div class="gb-example"><header>例1：一致するものがある</header><div class="gb-example-body"><div class="gb-exposure" aria-label="写真の内容">__PAIR1__</div><p>青い本のコマは、写真では赤いので一致しません。ネズミは形も色も一致します。</p><p class="gb-ruling">取るのは灰色のネズミ。</p></div></div>
<div class="gb-example"><header>例2：一致するものがない</header><div class="gb-example-body"><div class="gb-exposure" aria-label="写真の内容">__PAIR2__</div>
<ul class="gb-cross"><li>赤いいす：形が出ている</li><li>灰色のネズミ：形が出ている</li><li>緑のボトル：色が出ている</li><li>白いおばけ：色が出ている</li></ul>
<p class="gb-ruling">取るのは青い本。青も、本の形も、写真にありません。</p></div></div></section>
<section class="gb-step" id="gb-finish"><p class="gb-kicker">04 / 手番と終了</p><h2>一人につき1回。正しく取った人がカードを獲得</h2><p>片手でコマを1つだけ取ります。正しいコマを最初に取った人が、めくったカードを受け取り、次のカードをめくります。間違えた人は、すでに獲得したカードがあれば1枚を正解者に渡します。</p><p>山札を使い切ったら終了。手元のカードが最も多い人が勝ちです。ここでは、基本の「つかむ」ルールだけを説明しています。</p></section>
<footer class="gb-foot"><p>対象はメビウスゲームズの通常日本語版。『おばけキャッチ2』『ジュニア』『名人技』などは別ルールです。写真室と説明図はこのページ用。製品のカード画像は掲載していません。</p><a href="__GAME__">作品情報へ戻る</a><a href="__JP__">メビウスゲームズの案内</a><a href="__RULES__">Zochのルールブック</a></footer>
</article>
""".replace("__ART__", ART).replace("__GAME__", u("games/geistesblitz/")).replace("__JP__", JP).replace("__RULES__", RULES).replace("__PAIR1__", exposure("灰色のネズミ","mouse","#a49fac")+exposure("赤い本","book","#c15158")).replace("__PAIR2__", exposure("緑のいす","chair","#538965")+exposure("白いネズミ","mouse","#fff8ea"))
    return shell("おばけキャッチの遊び方｜色と形の2つの判断を図解｜きょうボド",
                 "通常日本語版のおばけキャッチ。5つのコマ、色と形が合う場合と合わない場合、間違いと勝敗を例で解説。", body, PATH)
