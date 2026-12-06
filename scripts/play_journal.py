from scripts.experience_links import atlas_experiences, cooperative_table_compare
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
    {
        "slug": "winter-game-gathering",
        "title": "年末年始のボードゲーム会｜人数が変わっても楽しめる準備と進め方",
        "label": "季節の特集",
        "intro": "親戚や友人が集まる冬の休日。食事やおしゃべりの合間でも楽しめるように、時間と参加人数に余裕のある遊び方を考えてみましょう。",
        "sections": (
            ("60分の集まりなら、遊ぶ時間は40分を目安に", "例えば準備5分、短いゲーム15分、休憩5分、次のゲーム25分、片付けと余裕10分という組み立てなら、予定が前後しても調整できます。所要時間は説明や慣れによって変わるので、次の予定が迫っている場合は最後のゲームを短いものに替えましょう。"),
            ("人数が変わることを見越して、2種類を用意する", "今いる人で始められる作品と、全員がそろった時の作品を手持ちから選びます。途中参加は説明書で認められている場合だけにし、難しければ次のラウンドから。例えば8人で4人用の作品を2卓に分ける場合は、別々に遊べる2セットや別作品を用意します。"),
            ("年齢も経験も違う人が楽しめる席にする", "最も年少の参加者に合う対象年齢を確認し、カードの文字が読みやすいか、細かな駒の操作が負担にならないかも考えます。ルールの説明役を決め、初参加の人には見学や休憩を選べるようにしましょう。小さな部品は対象年齢未満の子どもの手の届かない場所に置きます。"),
            ("食事の時間に合わせて区切りをつくる", "飲食物はカードや盤面と別の場所に置き、手を拭いてから遊びます。次の予定が決まっているなら、終了時刻を最初に共有。最後まで遊べる作品を選び、終了条件を勝手に変えず、片付けまでみんなで楽しめる時間にしましょう。"),
        ),
        "links": (("scenes/large-group/", "大人数で遊べる作品を探す"), ("scenes/short/", "短時間で遊べる作品を探す"), ("scenes/family/", "家族向けの作品を探す")),
    },
    {
        "slug": "two-dice-probability",
        "title": "サイコロ2個の不思議｜なぜ合計7が出やすい？",
        "label": "ゲームの豆知識",
        "intro": "2個のサイコロを振ると、合計2から12までの出やすさは同じではありません。36通りの組み合わせと、実際に振る実験で確かめてみましょう。",
        "sections": (
            ("2個なら、組み合わせは36通り", "偏りのない6面サイコロを独立に振ると、1個目の6通りそれぞれに2個目の6通りがあるので36通り。赤の1・青の6と、赤の6・青の1は別の組み合わせです。"),
            ("合計7は6通り、合計2は1通り", "合計7になるのは1と6、2と5、3と4、4と3、5と2、6と1の6通り。確率は6/36、約16.7%です。合計2と12はそれぞれ1/36、約2.8%。合計の確率を並べると7を頂点に左右対称になります。"),
            ("出やすさと、次の1回は別の話", "何回も振ると実測の割合は理論値に近づく傾向がありますが、少ない回数では偏ることがあります。直前に7が何度出ても、独立な次の1回で7が出る確率は変わりません。"),
            ("ゲームで使うなら、得られるものも考える", "例えば、合計7で1点、合計12で10点という架空のルールなら、1回あたりの平均得点はそれぞれ6/36点と10/36点。出やすさだけでなく、成功時の得点、失敗の影響、残り手番などを合わせて考えると選択の面白さが見えてきます。実際のゲームではその作品のルールを確認してください。"),
        ),
        "links": (("games/catan/", "カタンの作品情報を見る"), ("scenes/family/", "家族で遊べる作品を探す")),
    },
    {
        "slug": "game-mechanisms",
        "title": "ボードゲームの仕組み図鑑｜6種類の面白さを図解",
        "label": "ゲームの豆知識",
        "intro": "カードを育てる、場所を取り合う、仲間と協力する。ゲームの仕組みから、自分が好きな遊び方を見つけましょう。",
        "sections": (
            ("仕組みとは何か", "ゲームの中で繰り返す行動や判断の構造です。テーマや対象年齢とは別の視点で作品を選べます。"),
            ("同じ作品に複数の仕組みがある", "カードを集めながら協力するなど、複数の仕組みが共存します。協力は勝利条件の形式でもあり、分類は排他的ではありません。"),
            ("図鑑で好きな判断を見つける", "次の6種類の図は架空の例です。公式の盤面やルールを再現したものではありません。"),
            ("作品を選ぶときは人数と時間も確認", "好きな仕組みが見つかったら、作品詳細で人数、時間、対象年齢、版を確認しましょう。"),
        ),
        "links": (("scenes/family/", "家族向け作品を探す"), ("guides/two-player-cooperative/", "2人で協力する作品を探す")),
    },
)

def journal_paths():
    return ("journal/",) + tuple("journal/" + a["slug"] + "/" for a in JOURNAL)

MECHANISMS = (
    ("デッキ構築", "手札を使って新しいカードを獲得し、山札を循環させながら自分のデッキを変えていく仕組み。強いカードを増やすだけでなく、引きたいカードを引ける構成を考えるのが楽しい。", "例えば弱いカード4枚と強いカード1枚の山札なら、無作為に1枚引くと強いカードは1/5。弱いカードを1枚除けば1/4になる。", "成長や組み合わせを考えるのが好きな人", "dominion-2nd", "ドミニオン 第二版", "<g fill=\"#fff3d4\" stroke=\"#557a70\" stroke-width=\"3\"><rect x=\"20\" y=\"28\" width=\"46\" height=\"65\" rx=\"5\"/><rect x=\"35\" y=\"20\" width=\"46\" height=\"65\" rx=\"5\"/><rect x=\"50\" y=\"12\" width=\"46\" height=\"65\" rx=\"5\"/></g><path d=\"M105 54h35l-10-10m10 10-10 10\" stroke=\"#765c43\" stroke-width=\"4\" fill=\"none\"/><rect x=\"151\" y=\"12\" width=\"46\" height=\"65\" rx=\"5\" fill=\"#d9a057\" stroke=\"#925e3b\" stroke-width=\"3\"/><path d=\"M174 26l6 13 14 2-10 10 2 14-12-7-12 7 2-14-10-10 14-2z\" fill=\"#fff3d4\"/>"),
    ("陣取り", "盤面の場所を確保し、位置や支配範囲を競う仕組み。隣接や多数派など、場所の評価方法は作品によって異なる。", "架空の盤面で中央に駒を置くと次の選択肢が増える一方、端を守ると相手に入り込まれにくくなる場合がある。", "空間や相手の動きを読むのが好きな人", None, None, "<g stroke=\"#fff3d4\" stroke-width=\"3\"><rect x=\"45\" y=\"9\" width=\"32\" height=\"32\" fill=\"#648d7e\"/><rect x=\"77\" y=\"9\" width=\"32\" height=\"32\" fill=\"#648d7e\"/><rect x=\"109\" y=\"9\" width=\"32\" height=\"32\" fill=\"#d6c19b\"/><rect x=\"141\" y=\"9\" width=\"32\" height=\"32\" fill=\"#cb7954\"/><rect x=\"45\" y=\"41\" width=\"32\" height=\"32\" fill=\"#648d7e\"/><rect x=\"77\" y=\"41\" width=\"32\" height=\"32\" fill=\"#648d7e\"/><rect x=\"109\" y=\"41\" width=\"32\" height=\"32\" fill=\"#cb7954\"/><rect x=\"141\" y=\"41\" width=\"32\" height=\"32\" fill=\"#cb7954\"/><rect x=\"45\" y=\"73\" width=\"32\" height=\"32\" fill=\"#648d7e\"/><rect x=\"77\" y=\"73\" width=\"32\" height=\"32\" fill=\"#d6c19b\"/><rect x=\"109\" y=\"73\" width=\"32\" height=\"32\" fill=\"#d6c19b\"/><rect x=\"141\" y=\"73\" width=\"32\" height=\"32\" fill=\"#cb7954\"/></g><g fill=\"#fff3d4\" stroke=\"#355a51\" stroke-width=\"2\"><circle cx=\"93\" cy=\"57\" r=\"9\"/><circle cx=\"61\" cy=\"25\" r=\"9\"/></g>"),
    ("ワーカープレイスメント", "限られた駒を行動場所に割り当てて、資源の獲得や建設などを行う仕組み。場所の利用制限がある場合、行動の順番も重要になる。", "木材を取る場所が1人分だけなら、先に木材を取るか、別の行動を優先するかで計画が変わる。", "資源管理や計画が好きな人", None, None, "<g fill=\"#f8e7bd\" stroke=\"#947b55\" stroke-width=\"2\"><rect x=\"12\" y=\"10\" width=\"61\" height=\"84\" rx=\"7\"/><rect x=\"80\" y=\"10\" width=\"61\" height=\"84\" rx=\"7\"/><rect x=\"148\" y=\"10\" width=\"61\" height=\"84\" rx=\"7\"/></g><g fill=\"#648d7e\"><circle cx=\"42\" cy=\"33\" r=\"12\"/><path d=\"M29 72l6-27h14l6 27z\"/></g><g fill=\"#b47c49\"><rect x=\"94\" y=\"45\" width=\"32\" height=\"13\" rx=\"3\"/><rect x=\"94\" y=\"61\" width=\"32\" height=\"13\" rx=\"3\"/></g><g fill=\"#cb7954\"><circle cx=\"179\" cy=\"53\" r=\"16\"/></g>"),
    ("ブラフ", "相手に自分の情報や意図を誤って推測させる駆け引き。虚偽の宣言が許される範囲は公式ルールに従う。", "架空のゲームで伏せた札が強いと宣言し、相手がその宣言を信じるか疑うかを選ぶ。", "心理戦や推理が好きな人", "ciao-ciao", "チャオチャオ", "<rect x=\"34\" y=\"10\" width=\"60\" height=\"84\" rx=\"7\" fill=\"#557a70\" stroke=\"#355a51\" stroke-width=\"3\"/><path d=\"M64 23l20 29-20 29-20-29z\" fill=\"#f2cc84\"/><path d=\"M116 18h91v53h-40l-15 15v-15h-36z\" fill=\"#fff3d4\" stroke=\"#947b55\" stroke-width=\"2\"/><text x=\"161\" y=\"55\" font-size=\"35\" text-anchor=\"middle\" fill=\"#765c43\">?</text>"),
    ("協力ゲーム", "参加者が共通の目標を達成する形式。ほかの仕組みと組み合わせられ、情報共有に制限がある作品もある。", "一人が道を開き、もう一人が必要な資源を集めるなど、役割を分けて目標に近づく。", "一緒に考えて達成感を味わいたい人", "bandido", "バンディド", "<path d=\"M20 80h55l35-53h89\" stroke=\"#bca57b\" stroke-width=\"16\" fill=\"none\" stroke-linecap=\"round\"/><g fill=\"#648d7e\" stroke=\"#355a51\" stroke-width=\"2\"><circle cx=\"39\" cy=\"55\" r=\"10\"/><path d=\"M27 83l6-20h12l6 20z\"/></g><g fill=\"#cb7954\" stroke=\"#945638\" stroke-width=\"2\"><circle cx=\"88\" cy=\"30\" r=\"10\"/><path d=\"M76 58l6-20h12l6 20z\"/></g><circle cx=\"184\" cy=\"27\" r=\"20\" fill=\"#e6c28b\" stroke=\"#947b55\" stroke-width=\"2\"/><path d=\"M174 27l7 7 13-15\" fill=\"none\" stroke=\"#355a51\" stroke-width=\"4\"/>"),
    ("セットコレクション", "特定の種類や組み合わせを集めることで得点や効果を得る仕組み。何を残し何を取るかが判断の中心になる。", "架空のルールで赤・青・黄の3種類がそろうと得点するなら、同じ色を増やすより不足色を選ぶ価値が高くなる。", "収集や組み合わせが好きな人", None, None, "<g stroke=\"#947b55\" stroke-width=\"2\"><rect x=\"18\" y=\"13\" width=\"55\" height=\"79\" rx=\"7\" fill=\"#cb7954\"/><rect x=\"82\" y=\"13\" width=\"55\" height=\"79\" rx=\"7\" fill=\"#648d7e\"/><rect x=\"146\" y=\"13\" width=\"55\" height=\"79\" rx=\"7\" fill=\"#e6c28b\"/></g><circle cx=\"45\" cy=\"52\" r=\"15\" fill=\"#fff3d4\"/><path d=\"M109 35l17 32H92z\" fill=\"#fff3d4\"/><rect x=\"160\" y=\"39\" width=\"27\" height=\"27\" rx=\"3\" fill=\"#fff3d4\"/>"),
)

def mechanism_figure(art, label):
    return f'<svg viewBox="0 0 220 105" width="100%" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg"><rect width="220" height="105" rx="10" fill="#e8cda6"/>{art}</svg>'

def mechanism_atlas(u, e):
    cards = []
    for title, description, example, preference, game, name, art in MECHANISMS:
        link = f'<p><a class="text-link" href="{u("games/" + game + "/")}">{e(name)}の作品情報を見る</a></p>' if game else ""
        cards.append(f'<section class="step-card mechanism-entry"><h3>{e(title)}</h3>{mechanism_figure(art, e(title) + "の模式図")}<p>{e(description)}</p><p><strong>架空の例：</strong>{e(example)}</p><p><strong>こんな人に：</strong>{e(preference)}</p>{link}</section>')
    jump = f'<a class="text-link" style="display:inline-flex;align-items:center;min-height:44px" href="#compare-cooperation">協力ゲームの声の使い方を比べる</a>'
    return '<section id="mechanism-atlas" aria-labelledby="mechanism-title"><h2 id="mechanism-title">6種類の仕組み</h2>' + jump + '<div class="journal-grid">' + "".join(cards) + '</div>' + cooperative_table_compare(u, e) + '</section>'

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
    elif article["slug"] == "family-game-night":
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
    elif article["slug"] == "winter-game-gathering":
        label = "冬の窓辺、暖かな照明の下に時計と二組のボードゲームを用意したテーブル"
        art = '''<rect width="640" height="360" fill="#d6b78f"/>
        <rect x="0" y="0" width="640" height="132" fill="#eae3d2"/>
        <rect x="28" y="14" width="252" height="118" rx="6" fill="#6a8791" stroke="#91775b" stroke-width="10"/>
        <path d="M33 113l44-34 35 23 48-57 43 52 32-24 39 29v25H33z" fill="#dfe7df"/>
        <path d="M153 19v108M34 72h240" stroke="#c6b397" stroke-width="7"/>
        <g fill="#f7f4e8"><circle cx="60" cy="39" r="3"/><circle cx="120" cy="50" r="4"/><circle cx="197" cy="28" r="3"/><circle cx="251" cy="54" r="4"/><circle cx="96" cy="94" r="3"/><circle cx="223" cy="90" r="3"/></g>
        <circle cx="480" cy="72" r="48" fill="#baa68a"/><circle cx="478" cy="68" r="44" fill="#fff7df" stroke="#97764f" stroke-width="3"/>
        <g stroke="#866c52" stroke-width="3" stroke-linecap="round"><path d="M478 32v7M478 97v7M442 68h7M507 68h7M478 68l-14-16M478 68l23 1"/></g><circle cx="478" cy="68" r="4" fill="#a05d40"/>
        <path d="M0 133h640v227H0z" fill="#c49a70"/><path d="M0 205h640M0 289h640" stroke="#9d734e" stroke-opacity=".4" stroke-width="3"/>
        <ellipse cx="315" cy="246" rx="300" ry="107" fill="#e6cda2"/>
        <g transform="translate(76 164) rotate(-8 94 65)">
        <rect x="5" y="8" width="188" height="130" rx="10" fill="#9c7855" opacity=".4"/><rect width="188" height="130" rx="10" fill="#f2e4bc" stroke="#947b55" stroke-width="2"/>
        <path d="M18 18h152v94H18z" fill="#d9bd86"/><path d="M18 49h152M18 80h152M56 18v94M94 18v94M132 18v94" stroke="#f5e9c6" stroke-width="3"/>
        <g stroke="#45685b" stroke-width="2" fill="#6f9380"><path d="M37 44l5-16a9 9 0 1 1 10 0l5 16z"/><path d="M113 105l5-16a9 9 0 1 1 10 0l5 16z"/></g>
        <g fill="#b96645"><circle cx="110" cy="34" r="11"/><circle cx="72" cy="65" r="11"/></g></g>
        <g transform="translate(338 173) rotate(7 80 70)"><rect x="4" y="7" width="160" height="142" rx="12" fill="#9c7855" opacity=".4"/><rect width="160" height="142" rx="12" fill="#557a70" stroke="#395b50" stroke-width="3"/>
        <g transform="translate(17 20) rotate(-9 30 50)"><rect width="61" height="98" rx="6" fill="#fff0cb" stroke="#a28359" stroke-width="2"/><circle cx="30" cy="49" r="16" fill="#ca8a50"/></g>
        <g transform="translate(82 22) rotate(10 30 49)"><rect width="61" height="98" rx="6" fill="#dba96c" stroke="#916541" stroke-width="2"/><path d="M30 25l18 24-18 24-18-24z" fill="#f9eccb"/></g></g>
        <g transform="translate(551 200)"><ellipse cx="0" cy="45" rx="38" ry="14" fill="#8e694e" opacity=".28"/><ellipse rx="28" ry="24" fill="#faf2dd" stroke="#947252" stroke-width="2"/><ellipse rx="22" ry="18" fill="#966047"/><path d="M29-7q27-5 25 12t-26 13" fill="none" stroke="#faf2dd" stroke-width="8"/><path d="M-8-35q-12-14 0-24M9-35q12-14 0-24" stroke="#f8f2de" stroke-width="3" opacity=".8" fill="none"/></g>
        <g fill="#77917a" stroke="#526b55" stroke-width="1.5"><path d="M0 344q50-32 95-24l-31 18 36 11-43 4-21 7H0z"/><path d="M640 318q-43-12-78 15l36 2-19 21 30-8 31 12z"/></g><g fill="#a85642"><circle cx="38" cy="342" r="7"/><circle cx="52" cy="349" r="6"/><circle cx="607" cy="337" r="7"/></g>'''
    elif article["slug"] == "two-dice-probability":
        label = "二色のサイコロと、合計7を頂点とする36通りの分布"
        bars = "".join(f'<rect x="{326+i*23}" y="{274-n*22}" width="17" height="{n*22}" rx="4" fill="{"#bd724b" if i==5 else "#577d70"}"/>' for i,n in enumerate(dice_counts()))
        art = '''<rect width="640" height="360" fill="#e8cda6"/><path d="M0 85h640M0 210h640M0 335h640" stroke="#b68c62" stroke-opacity=".3" stroke-width="3"/>
        <rect x="27" y="29" width="586" height="302" rx="24" fill="#fff1d6" stroke="#ac8965" stroke-width="2"/>
        <ellipse cx="161" cy="266" rx="115" ry="30" fill="#c8ad87" opacity=".45"/>
        <g transform="translate(72 83) rotate(-12 52 52)"><rect x="5" y="10" width="104" height="104" rx="19" fill="#986348"/><rect width="104" height="104" rx="19" fill="#cb7954" stroke="#945638" stroke-width="2"/><circle cx="52" cy="52" r="10" fill="#fff4dc"/><path d="M15 30V17H30" stroke="#f8bd8f" stroke-width="4" fill="none" stroke-linecap="round"/></g>
        <g transform="translate(159 155) rotate(10 52 52)"><rect x="5" y="10" width="104" height="104" rx="19" fill="#355a51"/><rect width="104" height="104" rx="19" fill="#648d7e" stroke="#345b50" stroke-width="2"/><g fill="#fff4dc"><circle cx="29" cy="25" r="7"/><circle cx="75" cy="25" r="7"/><circle cx="29" cy="52" r="7"/><circle cx="75" cy="52" r="7"/><circle cx="29" cy="79" r="7"/><circle cx="75" cy="79" r="7"/></g></g>
        <path d="M316 274h260M316 230h260M316 186h260M316 142h260" stroke="#d5bc98" stroke-width="2"/>
        <g fill="#6c5340" font-family="sans-serif" font-size="24" font-weight="bold"><text x="322" y="88">36</text><text x="372" y="88" font-size="15">通り</text></g>
        ''' + bars + '''<path d="M316 274h260" stroke="#92785a" stroke-width="2"/><g fill="#6c5340" font-family="sans-serif" font-size="13" text-anchor="middle"><text x="335" y="294">2</text><text x="450" y="294">7</text><text x="565" y="294">12</text></g>'''
    elif article["slug"] == "game-mechanisms":
        label = "カード、陣取り、行動場所、ブラフ、協力、収集の6つの模式図"
        art = '<rect width="640" height="360" fill="#e8cda6"/>' + "".join(f'<g transform="translate({12+i%3*209} {32+i//3*156}) scale(.9)"><rect width="220" height="105" rx="10" fill="#fff3d4"/>{entry[-1]}</g>' for i, entry in enumerate(MECHANISMS))
    else:
        raise ValueError("Missing original journal artwork: " + article["slug"])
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
            'ルール説明、家族で遊ぶ時間、季節の集まり、ゲームの豆知識など、今日から試せる方法を紹介します。</p></section>'
            '<section class="section"><h2>読み物一覧</h2>' + journal_cards(u, e) + '</section>')
    return shell("ボードゲームの楽しみ方｜遊びの読み物", "初めての人へのルール説明、家族のボードゲーム時間、季節の集まり、ゲームの豆知識。", body, "journal/")

def dice_counts():
    return tuple(sum(a+b == total for a in range(1, 7) for b in range(1, 7)) for total in range(2, 13))


def dice_experiment():
    # Static exact probabilities are available with or without JS.
    rows = "".join(
        f'<tr data-sum="{total}"><th scope="row">{total}</th><td>{n}/36</td>'
        f'<td>{n/36*100:.1f}%</td><td data-observed>0</td><td data-share>—</td></tr>'
        for total, n in enumerate(dice_counts(), 2)
    )
    return '''<section id="dice-lab" aria-labelledby="dice-lab-title" style="margin:32px 0;padding:16px;border:1px solid #ddcbb6;border-radius:16px;background:#fffdf7">
    <h2 id="dice-lab-title">実験：2個のサイコロを振ってみよう</h2>
    <p>理論値と実験結果を比べましょう。結果はこのページ内だけに記録されます。</p>
    <div id="dice-controls" hidden>
      <p style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn primary" type="button" data-roll="1">1回振る</button><button class="btn secondary" type="button" data-roll="100">100回振る</button><button class="btn secondary" type="button" data-reset>リセット</button></p>
      <p role="status" id="dice-status">まだ振っていません（0回）</p>
    </div>
    <div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:13px;text-align:right;table-layout:fixed"><caption>合計ごとの理論値と実測値（理論値の割合は小数第1位に丸めています）</caption><thead><tr><th scope="col">合計</th><th scope="col">通り数</th><th scope="col">理論%</th><th scope="col">回数</th><th scope="col">実測%</th></tr></thead><tbody>''' + rows + '''</tbody></table></div>
    <noscript><p>JavaScriptを有効にすると実験できます。理論値は上の表で確認できます。</p></noscript>
    <script>
    (()=>{const lab=document.getElementById('dice-lab'),controls=lab.querySelector('#dice-controls'),status=lab.querySelector('#dice-status'),rows=[...lab.querySelectorAll('tr[data-sum]')];let count=0;const observed=Array(11).fill(0);
    const draw=()=>{rows.forEach((row,i)=>{row.querySelector('[data-observed]').textContent=observed[i];row.querySelector('[data-share]').textContent=count?(observed[i]*100/count).toFixed(1)+'%':'—';});};
    controls.querySelectorAll('[data-roll]').forEach(button=>button.addEventListener('click',()=>{let a,b;const n=Number(button.dataset.roll);for(let i=0;i<n;i++){a=1+Math.floor(Math.random()*6);b=1+Math.floor(Math.random()*6);observed[a+b-2]++;count++;}draw();status.textContent='合計 '+count+'回 ／ 最後の出目 '+a+' + '+b+' = '+(a+b);}));
    controls.querySelector('[data-reset]').addEventListener('click',()=>{count=0;observed.fill(0);draw();status.textContent='まだ振っていません（0回）';});controls.hidden=false;})();
    </script></section>'''


def render_article(article, shell, u, e):
    body = (f'<section class="page-hero journal-hero"><div class="breadcrumb"><a href="{u()}">ホーム</a> / '
            f'<a href="{u("journal/")}">遊びの読み物</a></div>'
            f'<div class="eyebrow">{e(article["label"])}</div><h1>{e(article["title"])}</h1>'
            f'<p>{e(article["intro"])}</p>' + journal_art(article) + '</section>'
            '<article class="section journal-body"><div class="journal-tips">' + "".join(
                f'<section class="step-card"><span class="step-no">{i:02}</span><h2>{e(title)}</h2><p>{e(body)}</p></section>'
                for i, (title, body) in enumerate(article["sections"], 1)
            ) + '</div>' + (dice_experiment() if article["slug"] == "two-dice-probability" else mechanism_atlas(u, e) + atlas_experiences(u, e) if article["slug"] == "game-mechanisms" else "") + '<p class="small">ここで紹介するのは遊び方の提案です。個々のゲームの公式ルールを変更するものではありません。</p>'
            '</article><section class="section"><h2>次に遊ぶ作品を探すなら</h2><p>' +
            ' ／ '.join(f'<a class="text-link" href="{u(path)}">{e(label)}</a>' for path,label in article["links"]) +
            '</p></section><section class="section journal-related"><h2>次に読みたい記事</h2>' +
            '<div class="journal-grid">' + "".join(
                f'<article class="journal-card"><a class="journal-card-link" href="{u("journal/" + a["slug"] + "/")}">' +
                journal_art(a) + f'<div class="journal-card-copy"><h3>{e(a["title"])}</h3><span class="journal-read">記事を読む →</span></div></a></article>'
                for a in JOURNAL if a["slug"] != article["slug"]
            ) + f'</div><p><a class="text-link" href="{u("journal/")}">読み物一覧へ戻る →</a></p></section>')
    return shell(article["title"], article["intro"], body, "journal/" + article["slug"] + "/")
