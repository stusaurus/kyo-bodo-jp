"""Original editorial flight strip; does not recreate the board or run a game."""
PATH = "guides/rules/sky-team/"
JP = "https://sugorokuya.jp/p/sky-team"
RULES = "https://www.scorpionmasque.com/sites/scorpionmasque.com/files/st_rules01_en_06jun2023.pdf"


def render_sky_team_rules(shell, u, asset):
    return shell("スカイチームの遊び方｜会話を止め、二人で着陸する",
        "日本語版スカイチームの遊び方。機長と副操縦士の役割、相談の区切り、出目の差と合計、初回のモントリオール着陸を図解。", f"""
<style>
.st-log{{max-width:67rem;margin:auto;background:#eff1ef;color:#14283a;border:1px solid #92a5a7}}
.st-mast{{display:grid;grid-template:1fr / minmax(0,1fr) minmax(0,1.17fr);align-items:stretch;background:#123645;color:#effcfb}}
.st-lead{{padding:clamp(1rem,5vw,3.6rem);align-self:center}}.st-lead h1{{font-size:clamp(1.75rem,4.2vw,3.5rem);line-height:1.19;color:#fff;margin:.45rem 0 1rem}}
.st-lead h1 span{{display:block;font-size:.53em;margin-top:.3rem}}.st-kicker{{font-size:.81rem;color:#c1e9e8;letter-spacing:.105em;font-weight:850}}
.st-approach{{width:100%;height:100%;min-height:0;object-fit:cover;display:block}}
.st-meta{{color:#e1f2f2;font-weight:750}}.st-nav{{padding:0 clamp(.8rem,3vw,2.4rem);display:flex;flex-wrap:wrap;gap:0 1.1rem;background:#b8d7d4;border-top:1px solid #6e9696}}
.st-log a{{color:#163f69;text-decoration:underline;text-underline-offset:.19em}}.st-log a:focus-visible{{outline:3px solid #923703;outline-offset:2px}}
.st-nav a:nth-child(n),.st-sources a{{display:inline-flex;min-height:44px;align-items:center}}.st-content{{padding:clamp(.8rem,4vw,2.9rem);max-width:50rem;margin:auto}}
.st-content section{{scroll-margin-top:7rem}}.st-content h2{{color:#172d3b;font-size:clamp(1.19rem,3.5vw,2rem);line-height:1.34}}
.st-content p,.st-content li{{line-height:1.75}}.st-chron{{list-style:none;padding:0;display:grid;gap:.6rem;grid-template-columns:repeat(3,minmax(0,1fr))}}
.st-chron li{{border-top:3px solid #4a7779;background:#f8fbfa;padding:.65rem .8rem;color:#1e3542}}.st-chron b{{display:block}}
.st-compare{{border-radius:.45rem;margin:1rem 0;background:#163344;color:#f3faff;padding:clamp(.75rem,3vw,1.65rem)}}
.st-compare figcaption{{color:#bedadc}}.st-pair{{display:flex;gap:.55rem;flex-wrap:wrap;padding:.6rem 0}}
.st-pair span{{display:inline-flex;align-items:center;gap:.42rem;padding:.32rem .65rem;border-radius:.3rem;color:#102635;background:#c0e4f8;font-weight:800}}
.st-pair span+span{{background:#ffd8b3}}.st-pair b{{font-size:1.28rem}}.st-cards{{display:grid;gap:.65rem;grid-template-columns:1fr 1fr}}
.st-cards div{{min-width:0;background:#234858;padding:.65rem .85rem;border-top:3px solid #a9d7c6}}.st-cards p{{margin:.32rem 0}}
.st-sources{{display:flex;gap:0 1.2rem;flex-wrap:wrap;border-top:1px solid #9cb2ae}}
@media(max-width:640px){{.st-mast{{display:flex;flex-direction:column-reverse}}.st-approach{{height:auto;aspect-ratio:2/1}}.st-chron,.st-cards{{grid-template-columns:1fr}}}}
</style>
<article class="st-log">
<header class="st-mast"><div class="st-lead"><p class="st-kicker">モントリオール・夜明けの進入記録</p><h1>スカイチーム<span>の遊び方</span></h1><p>声を止めたあと、相手が置く一個が合図になる。</p><p class="st-meta">日本語版・2人専用・20分・12歳以上</p></div>
<img class="st-approach" src="{asset('rules/sky-team-dawn-approach.svg')}" width="960" height="480" decoding="async" alt="朝もやの水辺に伸びる滑走路と、前方へ続く誘導灯を描いたオリジナルのイラスト。実物のコンポーネントや商品画像ではありません。"></header>
<nav class="st-nav" aria-label="遊び方の目次"><a href="#st-round">相談と手番</a><a href="#st-example">差と合計の図</a><a href="#st-landing">着陸の条件</a></nav>
<div class="st-content"><section id="st-round"><h2>先に方針をそろえ、振ったあとは話さない</h2>
<p>機長と副操縦士が協力して飛行機を着陸させるゲームです。まずは説明書でモントリオールの基本シナリオを準備。機体を水平にして、高度を6,000フィートに合わせ、進入経路に必要な飛行機コマを置きます。機長は青、副操縦士は橙のダイスを4個ずつ持ちます。</p>
<ol class="st-chron"><li><b>01 方針を話す</b>「進路を空けよう」など目標を話せます。どの出目をどこに置くかは振る前でも相談できません。</li><li><b>02 振って交互に置く</b>それぞれついたての裏で振り、ルールの誤りの訂正を除いて会話はなし。先手は高度の表示に従い、色と数字の条件に合う空き枠へ1個ずつ置きます。</li><li><b>03 次の高度へ</b>全7ラウンド。毎ラウンド、二人とも傾きとエンジンに1個ずつ必ず置きます。この二つを先に置く必要はありません。8個置き終えたら会話を再開し、高度を1段下げてダイスを回収します。</li></ol></section>
<section id="st-example"><h2>同じ「4と2」で、傾きなら差、エンジンなら合計</h2>
<figure class="st-compare"><figcaption>基本シナリオの初期マーカー位置を使った、別々の配置例です。部品の絵ではなく数字で比較します。</figcaption>
<div class="st-pair"><span>機長 <b>4</b></span><span>副操縦士 <b>2</b></span></div>
<div class="st-cards"><div><strong>傾きに置いた場合</strong><p>4−2＝2。機長側に2目盛り傾きます。同じ目を置いた場合はその時点の傾きを保ち、水平に戻るわけではありません。</p></div>
<div><strong>エンジンに置いた場合</strong><p>4＋2＝6。基本シナリオの初期マーカーの間なので、着陸前の通常ラウンドなら経路を1マス進めます。</p></div></div></figure>
<p>残りのダイスでは、無線で進路の飛行機コマを取り除く、機長が車輪やブレーキを操作する、副操縦士が順にフラップを出す、といった選択があります。同じエンジンの合計でも、車輪やフラップを出してマーカーが動けば、進む距離は変わります。</p><p>相手が「4」を置いた瞬間に、自分の「2」を使う意味が変わります。傾きを残すか、速度をそろえるか。相手の手元は見えなくても、盤に残った一手が次の判断材料です。</p></section>
<section id="st-landing"><h2>滑走路に届くだけでは勝てない</h2><p>最終ラウンドを迎える時点で滑走路に到達している必要があります。早く着いたときは、それ以上進まずに高度が下がるのを待てます。空港を通り過ぎたり、最終ラウンドまでに間に合わなかったりすると失敗です。</p>
<p>最後に進入経路の飛行機コマが残らず、フラップと車輪をすべて展開し、機体が水平なら着陸に近づきます。さらに最終ラウンドのエンジン合計が、2個目を置いた時点のブレーキの目盛りより小さければ勝利。最終ラウンドは通常の進み方ではなく、ブレーキと比較します。</p>
<div class="st-sources"><a href="{JP}">すごろくや：日本語版の作品情報</a><a href="{RULES}">原版の基本ルール（英語PDF）</a><a href="{u('games/sky-team/')}">作品情報に戻る</a></div></section></div></article>""", PATH)
