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

def journal_cards(u, e):
    return '<div class="steps">' + "".join(
        f'<article class="step-card"><div class="eyebrow">{e(a["label"])}</div>'
        f'<h3><a class="text-link" href="{u("journal/" + a["slug"] + "/")}">{e(a["title"])}</a></h3>'
        f'<p>{e(a["intro"])}</p></article>' for a in JOURNAL
    ) + '</div>'

def journal_home(u, e):
    return ('<section class="section" id="play-journal"><div class="section-lead"><div>'
            '<div class="eyebrow">PLAY JOURNAL</div><h2>遊びの読み物</h2></div>'
            f'<a class="text-link" href="{u("journal/")}">読み物一覧 →</a></div>'
            '<p>ゲームを買わなくても、今日の遊びをもっと楽しく。</p>'
            + journal_cards(u, e) + '</section>')

def render_journal(shell, u, e):
    body = ('<section class="page-hero"><div class="eyebrow">PLAY JOURNAL</div>'
            '<h1>遊びの読み物</h1><p>家にあるゲームをもっと楽しむための工夫。'
            'ルール説明や家族で遊ぶ時間について、今日から試せる方法を紹介します。</p></section>'
            '<section class="section"><h2>読み物一覧</h2>' + journal_cards(u, e) + '</section>')
    return shell("ボードゲームの楽しみ方｜遊びの読み物", "初めての人へのルール説明や、家族のボードゲーム時間を楽しむ工夫。", body, "journal/")

def render_article(article, shell, u, e):
    body = (f'<section class="page-hero"><div class="breadcrumb"><a href="{u()}">ホーム</a> / '
            f'<a href="{u("journal/")}">遊びの読み物</a></div>'
            f'<div class="eyebrow">{e(article["label"])}</div><h1>{e(article["title"])}</h1>'
            f'<p>{e(article["intro"])}</p></section>'
            '<article class="section"><div class="steps">' + "".join(
                f'<section class="step-card"><span class="step-no">{i:02}</span><h2>{e(title)}</h2><p>{e(body)}</p></section>'
                for i, (title, body) in enumerate(article["sections"], 1)
            ) + '</div><p class="small">ここで紹介するのは遊び方の提案です。個々のゲームの公式ルールを変更するものではありません。</p>'
            '</article><section class="section"><h2>次に遊ぶ作品を探すなら</h2><p>' +
            ' ／ '.join(f'<a class="text-link" href="{u(path)}">{e(label)}</a>' for path,label in article["links"]) +
            f'</p><p><a class="text-link" href="{u("journal/")}">読み物一覧へ戻る →</a></p></section>')
    return shell(article["title"], article["intro"], body, "journal/" + article["slug"] + "/")
