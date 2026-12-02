"""Original editorial illustrations; not game components, artwork or playable reproductions.

Each approved title has its own authored composition, typography and action motifs.
Do not fill unreviewed titles with automatically generated generic worlds.
"""
from html import escape

WORLDS = {
    "lost-cities": {
        "label": "遠征日誌",
        "tagline": "まだ見ぬ場所へ。決断を重ねる二人の旅。",
        "motifs": ("手札から選ぶ", "遠征を進める", "成果を確かめる"),
        "icons": (
            '<path d="M22 67L60 24l38 43M60 24v51M43 51h34" fill="none" stroke="currentColor" stroke-width="4"/><circle cx="60" cy="24" r="6" fill="currentColor"/>',
            '<path d="M17 77q30-9 32-29t49-23" fill="none" stroke="currentColor" stroke-width="4" stroke-dasharray="5 6"/><circle cx="17" cy="77" r="6" fill="currentColor"/><path d="M90 15l10 10-12 6" fill="none" stroke="currentColor" stroke-width="4"/>',
            '<path d="M25 73V48h20v25m6 0V36h20v37m6 0V22h20v51M16 78h90" fill="none" stroke="currentColor" stroke-width="4"/>',
        ),
        "art": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" aria-hidden="true" focusable="false">
<defs><linearGradient id="lc-sky" x2="0" y2="1"><stop stop-color="#b7cebb"/><stop offset=".66" stop-color="#eee0ad"/><stop offset="1" stop-color="#9baf93"/></linearGradient><linearGradient id="lc-water" x2=".18" y2="1"><stop stop-color="#a5ba9e"/><stop offset="1" stop-color="#31584c"/></linearGradient><linearGradient id="lc-stone" x2="1" y2=".2"><stop stop-color="#d8c59a"/><stop offset="1" stop-color="#887e60"/></linearGradient><pattern id="lc-paper" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M1 2h1m4 4h1" stroke="#f5e9c2" opacity=".24" stroke-width=".8"/></pattern></defs>
<rect width="640" height="400" fill="url(#lc-sky)"/><circle cx="190" cy="74" r="54" fill="#fff1c6" opacity=".82"/>
<path fill="#a6b69e" d="M0 205L44 142 80 171 128 90 172 139 232 72 290 165 341 108 408 179 470 89 517 152 570 97 640 149V400H0Z"/>
<path fill="#6f9481" d="M0 249L69 186 104 215 159 152 208 217 265 151 329 212 373 171 432 227 489 144 550 213 600 155 640 191V400H0Z"/>
<path fill="#d9debd" opacity=".55" d="M0 203Q117 182 237 217T640 190V226Q460 246 300 232T0 246Z"/>
<path fill="#426a55" d="M0 272Q66 235 125 255T256 240T408 250T640 212V400H0Z"/>
<path fill="#284d3e" d="M0 315Q90 256 180 289T378 272T640 235V400H0Z"/>
<path fill="url(#lc-water)" d="M0 348Q162 294 263 320T442 290T640 264V400H0Z"/>
<g fill="none" stroke="#d3dbc0" opacity=".6" stroke-linecap="round"><path d="M26 366h64m24-10h27m41 15h80m-10-30h51m49 15h54m81-19h44m18-17h25m-181 62h50"/></g>
<g transform="translate(90 259)"><ellipse rx="83" ry="15" fill="#173a30" opacity=".5"/><path d="M-66 0H55l18-12H-49Z" fill="#b8af84"/><path d="M-56-12H45v-12h-101Z" fill="#8c8d66"/><path d="M-46-24H39v-71h-85Z" fill="url(#lc-stone)"/><path d="M39-24l17-13v-72L39-95Z" fill="#727e60"/><path d="M-13-24v-36q14-20 26 0v36Z" fill="#24483b"/><path d="M-56-95H49l15-12H-43Z" fill="#e2d4a7"/><path d="M-51-107l37-38 67 38Z" fill="#b1a47b"/><path d="M-14-145l22-7 60 35-15 10Z" fill="#d1c396"/><g stroke="#797a61" stroke-width="1.4" fill="none" opacity=".75"><path d="M-45-80h83m-83 16h83m-83 16h83m-83 16h83M-27-95v15m50-15v15M-36-80v16m57-16v16m-40 0v16m43-16v16M-30-48v16m57-16v16"/></g><g fill="#5c7951"><path d="M-45-30q17-10 29 0v7h-29Z"/><path d="M36-84q-10 12-4 33l8-14Z"/></g></g>
<g fill="#325841"><path d="M0 300v-75l14 26 12-63 16 59 14-35 15 78Z M174 300l13-78 17 35 13-63 22 76 15-31 11 61Z M265 286l14-63 14 22 12-69 24 76 15-42 9 76Z M500 275l13-60 17 28 18-74 20 67 17-32 20 57Z"/></g>
<g fill="#153e31"><path d="M0 400V310Q35 293 75 335T145 400Z M640 400V263Q599 293 586 324T517 400Z"/><path d="M6 389q1-69 50-89-21 57-50 89m23 11q15-51 83-65-46 48-83 65m607-11q-2-79-58-101 20 60 58 101m-23 11q-11-55-81-75 42 53 81 75"/></g><rect width="640" height="400" fill="url(#lc-paper)"/>
<g fill="none" stroke="#e7dfba" stroke-width="1.4" opacity=".6"><path d="M22 22h596v356H22Z"/><circle cx="584" cy="57" r="23"/><path d="M584 29v56m-28-28h56m-28-20 5 20-5 20-5-20Z"/></g></svg>''',
    },
    "patchwork": {
        "label": "布のアトリエ",
        "tagline": "一枚ずつ選んで、自分だけの模様に。",
        "motifs": ("布を選ぶ", "組み合わせる", "仕上がりを比べる"),
        "icons": (
            '<path d="M21 24h48v19h25v35H21Z" fill="currentColor" opacity=".16"/><path d="M21 24h48v19h25v35H21Z" fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="5 3"/><circle cx="49" cy="47" r="9" fill="none" stroke="currentColor" stroke-width="3"/>',
            '<path d="M16 19h88v65H16Z M45 19v65m30-65v65M16 41h88M16 62h88" fill="none" stroke="currentColor" stroke-width="2"/><path d="M45 19h30v43h29v22H45Z" fill="currentColor" opacity=".25"/>',
            '<path d="M20 23h80v60H20Z" fill="none" stroke="currentColor" stroke-width="3"/><path d="M20 23l40 30-40 30m80-60L60 53l40 30" fill="currentColor" opacity=".2"/><path d="M48 54l9 9 17-19" fill="none" stroke="currentColor" stroke-width="4"/>',
        ),
        "art": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" aria-hidden="true" focusable="false">
<defs><pattern id="pw-linen" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 1h7M1 0v7" stroke="#9e725b" stroke-width=".5" opacity=".2"/></pattern><pattern id="pw-dot" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="10" cy="10" r="2.6" fill="#fff4db" opacity=".8"/></pattern><pattern id="pw-stripe" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M0 0v16" stroke="#fff1d8" stroke-width="5" opacity=".48"/></pattern></defs>
<rect width="640" height="400" fill="#e9dcc2"/><rect width="640" height="400" fill="url(#pw-linen)"/>
<g transform="rotate(-10 186 207)"><rect x="30" y="31" width="320" height="335" rx="8" fill="#704e3e" opacity=".2" transform="translate(8 11)"/><rect x="30" y="31" width="320" height="335" rx="8" fill="#faf0db" stroke="#af8c71" stroke-width="2"/>
<g stroke="#fff5dc" stroke-width="4" stroke-linejoin="round"><path d="M44 45h100v100H44Z" fill="#b76c54"/><path d="M144 45h98v100h-98Z" fill="#6b8a79"/><path d="M242 45h94v100h-94Z" fill="#dab66d"/><path d="M44 145h100v105H44Z" fill="#d3a4a3"/><path d="M144 145h98v105h-98Z" fill="#c0b6a0"/><path d="M242 145h94v105h-94Z" fill="#a86a57"/><path d="M44 250h100v102H44Z" fill="#9aab86"/><path d="M144 250h98v102h-98Z" fill="#d9b875"/><path d="M242 250h94v102h-94Z" fill="#8896a0"/></g>
<path d="M44 45l100 100H44Z M144 45l98 100h-98Z M242 145l94 105h-94Z M44 250l100 102H44Z" fill="#f5dfad" opacity=".65"/><path d="M242 45h94v100h-94Z M44 145h100v105H44Z M144 250h98v102h-98Z" fill="url(#pw-dot)"/><path d="M144 145h98v105h-98Z M242 250h94v102h-94Z" fill="url(#pw-stripe)"/>
<g fill="none" stroke="#6c574e" stroke-width="1" stroke-dasharray="3 4" opacity=".65"><rect x="48" y="49" width="284" height="299"/><path d="M144 49v299m98-299v299M48 145h284M48 250h284"/></g></g>
<g transform="translate(415 60) rotate(17)"><rect x="0" y="0" width="168" height="170" rx="5" fill="#94614b" opacity=".15" transform="translate(7 8)"/><rect width="168" height="170" rx="5" fill="#b77d65"/><rect width="168" height="170" rx="5" fill="url(#pw-dot)"/><rect x="9" y="9" width="150" height="152" rx="3" fill="none" stroke="#f6d9b9" stroke-dasharray="3 4"/></g>
<g transform="translate(470 319)" fill="#ca9e50" stroke="#886738" stroke-width="2"><circle cx="-36" cy="0" r="23"/><circle cx="26" cy="19" r="18" fill="#7b9b86"/><g fill="#765f46" stroke="none"><circle cx="-43" cy="-6" r="3"/><circle cx="-29" cy="-6" r="3"/><circle cx="-43" cy="7" r="3"/><circle cx="-29" cy="7" r="3"/><circle cx="20" cy="19" r="3"/><circle cx="32" cy="19" r="3"/></g></g>
<path d="M425 385Q394 345 425 325t71-12q31-14 10-38t-58 6" fill="none" stroke="#a1624f" stroke-width="2.4" stroke-linecap="round"/></svg>''',
    },
    "bandido": {
        "label": "地下迷宮の記録",
        "tagline": "ひとりでは見えない道を、みんなで考える。",
        "motifs": ("出口を見渡す", "道をつなぐ", "出口をふさぐ"),
        "icons": (
            '<path d="M15 82V43q0-28 25-28t25 28v39M65 49h38v33" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><circle cx="40" cy="43" r="10" fill="currentColor" opacity=".3"/>',
            '<path d="M15 73h29q16 0 16-16V27h45M60 57h44" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><circle cx="60" cy="57" r="9" fill="currentColor"/>',
            '<path d="M15 78h37V31h48M52 54h48" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><path d="M100 20v22m0 1v22" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>',
        ),
        "art": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" aria-hidden="true" focusable="false">
<defs><radialGradient id="bd-ground"><stop stop-color="#526778"/><stop offset="1" stop-color="#172d3e"/></radialGradient><radialGradient id="bd-lamp"><stop stop-color="#f5dca1" stop-opacity=".84"/><stop offset="1" stop-color="#f5dca1" stop-opacity="0"/></radialGradient><pattern id="bd-grain" width="27" height="23" patternUnits="userSpaceOnUse"><path d="M4 5l3 1m14 9-3 1M2 19l2-1" stroke="#aab4b5" stroke-width=".8" opacity=".2"/></pattern></defs>
<rect width="640" height="400" fill="url(#bd-ground)"/><rect width="640" height="400" fill="url(#bd-grain)"/>
<g stroke="#203a49" stroke-width="62" stroke-linejoin="round" stroke-linecap="round" fill="none"><path d="M-30 320H117Q163 320 163 274V151Q163 97 219 97H346M163 228H292Q342 228 342 276V429M342 228H448Q496 228 496 180V-25M496 229Q496 323 680 323"/></g>
<g stroke="#77847d" stroke-width="47" stroke-linejoin="round" stroke-linecap="round" fill="none"><path d="M-30 320H117Q163 320 163 274V151Q163 97 219 97H346M163 228H292Q342 228 342 276V429M342 228H448Q496 228 496 180V-25M496 229Q496 323 680 323"/></g>
<g stroke="#c7b38b" stroke-width="37" stroke-linejoin="round" stroke-linecap="round" fill="none"><path d="M-30 320H117Q163 320 163 274V151Q163 97 219 97H346M163 228H292Q342 228 342 276V429M342 228H448Q496 228 496 180V-25M496 229Q496 323 680 323"/></g>
<g fill="none" stroke="#e6d4ac" stroke-width="2" opacity=".5"><path d="M0 312h112q43 0 43-45V157q0-68 63-68h126M177 219h115q50 0 59 56v125M360 219h82q47 0 47-41V0"/></g>
<g fill="#e5be73"><circle cx="164" cy="228" r="8"/><circle cx="342" cy="230" r="8"/><circle cx="496" cy="183" r="8"/><circle cx="346" cy="97" r="8"/></g><g fill="url(#bd-lamp)"><circle cx="164" cy="228" r="62"/><circle cx="342" cy="230" r="62"/><circle cx="496" cy="183" r="53"/><circle cx="346" cy="97" r="53"/></g>
<g stroke="#253c47" stroke-width="5" stroke-linecap="round"><path d="M332 79v36m9-36v36m9-36v36m9-36v36M478 7h36m-36 9h36m-36 9h36m-36 9h36"/></g>
<g stroke="#c8b18a" fill="none" stroke-width="1.2" opacity=".65"><path d="M26 27h588v346H26Z"/><path d="M26 48v-21h21m567 21v-21h-21M26 352v21h21m567-21v21h-21"/></g>
<g fill="#c8b18a" opacity=".9"><circle cx="49" cy="51" r="3"/><circle cx="60" cy="51" r="3"/><circle cx="71" cy="51" r="3"/></g></svg>''',
    },
}

def world_parts(game, image_html):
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
    steps = game["how_to_play"]
    if len(steps) != len(world["icons"]):
        raise ValueError("Original rule illustration must match the existing catalog steps")
    rules = '<ol class="howto world-howto">' + ''.join(
        '<li><div class="world-step-art" aria-hidden="true"><svg viewBox="0 0 120 100" focusable="false">'+icon+'</svg></div><div class="world-step-copy"><span class="world-step-no">0'+str(i+1)+'</span><strong>'+escape(motif)+'</strong><p>'+escape(step)+'</p></div></li>'
        for i,(motif,icon,step) in enumerate(zip(world["motifs"],world["icons"],steps))
    ) + '</ol><p class="world-rules-note">独自のイメージ図解です。正式な遊び方は製品の説明書をご確認ください。</p>'
    return " game-world world-"+gid, '<p class="world-tagline">'+tag+'</p>', hero, rules
