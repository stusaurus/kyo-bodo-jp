"""Static field-notebook diagrams, written and drawn independently for the JP base game."""
from html import escape
PATH = "guides/rules/codenames/"
JP = "https://hobbyjapan.games/codename/"
CGE = "https://www.czechgames.com/games/codenames"
HOW = "https://www.youtube.com/watch?v=9BSi6Gi3Bzo"
WORDS = ("湾", "煙突", "灯台", "地下", "朱色", "地図", "波止場", "銀貨", "列車", "窓", "潮風", "毛布", "劇場", "天秤", "氷", "切符", "合図", "砂", "門", "鍵", "木馬", "電球", "小麦", "時計", "塔")
KEY = "BRRNB RRNBN BRXNR BNRBB RNNRB".replace(" ", "")
assert {i: KEY.count(i) for i in 'RBNX'} == dict(R=9, B=8, N=7, X=1)
assert KEY[2] == KEY[6] == "R" and KEY[10] == "B"

def field():
    marks = {"R":("●","先手"), "B":("◆","後手"), "N":("・","一般人"), "X":("×","暗殺者")}
    a = "".join(f'<li>{escape(w)}</li>' for w in WORDS)
    b = "".join(f'<li class="cn-{x}" aria-label="{marks[x][1]}">{marks[x][0]}</li>' for x in KEY)
    return f'<div class="cn-split"><section><h3>全員が見る：言葉の盤面</h3><ol aria-label="言葉を並べた5行5列" class="cn-board">{a}</ol></section><section><h3>ヒント役だけが見る：正体</h3><ol aria-label="同じ位置に対応する5行5列のキー" class="cn-board keys">{b}</ol><p class="cn-legend">● 先手　◆ 後手　・一般人　× 暗殺者</p></section></div>'

ART = """<svg class="cn-art" viewBox="0 0 520 290" role="img" aria-labelledby="cn-art-title">
<title id="cn-art-title">夜の港。灯台と波止場の間を、ひと筋の通信の光がつなぐ</title>
<defs><linearGradient id="cn-dusk" x2="0" y2="1"><stop stop-color="#10181c"/><stop offset="1" stop-color="#3e5050"/></linearGradient><linearGradient id="cn-signal"><stop stop-color="#edb567" stop-opacity=".82"/><stop offset="1" stop-color="#f3c178" stop-opacity="0"/></linearGradient><pattern id="cn-paper" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 7L7 0" stroke="#fff1bf" stroke-opacity=".05"/></pattern></defs>
<path fill="url(#cn-dusk)" d="M0 0h520v290H0z"/><path fill="#d0ad6a" opacity=".42" d="M315 53a26 26 0 1 1 21 41 26 26 0 0 0-21-41Z"/>
<path d="M0 177 45 155 71 166 113 128 142 151 178 143 216 175 260 160 294 172 333 147 368 164 411 152 437 173 478 159 520 176v41H0z" fill="#27383a"/>
<path d="M0 200h520v90H0z" fill="#192b2e"/><path d="M0 213h520M183 222h175m-99 9h180m-414 8h111m12 15h169m96 10h73m-264 11h93" stroke="#728481" opacity=".31" stroke-width="2"/>
<path d="M121 62 504 105 280 134 123 80Z" fill="url(#cn-signal)"/>
<path d="M18 201 42 187 91 177h55l44 24-21 23H0Z" fill="#101a1d"/><path d="M91 184 103 90h40l10 94Z" fill="#dfd3ab"/><path d="M99 123h48l3 29H95z" fill="#96544a"/><path d="M98 87h50v8H98zM98 63l27-21 24 21z" fill="#121d1e"/><path d="M105 64h35v22h-35z" fill="#ffcf83"/><path d="M112 63v24m20-24v24" stroke="#80663c" stroke-width="3"/><path d="M117 172q8-13 16 0v12h-16Z" fill="#53605a"/>
<path d="M520 209H368l-56 22h208z" fill="#9d7d51"/><path d="M520 220H352l-40 11v12h208Z" fill="#443d30"/><path d="M356 229v24m38-27v22m66-25v23m42-25v24" stroke="#322f28" stroke-width="7"/><path d="M396 215h89l-12-12h-56zm9-15v-49h68v49z" fill="#14201f"/><path d="M392 151l43-21 48 21z" fill="#8a6142"/><path d="M415 166h16v15h-16zm33 0h16v15h-16z" fill="#f4bb65"/>
<path d="M127 89C180 120 289 176 427 164" stroke="#edc07c" stroke-width="2" stroke-dasharray="2 9" fill="none"/><circle cx="127" cy="78" r="30" fill="none" stroke="#e0a655" opacity=".6"/><circle cx="427" cy="170" r="26" fill="none" stroke="#e0a655" opacity=".6"/>
<path fill="url(#cn-paper)" d="M0 0h520v290H0z"/><path d="M20 23h45m-45 0v22m479-22h-45m45 0v22m-479 222h45m-45 0v-22m479 22h-45m45 0v-22" stroke="#ccaa70" opacity=".8" fill="none"/>
</svg>"""

STYLE = """
.cn{--paper:#f4ead2;--ink:#213431;--line:#b6a386;max-width:1090px;padding:0 clamp(10px,3.5vw,30px) 50px;margin:auto;color:var(--ink);line-height:1.73;font-size:1rem}
.cn *{box-sizing:border-box}.cn :is(h1,h2,h3,p,figure,ol,dl,dd){margin:0}.cn a{color:#3a5046;text-underline-offset:.24em}.cn a:focus-visible{outline:3px solid #7f492e;outline-offset:3px}
.cn-hero{background:var(--paper);border:1px solid var(--line);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);align-items:center}
.cn-copy{padding:clamp(16px,4vw,38px)}.cn-stamp{font-size:.79rem;letter-spacing:.12em;font-weight:800;color:#6a4b38}.cn h1{font-size:clamp(29px,4.6vw,59px);line-height:1.11;margin:7px 0 13px}.cn h1 span{display:inline-block}.cn-copy small{display:block;margin-top:12px}.cn-hero figure{background:#19292a;color:#fbefcf}.cn-art{width:100%;height:auto;display:block}.cn-hero figcaption{padding:7px 12px;font-size:.83rem}
.cn nav{display:flex;flex-wrap:wrap;gap:0 18px;border-bottom:2px solid var(--line);padding:0 7px}.cn nav a,.cn footer a{display:inline-flex;align-items:center;min-height:44px;font-weight:700}
.cn .cn-section{border-bottom:1px solid var(--line);padding:clamp(16px,4vw,30px) 4px;scroll-margin-top:12px}.cn h2{font-size:clamp(22px,3vw,39px);line-height:1.2;margin:4px 0 12px}.cn h3{font-size:1rem}.cn p+p{margin-top:8px}
.cn-split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(9px,2vw,22px);margin-top:12px;padding:clamp(8px,2vw,18px);background:#e6dfca;border:1px solid var(--line)}
.cn-board{list-style:none;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:3px;margin-top:6px!important}.cn-board li{min-height:2.3em;display:grid;place-items:center;background:#fcf4e0;border:1px solid #ab9d80;font-size:clamp(12px,2.5vw,17px);font-weight:700}.cn .keys li{color:#fff}.cn .keys .cn-R{background:#8d413a}.cn .keys .cn-B{background:#34596b}.cn .keys .cn-N{background:#f4e9cc;color:#342d22}.cn .keys .cn-X{background:#252625}.cn-legend{font-size:.82rem;margin-top:6px!important}
.cn-wire{margin:12px 0!important;padding:15px;border:1px solid #a28354;border-left:5px solid #a28354;background:#f4ead2}.cn-wire figcaption{font-weight:850;letter-spacing:.035em}.cn-wire ol{padding-left:1.55em;margin-top:8px}
.cn-results{margin-top:8px!important;display:grid;grid-template-columns:auto 1fr;gap:0 10px}.cn-results dt,.cn-results dd{padding:6px 0;border-bottom:1px dotted #b4a88f}.cn-results dt{font-weight:800}
.cn footer{padding:18px 4px 0}.cn footer a{margin-right:16px}
@media(max-width:665px){.cn-hero,.cn-split{grid-template-columns:1fr}.cn h1{max-width:none}.cn-board li{min-height:30px}}
"""

def render_codenames_rules(shell, u, asset):
    return shell("コードネームの遊び方｜ヒント1語で味方を探す",
        "『コードネーム』2025年日本語版の基本のチーム戦。5×5の準備、ヒントの数字、手番と勝敗をオリジナル図で解説。",
        f"""<article class="cn"><header class="cn-hero"><div class="cn-copy"><p class="cn-stamp">港からの通信 ／ 2025年日本語版</p><h1><span>コードネーム</span><span>の遊び方</span></h1><p>言えるのは<strong>ヒント1語と数字だけ</strong>。同じ言葉を見て、味方が何を連想するか。先に味方のエージェント全員を見つけるチーム戦です。</p><small>このガイドは4人以上で遊ぶ基本の対戦を説明します。</small></div><figure>{ART}<figcaption>「港、2」から思い浮かべるものは？ 説明用のオリジナルイラストです。</figcaption></figure></header>
<nav aria-label="このページの目次"><a href="#cn-start">準備と役割</a><a href="#cn-turn">手番の例</a><a href="#cn-win">勝敗と注意点</a></nav>
<section class="cn-section" id="cn-start"><p class="cn-stamp">01 ／ 配置</p><h2>全員が同じ25語を見る。正体を知るのは2人だけ</h2><p>2チームに分かれ、それぞれからヒント役（スパイマスター）を1人選びます。言葉の札25枚を5行5列に並べます。両チームのヒント役は並んで座り、札と同じ向きに置いたキーカードを、答える人に見せず共有します。</p><p>キーカードの指定で先手を決めます。先手は味方9枚、後手は8枚。残りは一般人7枚と暗殺者1枚です。下図は位置の対応を見せる独自例で、正規の札・キーの画像ではありません。</p>{field()}</section>
<section class="cn-section" id="cn-turn"><p class="cn-stamp">02 ／ 通信</p><h2>「港、2」なら、2つの言葉につながる合図</h2><p>ヒント役は味方の言葉に関係する1語と、そのヒントに結びつけた枚数を伝えます。チームは相談して、言葉を1枚ずつ指して答えます。味方だったら続けるか、そこでやめるかを選べます。</p><figure class="cn-wire"><figcaption>先手の例：ヒントは「港」、数字は2</figcaption><ol><li>「灯台」を選ぶ。味方なので、札を味方の印で覆う。</li><li>「波止場」も味方。ここで手番を終えてもいい。</li><li>まだ以前のヒントで当てたい札があるなら、もう1枚だけ答えられる。「潮風」も港を連想させるけれど、この盤面では相手の札。</li></ol></figure><p><strong>回答の上限は、通常は数字＋1。</strong>数字が2でも、2回の回答が必須ではありません。ただし最初の1回は答えます。ヒント役は相づち・視線・指さしで正体を教えません。</p></section>
<section class="cn-section" id="cn-win"><p class="cn-stamp">03 ／ 決着</p><h2>外したときこそ、どの札だったかが大事</h2><dl class="cn-results"><dt>味方</dt><dd>味方の印で覆う。全員ならそのチームの勝ち。</dd><dt>一般人</dt><dd>一般人の印で覆い、手番を交代する。</dd><dt>相手</dt><dd>相手の印で覆い、手番を交代する。相手の最後の1枚なら相手が勝つ。</dd><dt>暗殺者</dt><dd>選んだチームが即座に負ける。</dd></dl><p>場に残っている言葉そのものをヒントにしません。最初は言葉の意味でつながる、わかりやすい一語から。細かなヒントの扱いと少人数ルールは同梱の説明書を確認してください。</p></section>
<footer><p>『デュエット』『ピクチャーズ』ではなく通常版です。日本語版の仕様と、版元の基本の遊び方を参考にしています。</p><a href="{u('games/codenames/')}">作品ページへ戻る</a><a href="{JP}">ホビージャパンの日本語版案内</a><a href="{CGE}">版元の案内（英語）</a><a href="{HOW}">版元の遊び方動画（英語）</a></footer></article>""", PATH, extra=f"<style>{STYLE}</style>")
