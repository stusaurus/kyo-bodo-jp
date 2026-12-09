"""Original static conversation annotation for Oink Games' standard edition."""
PATH = "guides/rules/insider-game/"
JP = "https://oinkgames.com/ja/games/analog/insider/"
REMOTE = "https://note.com/oinkgames/n/ncd49801427bd"
LINES = (
    ("A", "食べ物ですか？", "いいえ", "候補を広く絞る"),
    ("B", "身支度に使いますか？", "はい", "使う場面が見える"),
    ("B", "靴を履くときに使いますか？", "はい", "用途が急に具体的になる"),
    ("C", "靴べらですか？", "正解", "前半が終わり、会話を振り返る"),
)


def render_insider_rules(shell, u, asset):
    turns = "".join(
        f'<li><span class="in-seat">{speaker}</span><div><b>{question}</b><span class="in-shift">{why}</span></div><strong>{reply}</strong></li>'
        for speaker, question, reply, why in LINES
    )
    return shell(
        "インサイダー・ゲームの遊び方｜答えを当てて、声を思い返す",
        "4〜8人、約15分、9歳以上。はい・いいえの質問でお題を当て、続けて正解を知っていた人を探すオインクゲームズ通常版を、架空の会話で紹介。",
        f"""
<style>
.in-dossier{{max-width:63rem;margin:auto;background:#fbf2e7;color:#362e38;border:1px solid #c8ac9e}}
.in-cover{{display:grid;grid-template-columns:1fr 1.08fr;align-items:center;gap:clamp(.8rem,2vw,1.9rem);padding:clamp(.85rem,4vw,2.5rem);background:#292239;color:#f7ebdb;border-bottom:4px solid #c88e80}}
.in-cover h1{{font-size:clamp(1.63rem,3.3vw,2.5rem);line-height:1.22;margin:.37em 0 .48em;color:#fff1db;overflow-wrap:anywhere}}.in-game-name{{display:inline-block;white-space:nowrap}}.in-cover h1 small{{display:block;font-size:.61em;font-weight:560;color:#f0baad}}
.in-kicker{{color:#ffcfa9;font-weight:780;letter-spacing:.12em;margin:0;font-size:.85rem}}.in-cover p:not(.in-kicker){{line-height:1.62;margin:.46rem 0}}.in-spec{{color:#fdc9a9;font-weight:760}}
.in-cover img{{display:block;width:100%;height:auto;max-height:370px;border:1px solid #b18280}}
.in-pages{{max-width:49rem;margin:auto;padding:clamp(.8rem,3vw,2.25rem)}}
.in-pages section{{scroll-margin-top:8rem}}.in-pages h2{{font-size:clamp(1.23rem,3.4vw,1.85rem);line-height:1.35;color:#4a2a43;margin:.6rem 0}}
.in-pages p,.in-pages li{{line-height:1.7}}.in-pages a{{color:#743554;text-underline-offset:.2em}}
.in-pages a:focus-visible,.in-route a:focus-visible{{outline:3px solid #713953;outline-offset:3px}}
.in-route{{display:flex;flex-wrap:wrap;gap:0 .8rem;background:#edddcb;padding:0 clamp(.8rem,4vw,2.4rem);border-bottom:1px solid #bfa699}}
.in-dossier .in-route a,.in-dossier .in-source a{{display:inline-flex;align-items:center;min-height:44px;color:#663052}}
.in-answer{{margin:1.25rem 0;border:1px solid #bc9a92;background:#fffcf4}}
.in-answer figcaption{{padding:.58rem .8rem;color:#fff0db;background:#60334d;font-weight:750}}
.in-transcript{{margin:0;padding:0;list-style:none}}
.in-transcript li{{display:grid;grid-template-columns:2.1rem minmax(0,1fr) auto;gap:.65rem;align-items:start;padding:.55rem .75rem;border-bottom:1px dashed #cbb4a0}}
.in-transcript li:last-child{{background:#f3e3c9}}
.in-seat{{display:grid;place-items:center;width:1.8rem;height:1.8rem;border-radius:50%;background:#efdbdf;color:#4e2649;font-weight:800}}
.in-transcript li strong{{color:#57364c}}.in-transcript li:last-child strong{{color:#705030}}.in-shift{{display:block;color:#5a4a55;font-size:.875rem}}
.in-lens{{margin:.6rem .75rem 1rem;border-left:3px double #945468;padding:.2rem .62rem;color:#4e3443}}
.in-roles{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.57rem;margin:1rem 0}}
.in-roles div{{padding:.48rem .62rem;border-top:3px solid #a96a79;background:#eedfce}}
.in-roles dt{{font-weight:800;color:#532d4a}}.in-roles dd{{margin:.2rem 0 0}}
.in-sep{{margin:1.45rem 0 0;padding-top:.5rem;border-top:1px solid #c6a99b}}
.in-source{{display:flex;flex-wrap:wrap;gap:0 .75rem}}
@media(max-width:760px){{.in-cover{{grid-template-columns:1fr;gap:.55rem}}.in-cover img{{max-height:225px;width:100%;object-fit:contain;background:#302439}}.in-cover h1{{font-size:clamp(1.54rem,6vw,2.05rem)}}.in-roles{{grid-template-columns:1fr}}.in-transcript li{{gap:.43rem;padding:.44rem .55rem}}}}
</style>
<article class="in-dossier">
<header class="in-cover"><div><p class="in-kicker">一つの答え、二つの謎</p><h1><span class="in-game-name">インサイダー・ゲーム</span><small>の遊び方</small></h1><p>さっきは助かったひと言。答えが出た途端、「どうしてあの人はそこまで分かった？」に変わります。</p><p class="in-spec">4〜8人・約15分・9歳以上</p></div>
<img class="in-roundtable" src="{asset('rules/insider-roundtable-echo.svg')}" width="900" height="620" decoding="async" alt="同じ円卓を囲む四人と中心の疑問符を描いたオリジナルの挿絵。商品やカードの図ではありません。"></header>
<nav class="in-route" aria-label="遊び方の目次"><a href="#in-replay">会話の図</a><a href="#in-roles">知っていること</a><a href="#in-vote">見破る場面</a></nav>
<div class="in-pages">
<section id="in-replay"><h2>答えに近づいた質問が、次の手がかり</h2>
<p>聞けるのは、マスターが「はい」か「いいえ」で答えられる質問です。答えを思いついた人は、制限時間5分のうちに声に出します。<strong>時間内に当てられないと、インサイダーも含め全員の負け。</strong></p>
<figure class="in-answer"><figcaption>図解：お題が「靴べら」だったときの架空の会話</figcaption>
<ol class="in-transcript" aria-label="発言、マスターの回答、次につながったこと">{turns}</ol>
<p class="in-lens"><strong>同じ質問に、二つの読み方。</strong> Bさんは答えを知っていて手がかりを渡した？ それとも前の答えから思いついただけ？ 質問が鋭いというだけで、正体は決まりません。</p></figure></section>
<section id="in-roles" class="in-sep"><h2>同じ卓でも、お題を知っている人は二人</h2>
<dl class="in-roles"><div><dt>マスター</dt><dd>お題を知り、質問に答える。役割は公開。</dd></div><div><dt>庶民</dt><dd>お題は知らない。答えを探し、正解後はインサイダーを見つける。</dd></div><div><dt>インサイダー</dt><dd>自分の役割とお題をひそかに知る。正解へ導きながら、自分だとバレないようにする。</dd></div></dl>
<p>マスターは役割を公開し、ほかの人は自分の役割を伏せます。お題はマスターが確認し、庶民に見えないようにインサイダーにも伝わる手順で始めます。本物の役割カードやお題カードの絵柄は使っていません。</p>
</section>
<section id="in-vote" class="in-sep"><h2>正解が出たら、答えより「誰が聞いたか」</h2>
<p>マスターを含め、全員でここまでの質問を振り返り、誰がインサイダーかを議論・投票します。見破ればマスターと庶民側、見破れなければインサイダーが勝ちます。卓で使う票の数え方などは同梱の説明書を確認してください。</p>
<p>約15分はプレイ全体の目安で、答えを探す時間は別に5分あります。この紹介は通常版のものです。「ブラック」や「マジカルインサイダー」の追加役割は含めません。</p>
<div class="in-source"><a href="{JP}">オインクゲームズ：通常版の公式情報</a><a href="{REMOTE}">版元による進行の補足（リモート版）</a><a href="{u('games/insider-game/')}">作品情報に戻る</a></div></section>
</div></article>""",
        PATH,
    )
