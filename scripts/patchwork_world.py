"""Original textile motifs and simplified diagrams for the Patchwork detail page."""


# A real textile illustration, not a redraw of the board, tiles or box artwork.
# Intentionally no logo, product markings, scores or component-like grid.
ART = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
<defs>
  <linearGradient id="pw-table" x2=".25" y2="1"><stop stop-color="#eee1c5"/><stop offset="1" stop-color="#b4866f"/></linearGradient>
  <linearGradient id="pw-drape" x2="1" y2="1"><stop stop-color="#f1ddd1"/><stop offset=".43" stop-color="#d5a797"/><stop offset="1" stop-color="#9b5655"/></linearGradient>
  <linearGradient id="pw-cream" x2="1" y2="1"><stop stop-color="#f2deb8"/><stop offset="1" stop-color="#d0a86d"/></linearGradient>
  <linearGradient id="pw-ochre" x2="1" y2="1"><stop stop-color="#ddbc7f"/><stop offset="1" stop-color="#927445"/></linearGradient>
  <linearGradient id="pw-teal" x2="1" y2="1"><stop stop-color="#638075"/><stop offset="1" stop-color="#27463f"/></linearGradient>
  <linearGradient id="pw-wine" x2="0" y2="1"><stop stop-color="#96565b"/><stop offset="1" stop-color="#5f3441"/></linearGradient>
  <linearGradient id="pw-metal"><stop stop-color="#6f5b55"/><stop offset=".45" stop-color="#f9eed4"/><stop offset=".68" stop-color="#d0b193"/><stop offset="1" stop-color="#604a49"/></linearGradient>
  <pattern id="pw-weft" width="5" height="6" patternUnits="userSpaceOnUse"><path d="M0 .5h5M.5 0v6" stroke="#563940" stroke-width=".45" opacity=".28"/><path d="M0 3.5h5m2-3.5v6" stroke="#ffeedb" stroke-width=".45" opacity=".27"/></pattern>
  <pattern id="pw-bloom" width="75" height="72" patternUnits="userSpaceOnUse" patternTransform="rotate(10)">
    <path d="M38 66q-12-15-6-39m1 20q-14-14-24-3 9 12 24 3Zm-1-6q12-15 25-12-8 12-25 12Z" fill="none" stroke="#e5c5a0" stroke-width="1.7" opacity=".84"/>
    <path d="M32 25c-7 5-15-1-9-6-8-1-6-11 2-9-1-8 8-10 10-1 7-5 13 1 8 7 8 3 5 12-3 10-2 7-8 6-8-1Z" fill="#c99182" stroke="#f4cfaa" stroke-width="1.3"/>
    <circle cx="32" cy="17" r="2.4" fill="#fae3ba"/><circle cx="64" cy="57" r="2.3" fill="#e9c08e"/>
  </pattern>
  <pattern id="pw-herring" width="14" height="13" patternUnits="userSpaceOnUse"><path d="M0 1l7 5 7-5M0 7l7 5 7-5" fill="none" stroke="#fff1d7" stroke-width="1" opacity=".26"/></pattern>
  <pattern id="pw-stipple" width="23" height="24" patternUnits="userSpaceOnUse"><path d="M3 2l2 1m10 5h2m-11 7 2-1m12 8 2 1" stroke="#613e3b" stroke-width="1.1" opacity=".19"/></pattern>
  <clipPath id="pw-cloth"><path d="M-18 99C66 83 108 66 189 82l53 15 76-13 18 52-39 52 11 49-37 47-6 51-44 30 10 68-32 63H-20Z"/></clipPath>
</defs>
<rect width="640" height="500" fill="url(#pw-table)"/>
<rect width="640" height="500" fill="url(#pw-stipple)"/>
<path d="M0 72q132 21 317-55m-79 474q153-29 402-115M369 46q120-31 271-25" fill="none" stroke="#f9e7ca" opacity=".52"/>
<path d="M0 115C66 82 131 67 190 81l56 17 71-14 19 53-37 59 10 43-37 48-6 50-48 29 13 72-31 63H0Z" fill="#573442" opacity=".21" transform="translate(13 13)"/>
<g clip-path="url(#pw-cloth)">
  <rect x="-20" y="65" width="370" height="435" fill="url(#pw-cream)"/>
  <path d="M-30 95 97 76 166 172 92 260-31 191Z" fill="url(#pw-wine)"/>
  <path d="M96 76 201 80 268 185 166 172Z" fill="url(#pw-ochre)"/>
  <path d="M201 80 336 81 324 183 268 185Z" fill="url(#pw-drape)"/>
  <path d="M-23 191 92 260 54 359-20 368Z" fill="url(#pw-teal)"/>
  <path d="M-23 191 92 260 54 359-20 368Z" fill="url(#pw-bloom)"/>
  <path d="M92 260 166 172 268 185 201 283 139 340Z" fill="url(#pw-teal)"/>
  <path d="M92 260 166 172 268 185 201 283 139 340Z" fill="url(#pw-bloom)"/>
  <path d="M268 185 337 181 299 283 201 283Z" fill="url(#pw-wine)"/>
  <path d="M268 185 337 181 299 283 201 283Z" fill="url(#pw-herring)"/>
  <path d="M54 359 139 340 225 377 169 450 82 432Z" fill="url(#pw-drape)"/>
  <path d="M-18 368 54 359 82 432 24 518-18 518Z" fill="url(#pw-wine)"/>
  <path d="M-18 368 54 359 82 432 24 518-18 518Z" fill="url(#pw-herring)"/>
  <path d="M169 450 225 377 249 520 107 520Z" fill="url(#pw-teal)"/>
  <path d="M169 450 225 377 249 520 107 520Z" fill="url(#pw-bloom)"/>
  <path d="M-30 95 97 76 166 172 268 185 201 283 139 340 225 377 169 450 82 432 54 359 92 260-31 191M96 76l105 4 67 105m-102-13-74 88 47 80-85 19m147-76h105m-224 149-58 86m145-68-62 70" fill="none" stroke="#4f3840" stroke-width="4.4" opacity=".65"/>
  <path d="M-30 95 97 76 166 172 268 185 201 283 139 340 225 377 169 450 82 432 54 359 92 260-31 191M96 76l105 4 67 105m-102-13-74 88 47 80-85 19m147-76h105m-224 149-58 86m145-68-62 70" fill="none" stroke="#f9dfad" stroke-width="1.75" stroke-dasharray="3 4" opacity=".92"/>
  <rect x="-20" y="65" width="370" height="435" fill="url(#pw-weft)"/>
</g>
<path d="M-17 98C66 83 108 66 189 82l53 15 76-13 18 52-39 52 11 49-37 47-6 51-44 30 10 68-32 63" fill="none" stroke="#643e44" stroke-width="8"/>
<path d="M-17 98C66 83 108 66 189 82l53 15 76-13 18 52-39 52 11 49-37 47-6 51-44 30 10 68-32 63" fill="none" stroke="#e7bf91" stroke-width="1.8" stroke-dasharray="2 4"/>
<g transform="translate(206 26) rotate(23)">
  <ellipse cx="25" cy="36" rx="34" ry="13" fill="#724a42" opacity=".18"/>
  <rect x="5" y="3" width="39" height="34" rx="4" fill="#83484b"/>
  <path d="M6 6h36m-36 3h36m-36 3h36m-36 3h36m-36 4h36m-36 4h36m-36 4h36m-36 4h36" stroke="#d68f82" stroke-width="1.4"/>
  <ellipse cx="25" cy="4" rx="26" ry="6.5" fill="#be966d"/>
  <ellipse cx="25" cy="37" rx="26" ry="6.5" fill="#7f543e"/>
  <ellipse cx="25" cy="4" rx="5" ry="2.6" fill="#5c383e"/>
</g>
<path d="M265 47q75 10 58 49t56 10q55-14 72 30t-82 36q-38 1-38 46" fill="none" stroke="#85464e" stroke-width="2.4" stroke-linecap="round"/>
<path d="M239 342l67-69" stroke="#745755" stroke-opacity=".32" stroke-width="5" transform="translate(2 4)" stroke-linecap="round"/>
<path d="m238 342 66-70" stroke="url(#pw-metal)" stroke-width="3.3" stroke-linecap="round"/>
<ellipse cx="300" cy="277" rx="4" ry=".9" fill="#60494a" transform="rotate(-47 300 277)"/>
<path d="M301 277q-43 24-18 56t-23 61q-41 22-10 48" fill="none" stroke="#7e414e" stroke-width="2" stroke-linecap="round"/>
<path d="M366 458q88-21 157-11 63 6 117-33v86H361Z" fill="url(#pw-drape)" opacity=".83"/>
<path d="M366 458q88-21 157-11 63 6 117-33" fill="none" stroke="#683d46" stroke-width="2" stroke-dasharray="3 4"/>
</svg>'''

MOTIFS = ("コマの先、3枚から選ぶ", "払うのはボタンと時間", "空きマスも最後に数える")
ICONS = (
    '<path d="M18 72q6-46 57-54l23 6-11 11m9-10 9 17" fill="none" stroke="#87514b" stroke-width="2.5" stroke-linecap="round"/><circle cx="18" cy="73" r="8" fill="#624238"/><path d="M34 50h12v13h11v16H34Z" fill="#a36358"/><path d="M62 46h15v15H62Z" fill="#557567"/><path d="M86 51h19v13h-9v10H86Z" fill="#967541"/><path d="M32 87h75" stroke="#91745e" stroke-width="2" stroke-dasharray="2 4"/>',
    '<circle cx="34" cy="42" r="16" fill="#9b5c58"/><path d="M28 38h2m8 0h2m-12 7h2m8 0h2" stroke="#fbedd3" stroke-width="3" stroke-linecap="round"/><path d="M62 23h34v8L79 48 62 31Zm0 50h34v-8L79 48 62 65Z" fill="#c29964" stroke="#694538" stroke-width="2"/><path d="M70 66h18l-9-10Z" fill="#fcddb0"/><path d="M21 86h78" stroke="#8b6252" stroke-width="2" stroke-dasharray="3 4"/>',
    '<path d="M24 23h72v55H24Z" fill="#f6ead5" stroke="#74463e" stroke-width="2"/><path d="M24 23h48v18H48v19H24Z" fill="#557567"/><path d="M48 41h48v19H72v18H48Z" fill="#9b5b59"/><path d="M24 23h72v55H24Z m0 18h72m-72 19h72m-48-37v55m24-55v55" fill="none" stroke="#805d4b" stroke-width="1.35"/><circle cx="84" cy="32" r="3" fill="#916648"/><circle cx="84" cy="69" r="3" fill="#916648"/>',
)


def field_notes() -> str:
    """Non-playable worked examples based on publisher rules, not game components."""
    numbers = "".join(f'<span aria-hidden="true">{i}</span>' for i in range(1, 7))
    return (
        '<section class="pw-sampler" aria-labelledby="pw-sampler-title">'
        '<p class="pw-sampler-kicker">布のアトリエ・仕立てメモ</p>'
        '<h3 id="pw-sampler-title">ぴったりの布を、今取る？</h3>'
        '<p>欲しい形が見えていても、ボタンや時間が足りないことがあります。'
        '時間コマが後ろの人が次に動くので、進みすぎなければ続けて手番を取ることも。</p>'
        '<div class="pw-sampler-flow">'
        '<figure><figcaption>布を取る</figcaption><p>共通のコマから時計回りに3枚先まで。'
        '取った布の位置に共通コマを移し、ボタンを払い、布を自分のキルトへ。'
        'その布の時間の数だけ時間コマを進めます。</p></figure>'
        '<figure><figcaption>取らずに進む</figcaption><p>相手の時間コマの1マス先まで進み、'
        '進んだマス1つにつきボタン1個を受け取ります。</p>'
        '<div class="pw-sampler-track" role="img" aria-label="自分が2、相手が4なら、5まで3マス進み、ボタンを3個受け取る例">'
        f'{numbers}</div><p class="pw-sampler-key">2に自分、4に相手 → 5まで進んでボタン3個</p>'
        '</figure></div>'
        '<p class="pw-sampler-score"><strong>最後はボタン − 空きマス×2</strong>。'
        'たとえば手元のボタンが12個で空きが3マスなら、6点です。'
        '先に7×7を埋めた人の特別タイル（＋7点）があれば加えます。</p>'
        '<p class="pw-sampler-source">数字・図は当サイトの説明例で、製品の盤面・部品とは異なります。'
        '<a href="https://www.lookout-spiele.de/upload/en_patchwork.html_Rules_Patchwork_EN.pdf" rel="noopener noreferrer">版元の公式ルール（英語）</a></p>'
        '</section>'
    )
