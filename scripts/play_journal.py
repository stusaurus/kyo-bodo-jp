"""Original editorial guides for enjoying games already owned; no sales claims."""
JOURNAL = (
    {
        "slug": "teach-rules",
        "title": "ボードゲームのルール説明が苦手な人へ｜最初の1ターンから始めよう",
        "label": "初めての人と遊ぶ",
        "intro": "説明が長くなる前に、全員が何を目指すのかを共有し、実際の手番を一緒に試してみましょう。",
        "sections": (
            ("最初にゴールを伝える", "何をすると勝つのか、協力ゲームなら何を達成するのかを一言で共有します。得点の細かな例外は、まず全体像を理解してから確認します。"),
            ("道具を並べて、できることを見せる", "説明書を手元に置き、カードや駒を指しながら、手番で選べる行動を実演します。隠しておく情報は公開せず、練習用の配置が許されるかも確認しましょう。"),
            ("練習の1ターンを全員で", "順番に手番を体験し、分からないところで止めます。本番と練習を区別し、準備を戻す必要があるゲームは説明書に従って再準備します。"),
            ("よくある質問は、必要になった時に", "例外や終了時の処理は忘れないように印をつけ、必要な場面で全員に同じ説明をします。判断に迷ったら説明書を優先し、独自ルールは全員の同意を得て別扱いにします。"),
        ),
        "links": (("scenes/short/", "短時間で遊べる作品を探す"), ("scenes/children/", "子どもと遊ぶ作品を探す")),
    },
    {
        "slug": "family-game-night",
        "title": "家族のボードゲーム時間をもっと楽しく｜勝ち負け以外の楽しみ方",
        "label": "家族で遊ぶ",
        "intro": "新しいゲームを買わなくても、手持ちの作品と遊び方の工夫で、家族のゲーム時間を楽しめます。",
        "sections": (
            ("始める前に、遊べる時間を決める", "片付けまで含めて時間を取り、予定に合わない長さの作品は次の機会に回します。年齢や人数は手持ちの版の説明書で確認します。"),
            ("勝負の前に、今日の気分を聞く", "競いたい日も、ゆっくり相談したい日もあります。勝負が好きな人と苦手な人の希望を聞き、遊ぶ作品を交代で選ぶ方法もあります。"),
            ("負けた人にも、話す番を", "勝った人だけでなく、面白かった一手や驚いた場面を一人ずつ話せるようにします。悔しそうな人に感想や再戦を強制する必要はありません。"),
            ("もう一度遊ぶか、今日は終えるか", "全員が続けたいかを聞き、疲れている人がいたら片付けましょう。次に遊びたい作品をメモするだけでも、次の機会を作れます。"),
        ),
        "links": (("scenes/family/", "家族で遊べる作品を探す"), ("guides/two-player-cooperative/", "2人で協力する作品を探す")),
    },
)

def journal_paths():
    return ("journal/",) + tuple("journal/" + a["slug"] + "/" for a in JOURNAL)

def journal_art(article):
    """Original editorial vector, not a depiction of any commercial game."""
    if article["slug"] == "teach-rules":
        label = "説明書とカード、駒を囲む手元"
        art = '''<rect width="640" height="360" fill="#e8cda6"/><path d="M0 62H640M0 177H640M0 292H640" stroke="#b88b60" stroke-opacity=".3" stroke-width="3"/>
        <ellipse cx="320" cy="190" rx="256" ry="139" fill="#faf0dd"/>
        <g transform="translate(110 78) rotate(-10 82 90)"><rect x="5" y="8" width="156" height="176" rx="9" fill="#ad916c" opacity=".35"/><rect width="156" height="176" rx="9" fill="#fffaf0" stroke="#6c5340" stroke-width="2"/>
        <path d="M23 31H130M23 52H108M23 73H125M23 144H131" stroke="#af9b83" stroke-width="4" stroke-linecap="round"/><rect x="24" y="91" width="108" height="36" rx="6" fill="#e6c28b"/><circle cx="43" cy="109" r="9" fill="#557a70"/><path d="M60 109h47" stroke="#7b614b" stroke-width="3" stroke-linecap="round"/></g>
        <g transform="translate(301 70) rotate(10 79 100)"><rect x="6" y="8" width="119" height="166" rx="10" fill="#aa8059" opacity=".34"/><rect width="119" height="166" rx="10" fill="#567e74" stroke="#35584e" stroke-width="3"/><rect x="12" y="12" width="95" height="142" rx="7" fill="none" stroke="#e8e7bd" stroke-width="2"/><path d="M60 43l30 39-30 39-30-39z" fill="#f2cc84"/><circle cx="60" cy="82" r="10" fill="#fff4d9"/></g>
        <g transform="translate(420 147) rotate(-13 48 68)"><rect x="4" y="6" width="96" height="136" rx="9" fill="#a47e56" opacity=".3"/><rect width="96" height="136" rx="9" fill="#d9a057" stroke="#925e3b" stroke-width="2"/><circle cx="48" cy="68" r="27" fill="#fff0cc"/><path d="M48 46l21 35H27z" fill="#9b583e"/></g>
        <ellipse cx="284" cy="276" rx="20" ry="8" fill="#ae8860"/><path d="M272 270l5-19a12 12 0 1 1 14 0l5 19z" fill="#b66443" stroke="#82412e" stroke-width="2"/>
        <g transform="translate(350 254) rotate(12)"><rect width="38" height="38" rx="8" fill="#f4f0db" stroke="#947453" stroke-width="2"/><g fill="#615144"><circle cx="11" cy="11" r="3"/><circle cx="19" cy="19" r="3"/><circle cx="27" cy="27" r="3"/></g></g>
        <path d="M0 298c40-35 66-52 100-56l67-15c11-3 19 13 8 20l-31 18 36 3c14 2 14 20 1 23l-80 13L40 360H0z" fill="#bf8060" stroke="#a66d53" stroke-width="2"/>
        <path d="M640 30c-49 1-83 13-109 35l-49 41c-11 10 0 23 12 17l41-24-18 27c-7 12 6 22 16 13l48-49 59-8z" fill="#deb08a" stroke="#bd8a68" stroke-width="2"/>'''
    else:
        label = "木のテーブルで家族の手がカードや駒を囲む様子"
        art = '''<rect width="640" height="360" fill="#d8b58c"/><path d="M0 54H640M0 160H640M0 278H640" stroke="#a27a53" stroke-opacity=".3" stroke-width="3"/>
        <rect x="158" y="56" width="324" height="248" rx="30" fill="#b48d65" opacity=".45" transform="rotate(-5 320 180)"/><rect x="158" y="48" width="324" height="248" rx="30" fill="#f8e5ba" stroke="#947b55" stroke-width="2" transform="rotate(-5 320 180)"/>
        <path d="M204 102l215-19 16 194-215 19z" fill="#e0c892" stroke="#ae9364" stroke-width="2"/>
        <g stroke="#f5e9c6" stroke-width="4" fill="none"><path d="M211 143l211-19M215 190l211-19M219 237l211-19M258 98l16 194M312 93l16 194M366 88l16 194"/></g>
        <g fill="#719381"><rect x="267" y="145" width="43" height="40" rx="7" transform="rotate(-5 288 165)"/><rect x="329" y="190" width="43" height="40" rx="7" transform="rotate(-5 350 210)"/></g><g fill="#c98b50"><circle cx="342" cy="123" r="17"/><circle cx="291" cy="239" r="17"/></g>
        <g transform="translate(382 150)"><ellipse cy="32" rx="22" ry="8" fill="#a88a5a" opacity=".5"/><path d="M-14 30l5-23a15 15 0 1 1 18 0l5 23z" fill="#ad6550" stroke="#824939" stroke-width="2"/></g>
        <g transform="translate(232 198)"><ellipse cy="30" rx="20" ry="7" fill="#a88a5a" opacity=".5"/><path d="M-13 28l5-21a14 14 0 1 1 16 0l5 21z" fill="#557b70" stroke="#35594d" stroke-width="2"/></g>
        <g transform="translate(79 95) rotate(-14)"><rect width="68" height="93" rx="8" fill="#f7e7c3" stroke="#80664b" stroke-width="2"/><circle cx="34" cy="46" r="19" fill="#9a785d"/><rect x="14" y="10" width="40" height="6" rx="3" fill="#c49566"/></g>
        <g transform="translate(493 186) rotate(14)"><rect width="68" height="93" rx="8" fill="#658a80" stroke="#3e655b" stroke-width="2"/><path d="M34 22l19 24-19 24-19-24z" fill="#efca85"/></g>
        <path d="M0 235l62-23 61-11c13-2 18 15 5 20l-26 12 46 4c12 1 14 19 0 22l-63 6-50 36H0z" fill="#c78766" stroke="#a36a51" stroke-width="2"/><path d="M640 71l-55 6-50 26c-11 6-6 21 6 18l29-8-25 24c-8 10 3 22 13 15l49-34 33-1z" fill="#e8b88d" stroke="#bd8b66" stroke-width="2"/>
        <path d="M270 360l11-43 17-26c6-9 18-3 15 8l-6 15 31-32c11-10 21 1 14 12l-24 37-1 29z" fill="#db9b72" stroke="#ad7555" stroke-width="2"/><path d="M325 0l-11 42-20 24c-7 10-20 4-15-7l8-17-30 27c-11 10-22-3-14-13l31-38 1-18z" fill="#e5b38b" stroke="#b88765" stroke-width="2"/>'''
    return f'<svg class="journal-art" viewBox="0 0 640 360" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{art}</svg>'


def journal_cards(u, e):
    return '<div class="journal-grid">' + "".join(
        f'<article class="journal-card"><a class="journal-card-link" href="{u("journal/" + a["slug"] + "/")}">'
        + journal_art(a) + f'<div class="journal-card-copy"><div class="eyebrow">{e(a["label"])}</div>'
        f'<h3>{e(a["title"])}</h3><p>{e(a["intro"])}</p><span class="journal-read">記事を読む →</span></div></a></article>'
        for a in JOURNAL
    ) + '</div>'

def journal_home(u, e):
    return ('<section class="section" id="play-journal"><div class="section-lead"><div>'
            '<div class="eyebrow">PLAY JOURNAL</div><h2>遊びの読み物</h2></div>'
            f'<a class="text-link" href="{u("journal/")}">読み物一覧 →</a></div>'
            '<p>ゲームを買わなくても、今日の遊びをもっと楽しく。</p>'
            + journal_cards(u, e) + '</section>')

def render_journal(shell, u, e):
    body = ('<section class="page-hero journal-index-hero"><div class="eyebrow">PLAY JOURNAL</div>'
            '<h1>遊びの読み物</h1><p>家にあるゲームをもっと楽しむための工夫。'
            'ルール説明や家族で遊ぶ時間について、今日から試せる方法を紹介します。</p></section>'
            '<section class="section"><h2>読み物一覧</h2>' + journal_cards(u, e) + '</section>')
    return shell("ボードゲームの楽しみ方｜遊びの読み物", "初めての人へのルール説明や、家族のボードゲーム時間を楽しむ工夫。", body, "journal/")

def render_article(article, shell, u, e):
    body = (f'<section class="page-hero journal-hero"><div class="breadcrumb"><a href="{u()}">ホーム</a> / '
            f'<a href="{u("journal/")}">遊びの読み物</a></div>'
            f'<div class="eyebrow">{e(article["label"])}</div><h1>{e(article["title"])}</h1>'
            f'<p>{e(article["intro"])}</p>' + journal_art(article) + '</section>'
            '<article class="section journal-body"><div class="journal-tips">' + "".join(
                f'<section class="step-card"><span class="step-no">{i:02}</span><h2>{e(title)}</h2><p>{e(body)}</p></section>'
                for i, (title, body) in enumerate(article["sections"], 1)
            ) + '</div><p class="small">ここで紹介するのは遊び方の提案です。個々のゲームの公式ルールを変更するものではありません。</p>'
            '</article><section class="section"><h2>次に遊ぶ作品を探すなら</h2><p>' +
            ' ／ '.join(f'<a class="text-link" href="{u(path)}">{e(label)}</a>' for path,label in article["links"]) +
            '</p></section><section class="section journal-related"><h2>次に読みたい記事</h2>' +
            '<div class="journal-grid">' + "".join(
                f'<article class="journal-card"><a class="journal-card-link" href="{u("journal/" + a["slug"] + "/")}">' +
                journal_art(a) + f'<div class="journal-card-copy"><h3>{e(a["title"])}</h3><span class="journal-read">記事を読む →</span></div></a></article>'
                for a in JOURNAL if a["slug"] != article["slug"]
            ) + f'</div><p><a class="text-link" href="{u("journal/")}">読み物一覧へ戻る →</a></p></section>')
    return shell(article["title"], article["intro"], body, "journal/" + article["slug"] + "/")
