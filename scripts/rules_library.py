"""Editorial directory of guides already verified to be live, not every Draft route."""

PATH = "guides/rules/"
ENTRY_STYLE = """<style>
/* Guide shelf entry: an ordinary link, not a new catalog filter or hero. */
.steps-action .rules-library-entry,.catalog-shelf-caption .rules-library-entry{display:inline-flex;min-height:44px;align-items:center;gap:.3em;color:#853e2e;text-underline-offset:.22em}
.steps-action .rules-library-entry{margin-inline-start:clamp(0px,2vw,22px)}
.catalog-shelf-caption:has(.rules-library-entry){flex-wrap:wrap}
.catalog-shelf-caption .rules-library-entry{font-size:.88rem;margin-inline-start:auto}
@media(max-width:580px){.steps-action .rules-library-entry{margin-inline-start:0}.catalog-shelf-caption .rules-library-entry{margin-inline-start:0}}
</style>"""
FEATURE = (
    "coyote",
    "自分の数字だけが見えない",
    "全員の数字を足すといくつになりそう？ 宣言するか見破るかを図でつかみます。",
)
# Deliberately explicit: an installed renderer can still be a gated Draft.
GROUPS = (
    ("read", "相手の一手を読む", "カードを出す順番や、ここで勝負するかを考える。",
        (("6nimmt", "数字を置く列が決まり、6枚目を置いた人が引き取る。"),
         ("scout", "手札の並びを変えず、ひとまとまりを出すか、場の端から1枚取る。"),
         ("love-letter", "1枚引いて1枚使う。相手の手札を絞りながら最後まで残る。"),
         ("lama", "同じ数字か次の数字。降りると手札が失点になる。"))),
    ("make", "自分の場を組み立てる", "置く順番や空き場所が、あとでひびく。",
        (("lost-cities", "遠征を始めると費用がかかる。伸ばせる列を見きわめる。"),
         ("patchwork", "布を選んで空きを埋める。使う時間で次の手番が変わる。"))),
    ("together", "同じゴールに向かう", "相談できることと、言わずに伝えることを知る。",
        (("bandido", "みんなでトンネルをつなぎ、出口を全部ふさぐ。"),
         ("the-game", "4つの山に出し切る。差がちょうど10なら逆向きにも出せる。"),
         ("the-mind", "手番を決めず、声をかけずに小さい数字からそろえる。"),
         ("ito", "数字の代わりに例えを伝え、みんなで小さい順に並べる。"))),
)
VERIFIED_GUIDES = (FEATURE[0], *(k for _, _, _, rows in GROUPS for k, _ in rows))

CSS = """
.rules-library{--ink:#26251f;--rust:#963f2f;--hair:#d6c7ad;max-width:1140px;margin:0 auto;padding:0 clamp(13px,4vw,38px) 49px;color:var(--ink)}
.rules-library *{box-sizing:border-box}.rules-library a{color:inherit}.rules-library a:focus-visible{outline:3px solid #874722;outline-offset:3px}.rules-library :is(p,h1,h2,h3,ul){margin:0}
.rules-library .lib-breadcrumb{padding:12px 0;font-size:.82rem}.rules-library .lib-breadcrumb a{color:#682f2a}.rules-library .lib-title{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:end;gap:15px;padding:14px 0 18px;border-top:1px solid var(--hair);border-bottom:3px double #bb9a6d}.rules-library .lib-strap{font-weight:840;font-size:.77rem;letter-spacing:.11em;color:#7a3729}
.rules-library h1{font-size:clamp(30px,5.9vw,74px);line-height:1.12;letter-spacing:-.035em;margin:5px 0 8px}.rules-library .lib-title p:last-child{font-size:clamp(.94rem,1.7vw,1.13rem);line-height:1.55}.lib-stamp{border-left:1px solid #bd9d71;color:#773529;padding:0 12px;font-size:.79rem;text-align:center;font-weight:800}.lib-stamp b{display:block;font-family:Georgia,serif;font-size:clamp(28px,5vw,53px);line-height:1.09}
.rules-library .lib-nav{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;margin:13px 0 18px;padding:0}.rules-library .lib-nav a{display:grid;align-content:center;min-height:45px;padding:4px;text-align:center;font-size:.86rem;font-weight:760;text-decoration:none;border:1px solid #d0b893;border-radius:4px;color:#5d312a;background:#f8edda}.rules-library .lib-nav a:nth-child(3){display:grid}
.rules-library .lib-feature{display:grid;grid-template-columns:1.25fr 1fr;min-height:245px;background:#2d211e;border-radius:9px;overflow:hidden;color:#fff5df;text-decoration:none}.lib-feature picture{display:block;min-width:0}.lib-feature img{display:block;width:100%;height:100%;max-height:350px;object-fit:cover;object-position:center 48%;background:#5b3d32}.lib-feature-copy{padding:clamp(15px,4.3vw,40px);align-self:center}.rules-library .lib-feature .lib-strap{color:#ffc895}.rules-library .lib-feature h2{font-size:clamp(24px,4vw,46px);line-height:1.2;margin:5px 0 8px}.rules-library .lib-feature p{font-size:.97rem;line-height:1.52}.rules-library .lib-feature em{display:inline-block;margin-top:11px;color:#ffd3a5;font-style:normal;font-weight:800}
.rules-library .lib-groups{display:grid;grid-template-columns:1fr 1fr;gap:clamp(14px,3vw,36px);margin:25px 0 0;align-items:start}.lib-group{scroll-margin-top:12px;border-top:2px solid #964633;background:#fcf5e9;padding:11px 13px 4px}.rules-library .lib-group h2{font-size:clamp(22px,3.2vw,35px);line-height:1.25;margin:3px 0 4px}.rules-library .lib-group>p{font-size:.90rem;line-height:1.44;margin-bottom:9px}.lib-group:last-child{grid-column:1/-1}.lib-group:last-child ul{display:grid;grid-template-columns:1fr 1fr;column-gap:18px}
.rules-library .lib-group ul{list-style:none;padding:0}.rules-library .lib-group li{border-top:1px solid #ddcdb2}.rules-library .lib-row{display:grid;grid-template-columns:minmax(0,1fr) auto;min-height:53px;padding:8px 2px;gap:7px;text-decoration:none;align-items:center}.rules-library .lib-row h3{font-size:1.02rem;line-height:1.35;color:#482b25}.rules-library .lib-row p{font-size:.85rem;line-height:1.44;margin-top:2px;color:#51463d}.rules-library .lib-row>span{font-size:1.15rem;color:#833926}.rules-library .lib-row:hover h3,.rules-library .lib-feature:hover h2{text-decoration:underline;text-underline-offset:.16em}
.rules-library .lib-return{display:flex;flex-wrap:wrap;gap:10px 19px;border-top:1px solid var(--hair);margin-top:20px;padding-top:8px}.rules-library .lib-return a{display:inline-flex;align-items:center;min-height:44px;text-underline-offset:.25em;color:#74342a;font-weight:720}
@media(max-width:680px){.rules-library .lib-title{gap:4px}.lib-stamp{padding:0 6px}.rules-library .lib-nav{grid-template-columns:1fr 1fr}.rules-library .lib-feature{grid-template-columns:1fr;min-height:0}.lib-feature img{object-fit:cover;height:clamp(123px,44vw,250px)}.lib-feature-copy{padding:13px 14px 16px}.rules-library .lib-groups,.lib-group:last-child ul{grid-template-columns:1fr}.lib-group:last-child{grid-column:auto}.rules-library .lib-groups{margin-top:18px}}
"""

def render_rules_library(shell, u, asset, e, guides, games):
    assert len(VERIFIED_GUIDES) == len(set(VERIFIED_GUIDES))
    assert all(g in guides and g in games for g in VERIFIED_GUIDES)
    key, hook, summary = FEATURE
    rows = ''.join(
        f'<section class="lib-group" id="lib-{group}" aria-labelledby="lib-title-{group}">'
        f'<p class="lib-strap">PLAY / 0{i}</p><h2 id="lib-title-{group}">{e(title)}</h2><p>{e(intro)}</p><ul>'
        + ''.join(f'<li><a class="lib-row" data-rules-slug="{e(gid)}" href="{u(guides[gid])}">'
                  f'<div><h3>{e(games[gid]["title"])}</h3><p>{e(copy)}</p></div>'
                  '<span aria-hidden="true">→</span></a></li>' for gid, copy in titles)
        + '</ul></section>' for i, (group, title, intro, titles) in enumerate(GROUPS, 1))
    toc = ''.join(f'<a href="#lib-{group}">{e(title)}</a>' for group, title, _, _ in GROUPS)
    body = f'''<article class="rules-library">
<p class="lib-breadcrumb"><a href="{u()}">ホーム</a> / 遊び方を詳しく</p>
<header class="lib-title"><div><p class="lib-strap">THE RULES LIBRARY</p><h1>遊び方の図解棚</h1>
<p>箱を開けたら、何をする？ 準備から最初の一手、勝ち方まで、作品ごとの図で読めます。</p></div><div class="lib-stamp"><b>{len(VERIFIED_GUIDES)}</b>作品</div></header>
<nav class="lib-nav" aria-label="遊び方の図解を選ぶ"><a href="#lib-feature">コヨーテ</a>{toc}</nav>
<a id="lib-feature" class="lib-feature" data-rules-slug="{e(key)}" href="{u(guides[key])}">
<picture><source media="(max-width:680px)" srcset="{asset('rules-coyote-editorial-640.webp')}"><img src="{asset('rules-coyote-editorial-1120.webp')}" width="1120" height="747" fetchpriority="high" decoding="async" alt=""></picture>
<div class="lib-feature-copy"><p class="lib-strap">駆け引きの一手 / {e(games[key]["title"])}</p><h2>{e(hook)}</h2><p>{e(summary)}</p><em>コヨーテの遊び方へ <span aria-hidden="true">→</span></em></div></a>
<div class="lib-groups">{rows}</div>
<nav class="lib-return" aria-label="作品を探す"><a href="{u('games/')}">作品一覧へ</a><a href="{u('scenes/')}">遊ぶ相手・場面から選ぶ</a></nav>
</article>'''
    return shell("ボードゲームの遊び方の図解棚",
                 "コヨーテ、パッチワーク、バンディドなどのボードゲームの詳しい遊び方。準備から最初の一手と勝ち方まで、作品ごとの図解へ。",
                 body, PATH, extra=f'<style>{CSS}</style>')
