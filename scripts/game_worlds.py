"""Original editorial illustrations; not game components, artwork or playable reproductions.

Each approved title has its own authored composition, typography and action motifs.
Do not fill unreviewed titles with automatically generated generic worlds.
"""
from html import escape
from scripts.patchwork_world import ART as PATCHWORK_ART, ICONS as PATCHWORK_ICONS, MOTIFS as PATCHWORK_MOTIFS, field_notes as patchwork_field_notes

WORLDS = {
    "lost-cities": {
        "label": "遠征日誌",
        "tagline": "この色の遠征を、始めるなら今？",
        "motifs": ("置くか、手放すか", "低い数には戻れない", "遠征ごとに収支を比べる"),
        "icons": (
            '<path d="M18 50h27m0 0 30-23m-30 23 30 23" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="20" cy="50" r="9" fill="#f7dfad" stroke="currentColor" stroke-width="2"/><path d="M82 26h20m-20 47h20" stroke="currentColor" stroke-width="3"/><circle cx="78" cy="26" r="5" fill="currentColor"/><circle cx="78" cy="73" r="5" fill="currentColor"/>',
            '<path d="M17 71q24-4 44-25t40-21" fill="none" stroke="currentColor" stroke-width="2" stroke-dasharray="4 4"/><g fill="#f5dfad" stroke="currentColor" stroke-width="1.5"><circle cx="23" cy="67" r="14"/><circle cx="60" cy="47" r="14"/><circle cx="98" cy="26" r="14"/></g><g fill="currentColor" font-family="sans-serif" font-weight="700" font-size="15" text-anchor="middle"><text x="23" y="72">3</text><text x="60" y="52">6</text><text x="98" y="31">9</text></g>',
            '<path d="M20 62h81m-41 0v18M41 82h38M33 62l-12-18h24Zm54 0L75 44h24Z" fill="none" stroke="currentColor" stroke-width="2.3"/><g fill="currentColor" font-family="sans-serif" font-weight="700" font-size="13" text-anchor="middle"><text x="32" y="35">18</text><text x="87" y="35">−20</text></g>',
        ),
        "art": ('<picture class="lc-river-plate" aria-hidden="true"><source media="(max-width:760px)" srcset="{river_mobile}"/>'
                '<img src="{river_asset}" alt="" width="1020" height="680" decoding="async" fetchpriority="high"/></picture>'),
    },
    "patchwork": {
        "label": "布のアトリエ",
        "tagline": "欲しい形を取るか。時間を残すか。",
        "motifs": PATCHWORK_MOTIFS,
        "icons": PATCHWORK_ICONS,
        "art": PATCHWORK_ART,
        "field_notes": patchwork_field_notes,
    },
    "bandido": {
        "label": "地下通路の断面図",
        "tagline": "ひとつ閉じても、まだ出口がある。声をかけ合い、全ての道を封鎖。",
        "motifs": ("5本か6本から開始", "手札を見せずに相談", "全部ふさいで全員勝ち"),
        "icons": (
            '<g fill="none" stroke="currentColor" stroke-width="3.8" stroke-linecap="round"><path d="M56 46V17m-5 31L30 26m36 21 22-22M49 60 21 77m47-16 29 16"/><circle cx="59" cy="54" r="10"/><circle cx="56" cy="14" r="4"/><circle cx="27" cy="23" r="4"/><circle cx="91" cy="22" r="4"/><circle cx="17" cy="79" r="4"/><circle cx="101" cy="80" r="4"/></g>',
            '<g fill="none" stroke="currentColor" stroke-width="3.8" stroke-linecap="round"><path d="M10 54h24q9 0 9-9V34m2 23h18m-5-6 6 6-6 6m14-10h16q12 0 12-12V29"/><path d="M47 76h22m-31-1h1m38 0h1" opacity=".62"/><path d="M43 15q16-10 30 0v15l-7 5-3-7H47l-4-4Z"/></g>',
            '<g fill="none" stroke="currentColor" stroke-width="3.8" stroke-linecap="round"><path d="M19 74h29V32h41M48 55h41"/><path d="M90 23v18m0 5v18m-79 1v18" stroke="#ac753d" stroke-width="5"/><circle cx="76" cy="77" r="12"/><path d="m70 77 4 5 8-9"/></g>',
        ),
        "art": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 470" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
<defs>
<linearGradient id="bd-depth" x2="0" y2="1"><stop stop-color="#253b46"/><stop offset="1" stop-color="#101e27"/></linearGradient>
<linearGradient id="bd-face" x2="1" y2="1"><stop stop-color="#62767a"/><stop offset=".45" stop-color="#435c63"/><stop offset="1" stop-color="#2b454e"/></linearGradient>
<linearGradient id="bd-floor" x2="1" y2="0"><stop stop-color="#b58c58"/><stop offset=".5" stop-color="#d4b27a"/><stop offset="1" stop-color="#776344"/></linearGradient>
<linearGradient id="bd-beam" x2="1" y2="0"><stop stop-color="#f5cf84" stop-opacity=".72"/><stop offset="1" stop-color="#f5cf84" stop-opacity="0"/></linearGradient>
<radialGradient id="bd-gold"><stop stop-color="#fff0ae" stop-opacity=".92"/><stop offset="1" stop-color="#ffbe59" stop-opacity="0"/></radialGradient>
<pattern id="bd-rock" width="84" height="64" patternUnits="userSpaceOnUse"><path d="M0 12l28-4 9 8 27-7 20 3M8 39l35 3 14-11 27 4M14 60l14-6 9 4m39 0 8-2" fill="none" stroke="#b1b9a6" stroke-opacity=".16"/><path d="M3 23l7-2m8 23 6 2m27-28 4 3m17 31 7-2m-47-29 3-2M55 56l5-2" fill="none" stroke="#132b35" stroke-opacity=".55"/></pattern>
<pattern id="bd-century" width="22" height="8" patternUnits="userSpaceOnUse"><path d="M0 2h10m5 4h7" fill="none" stroke="#e6b978" stroke-opacity=".31" stroke-width=".8"/></pattern>
<path id="bd-cut" d="M-35 418 61 437 293 311 439 334 550 272 448 222 554 149 395 89 282 152 121 123 26 183 132 224 0 304Z"/>
<path id="bd-ways" d="M-17 377 174 271 96 232 258 143 356 170l111-60m-293 161 59 28 112-63 105 24m-105-24 11-66m-123 129 70 35"/>
</defs>
<rect width="640" height="470" fill="url(#bd-depth)"/>
<g fill="none" stroke="#839591" opacity=".20" stroke-width="1"><path d="M3 107 157 31 304 59 387 17l230 92-18 21m-473-56L165 48l142 34 82-42 189 74M2 237l70-43-66-29m0 21 31 13L0 218m586-60 43-34m-38 51 39-19M588 229l47-23m-47 50 50-22M0 442l72 15 158-82"/></g>
<use href="#bd-cut" transform="translate(13 36)" fill="#0c1b23" opacity=".9"/>
<path d="M-35 418 61 437 293 311 439 334 550 272v27L440 363 293 341 61 467-35 443Z" fill="#273e47" stroke="#152b35" stroke-width="2"/>
<path d="M-35 418 61 437 293 311 439 334 550 272v11L438 345 293 323 61 449-35 429Z" fill="#547077" opacity=".59"/>
<use href="#bd-cut" fill="url(#bd-face)" stroke="#768788" stroke-width="2"/>
<use href="#bd-cut" fill="url(#bd-rock)"/>
<g fill="none" stroke-linejoin="round" stroke-linecap="round">
<use href="#bd-ways" transform="translate(1 6)" stroke="#203641" stroke-width="38"/>
<use href="#bd-ways" stroke="#526261" stroke-width="36"/>
<use href="#bd-ways" stroke="#a98e5e" stroke-width="27"/>
<use href="#bd-ways" stroke="#2e4143" stroke-width="21"/>
<use href="#bd-ways" transform="translate(0 -1)" stroke="url(#bd-floor)" stroke-width="16"/>
<use href="#bd-ways" stroke="url(#bd-century)" stroke-width="12"/>
<path d="M4 366l169-94-76-39m113-63 46-25 100 25 109-58M257 286l88-49 103 23" stroke="#f5d5a2" opacity=".61" stroke-width="1.4"/>
</g>
<g stroke="#6c6554" stroke-width="1" fill="none"><path d="m19 374 8 10m13-22 7 9m14-21 7 9m15-21 7 9m14-20 7 9m13-20 7 8m16-22 7 9m2-25 11-7m-27-3 11-7m-23-1 11-7m-32-4 8-6m19-9 8-11m14 0 8-10m16 0 8-10m10 0 9-10m108 0 1-8m19 12 1-8m19 13 1-8m19 13 1-8"/></g>
<g transform="translate(174 271)"><circle r="72" fill="url(#bd-gold)" opacity=".62"/><path d="M-5-9 85-83l27 24-112 61Z" fill="url(#bd-beam)" opacity=".42"/><path d="M-13-3 -7-22H4l8 12-5 10Z" fill="#18323c" stroke="#eed398" stroke-width="1.4"/><path d="M-4-19v15m5-15v13" stroke="#ffdc82" stroke-width="2"/><circle cy="-20" r="21" fill="url(#bd-gold)"/></g>
<g transform="translate(466 105)"><circle r="48" fill="url(#bd-gold)" opacity=".38"/><path d="m-15 8-1-12 12-8 11 5 5 10-11 8Z" fill="#273f4b" stroke="#b6a07a" stroke-width="2"/><path d="M-11-1l11 7m-9-12 16 10m-9-14L9-1" stroke="#c3b28a" stroke-width="1.7"/></g>
<g transform="translate(295 327)"><circle r="26" fill="url(#bd-gold)" opacity=".42"/><path d="m-8 4 15-10m-11 14 17-10m-13 14 15-10" stroke="#273d43" stroke-width="2.3"/></g>
<g fill="#eed5a0" opacity=".66"><circle cx="114" cy="297" r="1.5"/><circle cx="135" cy="290" r="2"/><circle cx="143" cy="303" r="1"/><circle cx="218" cy="217" r="1.7"/><circle cx="252" cy="196" r="1"/><circle cx="190" cy="235" r="1.2"/><circle cx="138" cy="261" r="1.4"/></g>
<path d="M25 25h28m-28 0v23m591-23h-25m25 0v23M25 447h30m-30 0v-21m591 21h-25m25 0v-21" stroke="#c9a779" stroke-width="1" opacity=".74" fill="none"/>
</svg>''',
    },
}

def world_parts(game, image_html, asset_url=None):
    """Return scoped classes and original editorial markup, preserving product image."""
    world = WORLDS.get(game["game_id"])
    if not world:
        return "", "", image_html, ""
    gid = game["game_id"]
    label = escape(world["label"])
    tag = escape(world["tagline"])
    # Illustrations are deliberately decorative; actual game facts remain text.
    product_caption = "商品画像" if image_html.startswith("<img ") else "商品画像は未取得"
    hero = ('<div class="world-artwork">'+world["art"]+'</div>'
            '<div class="world-art-label"><span>きょうボドの独自イメージ</span><strong>'+label+'</strong></div>'
            '<div class="world-product">'+image_html+'<span>'+product_caption+'</span></div>')
    if gid == "lost-cities":
        url = asset_url or (lambda n: "../../assets/" + n)
        art = world["art"].format(river_asset=escape(url("lost-cities-river-editorial.webp"), quote=True), river_mobile=escape(url("lost-cities-river-mobile.webp"), quote=True))
        hero = ('<div class="lc-atlas-plate"><div class="world-artwork">' + art + '</div>'
                '<div class="world-art-label"><span>きょうボドの独自イメージ</span><strong>遠征日誌</strong></div></div>'
                '<div class="lc-catalog-plate"><div class="world-product">' + image_html + '<span>' + product_caption + '</span></div>'
                '<div class="lc-field-index"><span>FIELD NOTE</span><b>一枚置けば、<br>その遠征が始まる。</b></div></div>')
    steps = game["how_to_play"]
    if len(steps) != len(world["icons"]):
        raise ValueError("Original rule illustration must match the existing catalog steps")
    rules = '<ol class="howto world-howto">' + ''.join(
        '<li><div class="world-step-art" aria-hidden="true"><svg viewBox="0 0 120 100" focusable="false">'+icon+'</svg></div><div class="world-step-copy"><span class="world-step-no">0'+str(i+1)+'</span><strong>'+escape(motif)+'</strong><p>'+escape(step)+'</p></div></li>'
        for i,(motif,icon,step) in enumerate(zip(world["motifs"],world["icons"],steps))
    ) + '</ol><p class="world-rules-note">独自のイメージ図解です。正式な遊び方は製品の説明書をご確認ください。</p>'
    if gid == "lost-cities":
        rules += ('<figure class="lc-score-note"><figcaption>投資カードなしの計算例</figcaption>'
                  '<div class="lc-score-path" aria-label="3点、6点、9点、合計18点から費用20点を引くとマイナス2点">'
                  '<span>3 ＋ 6 ＋ 9</span><b>− 20</b><strong>= −2点</strong></div>'
                  '<p>遠征を始めなければ、その色は0点。手札から途中の数字を出せなくなることもあるから、いつ始めるかが悩みどころ。</p>'
                  '<a href="#publisher-spec-source">出典：グループSNEの製品・ルール概要</a></figure>')
    if gid == "bandido":
        rules += ('<div class="bandido-rule-source"><strong>相談はOK、手札は見せない</strong>'
                  '<p>最初は中央カードを5本か6本の面で置き、各自3枚を持ちます。 '
                  '手番では道がぴったり合うように1枚置いて、山札から1枚引きます。 '
                  '置けないときは手札を山札の下へ戻し、新たに3枚を引けます。 '
                  '行き止まりを作るだけでなく、道をループにして開いた端を減らすこともできます。</p>'
                  '<a href="https://helvetiq.com/media/hexaattachment/products/attachments/bandido_rules_WEB.pdf">Helvetiq公式ルール（PDF・英語ほか）</a></div>')
    if "field_notes" in world:
        rules += world["field_notes"]()
    return " game-world world-"+gid, '<p class="world-tagline">'+tag+'</p>', hero, rules
