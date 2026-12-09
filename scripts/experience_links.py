"""Editorial routes into existing pages, not additional indexes or rankings."""
ATLAS = "journal/game-mechanisms/"
TITLE = {
    "cat-in-the-box": (
        "キャット・イン・ザ・ボックス", "手札の数字は残したまま、出す色だけをその場で決めたい",
        "同じ色と数字は一度だけ。先頭と違う色を出すと、自分だけその先頭色が使えなくなります。2〜5人・約30分・13歳以上（ホビージャパンの2022年版）。",
        "https://hobbyjapan.games/catinthebox/",
    ),
    "pandemic": (
        "パンデミック：新たなる試練", "目先の危機を止める人と、次の準備をする人で協力したい",
        "同じ色の4個目を置く代わりに隣へ連鎖。どこを先に助けるか話し合いながら、4色の治療薬を見つける協力ゲームです。2〜4人・約45分・8歳以上。",
        "https://hobbyjapan.games/pandemic_new/",
    ),
    "challengers": (
        "チャレンジャーズ！", "試合の前に仲間を選び、次の相手と対戦したい",
        "山札をつくったら、試合では順番にめくる旗取り。攻めは合計し、守りは旗を持つ最後の1枚だけ。1〜8人・約45分・8歳以上。2人・1人は決勝なし。",
        "https://hobbyjapan.games/challengers/",
    ),
    "zombie-kidz": (
        "ゾンビキッズ：進化の封印", "先回りして、仲間と同じ場所で落ち合いたい",
        "四つの門は、同じ校庭で仲間と会って初めて施錠できます。ゾンビが3体集まりそうな部屋を先に空けるか、門へ行くか。日本語版は2〜4人・約15分・7歳以上。",
        "https://suppe.sugorokuya.jp/items/190088",
    ),
    "zogen": (
        "ゾーゲン", "みんなで一つだけの違いを見つけ、変わった名前を呼びたい",
        "中央の札が変わるたび、足したか消えた一種類を見つけ、名前を言って出します。入れ替えは、見た目の数が同じでも二つの変化。国内版は2〜6人、約20分、6歳以上。",
        "https://oinkgames.com/ja/games/analog/zogen/",
    ),
    "mandala": (
        "マンダラ", "ふたりで色の取り順を読み、後半の高い点を育てたい",
        "6色がそろったら、最後に置いた人ではなく、野の枚数が多い人が先に山の色を選びます。今の器を増やすか、次に高くなる色を川へ残すか。国内版は2人・約20分。",
        "https://hobbyjapan.games/mandala/",
    ),
    "bomb-busters": (
        "ボムバスターズ", "数字を伏せたまま、仲間と手がかりをつなぎたい",
        "仲間の並び順と情報トークンから、手元と同じ数字を探します。外れても新しい手がかりが残る一方で、ダイヤルは進みます。日本語版は2〜5人・30分。思い込みを見直し、次の一手をつなぐ協力ゲームです。",
        "https://www.engames-s.com/product/3642",
    ),
    "nmbr9": (
        "ナンバーナイン", "同じ数字で、次の階へ続く土台を作りたい",
        "同じ数字を全員が受け取っても、積み方は別々。上の階では、下の別々の2枚以上にまたがって、全マスに支えが必要です。通常版は1〜4人・20分。",
        "https://www.mobius-games.co.jp/ProductList/Abacus/NMBR9/NMBR9.html",
    ),
    "qwirkle": (
        "クワークル", "同じ一枚で、縦と横の両方をそろえたい",
        "横は色、縦は形。交差に一枚置けると二つの列が得点になり、先に伸ばすと相手が6枚目を置くことも。通常版は2〜4人、30〜60分、6歳以上。",
        "https://www.mobius-games.co.jp/others/Qwirkle.html",
    ),
    "wavelength": (
        "ウェーブレングス", "同じ言葉から浮かんだ、微妙に違う景色を話したい",
        "「放課後の商店街」はどれくらいにぎやか？ 近い位置を相談し、相手は的の中心が針より左右どちらかを読みます。日本語版は約30〜45分。2人は協力ルールから。",
        "https://hobbyjapan.games/wavelength/",
    ),
    "mysterium-park": (
        "ミステリウムパーク", "同じ絵から浮かんだ違う考えを、声に出して比べたい",
        "幽霊は絵だけを渡し、霊能者同士は自由に相談。「光」か「雨」か、見方の違いから無実の人物を絞ります。日本語版は2〜6人、公式目安約28分。",
        "https://hobbyjapan.games/mysteriumpark/",
    ),
    "harmonies": (
        "ハーモニーズ", "きれいな景色のなかに、動物の居場所まで作りたい",
        "上に載せた緑が同じでも、幹が一枚か二枚かで来られる動物が変わります。地形の高さとつながりを考える、1〜4人の景観づくり。",
        "https://hobbyjapan.games/harmonies/",
    ),
    "sagrada": (
        "サグラダ", "きれいに埋めるだけでなく、次の一マスを残しておきたい",
        "左の青とは違う色でも、同じ出目なら置けません。先にどこを埋めるか迷う、色と数字の窓づくり。旧版基本セットは1〜4人、30〜45分。",
        "https://floodgategames.com/Sagrada/Sagrada-Rules-Floodgate-Games-SA01.pdf",
    ),
    "ticket-ride-europe": (
        "チケット・トゥ・ライド ヨーロッパ", "行き先を決めて、ふさがれたら別の道を考えたい",
        "手札を残してトンネルを越えるか、遠回りするか。駅は最後に隣の相手の区間を1つ借りられます。日本語通常版は2〜5人、30〜60分、13歳以上。",
        "https://hobbyjapan.games/ttr_euro/",
    ),
    "wingspan": (
        "ウイングスパン", "好きな鳥を迎えて、同じ一手をだんだん豊かにしたい",
        "湿地に鳥が増えると、カードを引いたあと、右の鳥から順に能力をたどります。森林・草原とどれを先に育てるかも楽しみ。基本セットは1〜5人、40〜70分。",
        "https://arclightgames.jp/product/437byw/",
    ),
    "catan": (
        "カタン", "物の交換を持ちかけて、次の行き先を決めたい",
        "同じ出目でも開拓地と都市では受け取る量が違います。余った木材を羊毛と交換して開拓地を建てるか、木材を残して街道を伸ばすか。3〜4人、約60分。",
        "https://gp-inc.biz/items/catan-standard/",
    ),
    "insider-game": (
        "インサイダー・ゲーム", "答えを当てたあと、質問した人まで思い返したい",
        "知らないお題をみんなで探し、正解の直後に「その質問をした理由」の推理へ。会話が二度おもしろくなる4〜8人、約15分。",
        "https://oinkgames.com/ja/games/analog/insider/",
    ),
    "the-crew-deep-sea": (
        "ザ・クルー 深海に眠る遺跡", "勝てる一巡を、あえて仲間に譲りたい",
        "任務の札が正しい人に渡るよう、同じ色でも出す数字を選びます。通信は限られ、一人ずつの推測が全員の成否を決めます。約20分、通常3〜5人・2人は別ルール。",
        "https://gp-inc.biz/items/thecrew_deepseamission/",
    ),
    "geistesblitz": (
        "おばけキャッチ", "色と形を見分けて、全員いっせいに手を伸ばしたい",
        "正しい色で写っていればそのコマ。どれも違えば、写っていない色と形に切り替えます。国内向け通常版は2〜8人、20〜30分。",
        "https://mobiusgames.shop-pro.jp/?pid=144928683",
    ),
    "dobble": (
        "ドブル", "同じ印を、相手より先に見つけて声に出したい",
        "大小が違っても同じ印は一つ。名前を呼んで中央の札を取ったら、次は取った札が新しい基準です。通常の日本語版は2〜8人、約15分。",
        "https://hobbyjapan.games/dobble/",
    ),
    "dragomino": (
        "ドラゴミノ", "つながった地形から、何が出るか一緒に見守りたい",
        "同じ地形の辺を二つ合わせると、たまごを二つめくれます。別々の島を育て、見つけたキッズドラゴンの数を競う2〜4人・15分のゲームです。",
        "https://tendaysgames.shop-pro.jp/?pid=163285200",
    ),
    "hanabi": (
        "花火 / HANABI", "自分には見えない札を、仲間のひと言から読みたい",
        "一色か一つの数字だけ。該当する札は全部伝えるので、言われなかった札にも意味があります。2〜5人で5色の列を伸ばす、約30分の協力ゲームです。",
        "https://hobbyjapan.games/hanabi/",
    ),
    "jaipur": (
        "ジャイプル", "早く売るか、もう一枚集めて大きく売るかを読み合いたい",
        "布の高い値札を先に取るか、次の手番で3枚売りのボーナスを狙うか。2人それぞれの売る順番で値札が変わります。日本語版は約30分。",
        "https://hobbyjapan.games/jaipur/",
    ),
    "codenames-duet": (
        "コードネーム：デュエット", "二人で違う手がかりを持ち寄り、一語で伝えたい",
        "自分の面では危険でも、相手の面では味方かもしれません。向かい合ってヒントを交わし、15語を一緒に見つけます。2人から、約15分です。",
        "https://hobbyjapan.games/codename_duet/",
    ),
    "sky-team": (
        "スカイチーム", "ふたりで、声を出さずに相手の一手を読みたい",
        "先に作戦を話し、ダイスを振ったら目は見せず、会話も止めます。置かれた一個から必要な一手を考えて着陸へ。日本語版は2人専用、20分です。",
        "https://sugorokuya.jp/p/sky-team",
    ),
    "deep-sea-adventure-boost": (
        "海底探険 深版", "仲間と空気を分け合いながら、引き返すタイミングで競いたい",
        "誰かが空気を使えば、全員の帰り道に影響します。3個のダイスから2個を選ぶか、先にブーストを宣言して3個を足すか。2〜6人、約30分の競争です。",
        "https://oinkgames.com/ja/games/analog/deep-sea-adventure-boost/",
    ),
    "splendor-duel": (
        "宝石の煌き：デュエル", "ふたりで同じ盤を見ながら、次の一列を読み合いたい",
        "縦・横・斜めに続く宝石を取ると、相手の取れる列が変わります。威信・王冠・同色の三つから、相手とは別の勝ち筋を選べます。2人専用、約30分です。",
        "https://hobbyjapan.games/splendor_duel/",
    ),
    "just-one": (
        "ジャスト・ワン", "仲間の連想を想像して、あえて違う一語を選びたい",
        "同じヒントは一つも残りません。別々の言葉を持ち寄って、回答者の一度の答えを支えます。2025年日本語版は3〜7人・20分。",
        "https://arclightgames.jp/product/707sjh/",
    ),
    "sea-salt-paper": (
        "シーソルト＆ペーパー", "確実に点を取るか、相手にもう一手を渡すかで迷いたい",
        "ストップならそのまま採点。ラストチャンスなら追いつかれるまでは大丈夫ですが、超えられると手札の通常点を受け取れません。2〜4人、約30分。",
        "https://hobbyjapan.games/sea_solt_and_paper/",
    ),
    "gobblet-gobblers": (
        "ゴブレットゴブラーズ", "隠れている駒を思い出し、次の一手で三つそろえたい",
        "上からは橙に見えても、下に青がいるかもしれません。持ち上げると相手の列が完成することもある、2人・約5分の被せ三目並べです。",
        "https://sugorokuya.jp/p/gobblet-gobblers",
    ),
    "codenames": (
        "コードネーム", "ひとことに複数の意味を託して、仲間の連想を待ちたい",
        "ヒントは一語と数。味方だけに通じる言い方を探し、仲間は何枚目で止めるかを相談します。2025年新版の標準は4人以上の対抗戦・約15分です。",
        "https://hobbyjapan.games/codename/",
    ),
    "king-of-tokyo-new": (
        "新・キング・オブ・トーキョー", "ダイスを振り直して狙いを変え、街であと一周粘るか決めたい",
        "街に入れば1点、次の手番をそこで迎えれば2点。ただし街の外からの攻撃は街に集まり、中ではハートの目で回復できません。対戦・脱落あり。2〜6人、約30分。",
        "https://hobbyjapan.games/shin_kot/",
    ),
    "dixit": (
        "ディクシット", "同じ絵でも頭に浮かぶ言葉が違う、その瞬間を楽しみたい",
        "語り手のヒントに似た絵をほかの人も混ぜます。全員が当てても語り手は0点。絵を見て想像を広げる、2021年日本語版は3〜8人・約30分です。",
        "https://hobbyjapan.games/dixit/",
    ),
    "splendor": (
        "宝石の煌き", "早めに買い物を楽にするか、いま威信を取るかを考えたい",
        "支払うチップは場に返りますが、買ったカードの色ボーナスは残ります。次の仕入れの値引きと、相手に市場のカードを取られる前の一手を考えるゲーム。国内改訂版は2〜4人・約30分・10歳以上。",
        "https://hobbyjapan.games/splendor/",
    ),
    "azul": (
        "アズール", "きれいに並べるだけでなく、取る数でもじっくり悩みたい",
        "欲しい色でも、同じ場所の分は全部取ります。壁で横と縦をつなぐ得点と、取りすぎた床の失点を見比べる、2〜4人・約30〜45分のタイル配置。",
        "https://hobbyjapan.games/azul/",
    ),
    "cascadia": (
        "カスカディア", "地形のつながりと動物の居場所を、一手で両方考えたい",
        "取るときは地形と動物を一組で。置くときはそれぞれ別の場所へ。ふたりでも、自分の地図を気持ちよく育てられる配置ゲーム。基本セットは1〜4人、30〜45分目安。",
        "https://www.alderac.com/cascadia/",
    ),
    "kingdomino": (
        "キングドミノ", "今の土地か、次の早い順番かで迷いたい",
        "番号が小さければ次の土地を早く選べます。大きい土地を取るだけでなく、同じ地形をつなげて王冠を活かす2〜4人の配置ゲーム。国内版メーカー目安15分です。",
        "https://tendaysgames.shop/?pid=128960191",
    ),
    "carcassonne": (
        "カルカソンヌ", "一枚ずつ地図を広げ、誰かの道が完成する瞬間を楽しみたい",
        "自分が置いた一枚で相手の道が完成することも。街を完成させる得点と、早めにコマを回収して置き直す判断が楽しい、2〜5人・約35分の配置ゲームです。",
        "https://www.mobius-games.co.jp/HansimGluck/Carcassonne21.html",
    ),
    "haigyo": (
        "ハゲタカのえじき", "全員でめくって、同じ数字が消える瞬間を楽しみたい",
        "高い札も同じ数字が出れば候補から外れます。プラスは残った最大、マイナスは残った最小。家族や友人と一斉に札を開く、2〜6人・約20分の読み合いです。",
        "https://www.mobius-games.co.jp/mobiusgames/Hagetaka.html",
    ),
    "patchwork": (
        "パッチワーク", "ぴったり埋めるのが好き",
        "布を選ぶたび時間が進む。今の穴に合う布を取るか、次の手番を早めるかを考える2人対戦です。",
        "https://hobbyjapan.games/patchwork/",
    ),
    "blokus": (
        "ブロックス", "相手と接しながら、角から陣地を広げたい",
        "同色は角でつなぎ、別色なら辺で接しても構いません。置ける場所が減っていく中、次に伸ばせる角を残す陣取りです。",
        "https://mattel.co.jp/toys/mattel_games/mattel_games-11132/",
    ),
    "nana-toridori": (
        "ナナトリドリ", "手札の順を変えず、次の組を育てたい",
        "間にある札を先に出すと、同じ数字が隣り合います。前の札を差し込む場所も大事。3〜6人用とパスが限られる2人用があります。",
        "https://arclightgames.jp/product/767toridori/",
    ),
    "geister": (
        "ガイスター", "駒を取るか、取らせるかを読みたい",
        "相手の良いおばけを取れば有利ですが、悪い4体を取ると負けます。正体を隠す2人用、20分の読み合いです。",
        "https://mobiusgames.shop-pro.jp/?pid=144929015",
    ),
    "penguin-party": (
        "ペンギンパーティ", "色の足場をつくり、置き場所を読みたい",
        "青と黄の上には青か黄。下に置いた1枚が、自分にも相手にも足場になります。2〜6人、15分です。",
        "https://www.newgamesorder.jp/games/penguinparty",
    ),
    "pig-10": (
        "ぴっぐテン", "数字を声に出して、ぴったり10をねらいたい",
        "10なら自分、11以上なら前の人が積み札を取ります。手札の数字だけでなく、0や5で次の人に残す数字も考える、約15分のカードゲームです。",
        "https://mobiusgames.shop-pro.jp/?pid=145076352",
    ),
    "quarto": (
        "クアルト", "置く手より、相手に渡す駒を読みたい",
        "背の高い駒が三つ並ぶと、次に高い駒を渡すことが危険になります。自分で置く駒を選べない2人専用の4目並べです。",
        "https://www.cast-japan.com/common/pdf/2016PLAY_final.pdf#page=14",
    ),
    "lost-cities": (
        "ロストシティ", "見送るか踏み出すか、読み合いたい",
        "遠征のカードは昇順。先に大きな数字を置くと小さな数字が使えなくなるので、始める時機を読む2人対戦です。",
        "https://www.groupsne.co.jp/products/bg/lostcities/original.html",
    ),
    "bandido": (
        "バンディド", "一緒に道をふさぎたい",
        "見えているトンネルにカードをつなぎ、すべての出口を閉じます。遠くで出口が増えないよう、置く向きを一緒に考えます。",
        "https://helvetiq.com/products/bandido",
    ),
    "the-mind": (
        "ザ・マインド", "言葉なしで息を合わせたい",
        "手札を見せず、会話で出す順を決めずに数字を小さい順で出します。今か、もう少し待つかが協力の中心です。",
        "https://arclightgames.jp/product/%E3%82%B6%E3%83%9E%E3%82%A4%E3%83%B3%E3%83%89/",
    ),
    "coyote": (
        "コヨーテ", "見えない1枚をめぐって駆け引きしたい",
        "自分の札だけ見えません。全員の札の合計を読み、数字を上げるか、前の人の宣言が合計を超えたと疑うかを選びます。",
        "https://www.newgamesorder.jp/games/coyote",
    ),
    "ito": (
        "ito（イト）", "同じお題で、感覚の違いを楽しみたい",
        "初代の「クモノイト」では、手札の数字を言わず、お題に沿った言葉に置き換えます。互いのたとえを聞き、小さいと思う札から協力して出します。",
        "https://arclightgames.jp/product/ito/",
    ),
    "scout": (
        "SCOUT", "並べ替えられない手札で、強い組を育てたい",
        "配られた手札の順番はそのまま。場の端から取った札をどこに差すと、隣り合う同じ数字や連番がつながるかを考えます。オインク版は約20分です。",
        "https://oinkgames.com/ja/games/analog/scout/",
    ),
    "love-letter": (
        "ラブレター 第2版", "いま使う1枚と、最後に残す1枚を読み合いたい",
        "1枚引き、2枚のうち1枚を使います。出した札の効果で仕掛けるか、勝負に強い札を残すか。第2版の基本ゲームは公式で約5分です。",
        "https://arclightgames.jp/product/246loveletter/",
    ),
    "6nimmt": (
        "ニムト", "全員で札を開き、読みがひっくり返る瞬間を楽しみたい",
        "選んだ札を同時に公開し、小さい数字から置きます。途中で別の人が5枚目を置くと、安全だと思った札が6枚目に。通常版は2〜10人、国内案内は約30分です。",
        "https://www.mobius-games.co.jp/Amigo/6nimmt.htm",
    ),
    "lama": (
        "ラマ", "続けるか、傷が浅いうちに降りるかを考えたい",
        "場が6で出せる札がない。次に賭けて1枚引くか、残った札の失点だけで降りるか。通常日本語版は2〜6人、20分です。",
        "https://www.mobius-games.co.jp/Amigo/LAMA.html",
    ),
    "onsoku-hanten": (
        "音速飯店", "声をそろえるより、早い一声で割り込みたい",
        "順番はなく、始まった料理の続きを誰でも出せます。『チャー』に誰かが『ハン』を続けたら完成。札の名前が飛び交う早出し勝負です。",
        "https://sugorokuya.jp/p/onsoku-hanten",
    ),
    "nanjamonja": (
        "ナンジャモンジャ", "みんなで変な名前を付けて、思い出せるか笑いたい",
        "初めての絵には好きな名前を付けます。同じ絵が戻ってきたら、めくった人に限らず、先に正しい名前を呼んだ人が場の山を取ります。1箱で15分です。",
        "https://sugorokuya.jp/p/nanjamonja/",
    ),
    "the-game": (
        "ザ・ゲーム 第2版", "数字を明かさず、仲間の出し先を残したい",
        "手札の数字は伏せたまま、どの列を進めすぎないか相談できます。誰かの1枚が列をちょうど10戻し、別の人にも出し先が生まれます。基本ゲームは1〜5人です。",
        "https://www.arclight.co.jp/ag/data/TheGame2ed_WebRule_JPN.pdf",
    ),
}
SCENES = {
    "two-player": ("2人で遊ぶ", "#two-player-quick-filter", ("qwirkle", "wavelength", "mysterium-park", "harmonies", "sagrada", "ticket-ride-europe", "dragomino", "hanabi", "dobble", "geistesblitz", "jaipur", "sky-team", "codenames-duet", "splendor-duel", "gobblet-gobblers", "sea-salt-paper", "patchwork", "lost-cities", "quarto", "blokus", "nana-toridori", "penguin-party", "geister", "carcassonne", "kingdomino", "cascadia", "azul", "splendor", "king-of-tokyo-new", "bomb-busters", "mandala", "zogen", "zombie-kidz", "challengers", "pandemic", "cat-in-the-box")),
    "friends": ("友達と遊ぶ", "", ("wavelength", "mysterium-park", "catan", "insider-game", "the-crew-deep-sea", "dixit", "king-of-tokyo-new", "codenames", "sea-salt-paper", "just-one", "deep-sea-adventure-boost", "geistesblitz", "bomb-busters", "zogen", "challengers", "pandemic", "cat-in-the-box")),
    "family": ("家族で遊ぶ", "", ("nmbr9", "qwirkle", "harmonies", "dragomino", "just-one", "catan", "dobble", "geistesblitz", "gobblet-gobblers", "blokus", "pig-10", "nana-toridori", "penguin-party", "haigyo", "carcassonne", "kingdomino", "dixit", "king-of-tokyo-new", "deep-sea-adventure-boost", "zogen", "zombie-kidz")),
    "first-meeting": ("初対面で遊ぶ", "", ("codenames", "insider-game")),
    "short": ("20分以内から選ぶ", "#short-time-finder", ("love-letter", "scout", "nmbr9", "insider-game", "the-crew-deep-sea", "dobble", "dragomino", "sky-team", "codenames-duet", "gobblet-gobblers", "lama", "bandido", "the-mind", "nanjamonja", "onsoku-hanten", "quarto", "pig-10", "nana-toridori", "penguin-party", "geister", "haigyo", "mandala", "zogen", "zombie-kidz")),
    "long": ("じっくり遊ぶ", "", ("catan", "wingspan", "ticket-ride-europe", "challengers", "pandemic")),
    "solo": ("1人で遊ぶ", "", ("nmbr9", "wingspan", "sagrada", "harmonies", "challengers")),
    "think": ("じっくり考える", "", ("nmbr9", "qwirkle", "harmonies", "sagrada", "wingspan", "ticket-ride-europe", "bomb-busters", "mandala", "cat-in-the-box")),
    "laugh": ("笑えるゲームから選ぶ", "", ("nanjamonja", "onsoku-hanten")),
    "cooperative": ("協力して遊ぶ", "", ("mysterium-park", "the-crew-deep-sea", "hanabi", "sky-team", "codenames-duet", "just-one", "bandido", "the-mind", "ito", "the-game", "bomb-busters", "zombie-kidz", "pandemic")),
    "large-group": ("大人数で遊ぶ", "", ("wavelength", "coyote", "ito", "6nimmt")),
    "couple": ("ふたりで過ごす場面から選ぶ", "", ("jaipur", "splendor-duel", "sea-salt-paper", "patchwork", "bandido", "geister", "cascadia", "azul", "splendor", "mandala")),
}



PANEL_STYLE = """<style>
#experience-choices{margin-top:2.2rem}
.experience-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:1rem}
.experience-card{min-width:0;scroll-margin-top:110px;background:#fffdf8;color:#253945;border:1px solid #ded2ba;border-radius:14px;padding:16px 18px}
.experience-card h3{margin:0 0 7px;font-size:1.15rem;line-height:1.45}
.experience-card p{margin:0 0 .35rem;color:#344a57;line-height:1.75}
.experience-card a{display:inline-flex;align-items:center;min-height:44px;color:#255468;text-decoration:underline;text-underline-offset:.18em}
.experience-card a:focus-visible,#rule-discovery a:focus-visible{outline:2px solid #934c27;outline-offset:3px}
.experience-related{display:flex;flex-wrap:wrap;column-gap:1rem;border-top:1px solid #ece4d4;font-size:.88rem}
@media(max-width:690px){.experience-grid{grid-template-columns:1fr}.experience-card{padding:14px}}
</style>"""


def guide_path(key):
    return f"guides/rules/{key}/"


def focus_path(key):
    return f"{ATLAS}#experience-{key}"


def link(u, e, path, text):
    return f'<a class="text-link" href="{e(u(path))}">{e(text)}</a>'


def scene_link(sid, u, e, key=None):
    label, anchor, _ = SCENES[sid]
    if sid == "large-group" and key == "6nimmt":
        label, anchor = "大人数向けを人数別に比較する", "#group-size-comparison"
    return link(u, e, f"scenes/{sid}/{anchor}", label)


def cards(keys, u, e, scene=False, sid=None):
    parts = []
    for key in keys:
        name, preference, description, _ = TITLE[key]
        related = (
            [link(u, e, focus_path(key), "この体験を仕組み図鑑で見る")] if scene else
            [scene_link(sid, u, e, key) for sid, (_, _, games) in SCENES.items() if key in games]
        )
        if key == "cat-in-the-box":
            related.insert(0, link(u, e, guide_path(key) + "#cbx-trick", "青の5を出せないとき、黄の5を選ぶ一手を見る"))
        if key == "pandemic":
            related.insert(0, link(u, e, guide_path(key) + "#pd-chain", "4個目を置かずに連鎖する一手を図で見る"))
        if key == "challengers":
            related.insert(0, link(u, e, guide_path(key) + "#ch-tie", "同点で旗が動く場面を図で見る"))
            if sid in {"solo", "two-player"}:
                related.append(link(u, e, guide_path(key) + "#ch-modes", "1人・2人の勝敗の違いを読む"))
        if key == "zombie-kidz":
            related.insert(0, link(u, e, guide_path(key) + "#zk-meet", "ひとりで門を閉められない理由を図で見る"))
        if key == "zogen":
            related.insert(0, link(u, e, guide_path(key) + "#zg-diff", "数が変わらない入れ替えがだめな理由を見る"))
        if key == "mandala":
            related.insert(0, link(u, e, guide_path(key) + "#md-six", "6色目を置いたのに、なぜ相手が先に取る？"))
        if key == "bomb-busters":
            related.insert(0, link(u, e, guide_path(key) + "#bb-match", "仲間の青い5を探す、一手の図解を見る"))
        if key == "nmbr9":
            related.insert(0, link(u, e, guide_path(key) + "#nm-support", "下の1枚に全部乗っても置けない理由を図で見る"))
        if key == "qwirkle":
            related.insert(0, link(u, e, guide_path(key) + "#qw-junction", "青いアーチ一枚が、縦と横で6点になる図を見る"))
        if key == "wavelength":
            related.insert(0, link(u, e, guide_path(key) + "#wl-example", "「放課後の商店街」、右か左かを図で見る"))
        if key == "mysterium-park":
            related.insert(0, link(u, e, guide_path(key) + "#mp-clue", "同じ絵の「光」と「雨」、どう読み分ける？"))
        if key == "harmonies":
            related.insert(0, link(u, e, guide_path(key) + "#ha-height", "同じ緑でも、どの高さの木なら動物が来る？"))
        if key == "sagrada":
            related.insert(0, link(u, e, guide_path(key) + "#sg-neighbor", "空いた一マスに、青・緑・紫のどれが入る？"))
        if key == "ticket-ride-europe":
            related.insert(0, link(u, e, guide_path(key) + "#te-tunnel", "トンネルの紫3枚に、なぜ追加2枚が必要？"))
        if key == "wingspan":
            related.insert(0, link(u, e, guide_path(key) + "#wn-chain", "湿地で引いたあと、右の鳥から戻る理由を見る"))
        if key == "catan":
            related.insert(0, link(u, e, guide_path(key) + "#ct-market", "木材を渡すか、街道を伸ばすかを図で見る"))
        if key == "insider-game":
            related.insert(0, link(u, e, guide_path(key) + "#in-replay", "助かった質問が、正解後に気になる理由を見る"))
        if key == "the-crew-deep-sea":
            related.insert(0, link(u, e, guide_path(key) + "#cd-pass", "緑の1を選んで仲間に一巡を渡す図を見る"))
        if key == "geistesblitz":
            related.insert(0, link(u, e, guide_path(key) + "#gb-eliminate", "いすが写真にないのに、赤いいすを取る理由を見る"))
        if key == "dobble":
            related.insert(0, link(u, e, guide_path(key) + "#do-match", "大きさが違う風車を、なぜ同じ印と数える？"))
        if key == "dragomino":
            related.insert(0, link(u, e, guide_path(key) + "#dg-two-eggs", "一枚置いて、たまごが二つになる理由を見る"))
        if key == "hanabi":
            related.insert(0, link(u, e, guide_path(key) + "#hn-signal", "「赤」が2枚あるとき、何枚を指す？"))
        if key == "jaipur":
            related.insert(0, link(u, e, guide_path(key) + "#ja-ledger", "布を今売るか、もう一枚待つかを図で見る"))
        if key == "codenames-duet":
            related.insert(0, link(u, e, guide_path(key) + "#du-facing", "同じ「灯台」が当たりにもなる理由を図で見る"))
        if key == "sky-team":
            related.insert(0, link(u, e, guide_path(key) + "#st-example", "同じ4と2で、傾きと速度がどう変わる？"))
        if key == "deep-sea-adventure-boost":
            related.insert(0, link(u, e, guide_path(key) + "#db-boost", "同じ3・3・2で、空気1つを使うとどうなる？"))
        if key == "splendor-duel":
            related.insert(0, link(u, e, guide_path(key) + "#sd-line", "斜めの3個は取れて、金は飛び越せない理由を見る"))
        if key == "just-one":
            related.insert(0, link(u, e, guide_path(key) + "#jo-cut", "「星」が二つ、回答者に残るヒントは？"))
        if key == "sea-salt-paper":
            related.insert(0, link(u, e, guide_path(key) + "#ss-tide", "8点が8・11・3点に分かれる図を見る"))
        if key == "gobblet-gobblers":
            related.insert(0, link(u, e, guide_path(key) + "#gg-lift", "持ち上げた瞬間、青の三目ができる理由を図で見る"))
        if key == "codenames":
            related.insert(0, link(u, e, guide_path(key) + "#cn-example", "「惑星・2」で、望遠鏡を選ばない理由を図で見る"))
        if key == "king-of-tokyo-new":
            related.insert(0, link(u, e, guide_path(key) + "#kt-swap", "街の内と外。同じ攻撃の目が誰に届く？"))
        if key == "dixit":
            related.insert(0, link(u, e, guide_path(key) + "#dx-score", "正解したのに、さらに2点入るのはなぜ？"))
        if key == "splendor":
            related.insert(0, link(u, e, guide_path(key) + "#sl-ledger-example", "青2・白1が、青1・白1になる理由"))
        if key == "azul":
            related.insert(0, link(u, e, guide_path(key) + "#az-cross", "交差するタイル1枚で、なぜ5点？"))
        if key == "cascadia":
            related.insert(0, link(u, e, guide_path(key) + "#cas-corridor", "森が4枚でも3点になる理由を図で見る"))
        if key == "kingdomino":
            related.insert(0, link(u, e, guide_path(key) + "#kd-score", "同じ森でも、斜めでつながらないと何点？"))
        if key == "carcassonne":
            related.insert(0, link(u, e, guide_path(key) + "#cc-join", "相手の一枚で自分の道が完成する例を見る"))
        if key == "haigyo":
            related.insert(0, link(u, e, guide_path(key) + "#hg-collision", "13が重なると、＋点は誰が取る？"))
        if key == "lost-cities":
            related.insert(0, link(u, e, guide_path(key) + "#lc-wager", "遠征の赤字も2倍。賭けの得点を図で見る"))
        if key == "patchwork":
            related.insert(0, link(u, e, guide_path(key) + "#pw-tempo", "追いつくか追い越すか。次の手番を図で見る"))
        if scene and key == "love-letter":
            related.insert(0, link(u, e, guide_path(key) + "#ll-last-draw", "山札が空になったあと、最後の一手を見る"))
        if key == "bandido":
            related.insert(0, link(u, e, guide_path(key) + "#bd-no-fit", "どの札もつながらないときの挽回を見る"))
        if key == "the-mind":
            related.insert(0, link(u, e, guide_path(key) + "#mind-recover", "飛ばした札が2枚なら、残りをどう続ける？"))
        if key == "the-game":
            related.insert(0, link(u, e, guide_path(key) + "#tg-signal", "仲間の出し先を残す、言っていい相談を見る"))
        if key == "lama":
            related.insert(0, link(u, e, guide_path(key) + "#lama-stop", "場が6。引くか、5失点で降りるかを見る"))
        if key == "coyote":
            related.insert(0, link(u, e, guide_path(key) + "#cy-fox", "同じ最大値が二つ。キツネで消える札を見る"))
        if key == "onsoku-hanten":
            related.insert(0, link(u, e, guide_path(key) + "#os-service", "「チャー」のあと、どの声が続く？"))
        if key == "blokus":
            related.insert(0, link(u, e, guide_path(key) + "#bk-corners", "角はつながる。辺で接する場合を図で比べる"))
        if key == "nana-toridori":
            if sid == "two-player":
                related.insert(0, link(u, e, guide_path(key) + "#nt-duel", "2人用では、パスに使える札が2枚。その違いを見る"))
            else:
                related.insert(0, link(u, e, guide_path(key) + "#nt-join", "離れた2を、真ん中の3からつなげる図を見る"))
        if key == "geister":
            related.insert(0, link(u, e, guide_path(key) + "#gs-capture", "同じ1マスで勝ち負けが逆になる場面を見る"))
        if key == "penguin-party":
            related.insert(0, link(u, e, guide_path(key) + ("#pp-two" if sid == "two-player" else "#pp-stack"), "2人用では最下段が何枚になる？" if sid == "two-player" else "青と黄の上に置ける色を図で見る"))
        if key == "pig-10":
            related.insert(0, link(u, e, guide_path(key) + "#p10-ten", "10なら自分、11なら前の人。その一手を比べる"))
        if key == "quarto":
            related.insert(0, link(u, e, guide_path(key) + "#qt-handoff", "どの駒を渡すと、相手に4目が揃う？"))
        if key == "nanjamonja":
            related.insert(0, link(u, e, guide_path(key) + "#nm-example", "名前を思い出せたら、何枚取れる？"))
        if key == "ito":
            related.insert(0, link(u, e, guide_path(key) + "#ito-momo", "最終ステージで、みんなのたとえをそろえる目安を見る"))
        if key == "6nimmt":
            related.insert(0, link(u, e, guide_path(key) + "#sn-sixth", "先に1枚置かれて、6枚目になる場面を見る"))
        if scene and key == "scout":
            related.insert(0, link(u, e, guide_path(key) + "#sc-two", "2人用は、スカウトしても手番が続く"))
        parts.append(
            f'<article class="experience-card" id="experience-{e(key)}">'
            f'<h3>{e(preference)}</h3><p>{e(description)}</p>'
            f'<p>{link(u, e, guide_path(key), name + "の遊び方を見る")}</p>'
            f'<div class="experience-related">{"".join(related)}</div></article>'
        )
    return PANEL_STYLE + '<div class="experience-grid">' + "".join(parts) + '</div>'


def atlas_experiences(u, e):
    return (
        '<section id="experience-choices" aria-labelledby="experience-title">'
        '<h2 id="experience-title">遊びたい体験から作品を探す</h2>'
        '<p>仕組みが似ていても、面白いと感じる瞬間は違います。今やってみたいことから、実際の一手を見てみましょう。</p>'
        + cards(TITLE, u, e) + '</section>'
    )


def scene_experiences(sid, u, e):
    if sid not in SCENES:
        return ""
    comparison = (
        '<p class="small scene-compare-route"><a class="text-link" style="display:inline-flex;align-items:center;min-height:44px" href="'
        + e(u(ATLAS + "#compare-cooperation"))
        + '">協力するとき、黙って待つ遊びと声で助ける遊びを比べる</a></p>'
    ) if sid == "cooperative" else ""
    return (
        '<section class="section" id="scene-experience-choices" aria-labelledby="scene-experience-title">'
        '<h2 id="scene-experience-title">遊んでいる場面を想像して選ぶ</h2>'
        + comparison + cards(SCENES[sid][2], u, e, scene=True, sid=sid) + '</section>'
    )


def related_experience(key, u, e):
    if key not in TITLE:
        return ""
    items = [link(u, e, focus_path(key), "仕組み図鑑で、楽しさの違いを見る")]
    items += [scene_link(sid, u, e, key) for sid, (_, _, games) in SCENES.items() if key in games]
    return (
        '<nav class="section" id="rule-discovery" aria-labelledby="rule-discovery-title">'
        '<h2 id="rule-discovery-title">次は、遊びたい体験から選ぶ</h2><ul>'
        + "".join(f"<li>{a}</li>" for a in items) + "</ul></nav>"
    )


def cooperative_table_compare(u, e):
    """Two existing illustrated guides distinguish different kinds of cooperation."""
    cases = (
        (
            "quiet", "タイミングを待つ", "ザ・マインド",
            "順番は決まっていません。誰が次に出すか、数字や合図で相談せず、互いの間合いを読む遊びです。",
            "#mind-play", "順番を決めない出し方を見る",
            '<path d="M8 37H89" stroke="#ae9c77" stroke-width="1.5" stroke-dasharray="2 4"/>'
            '<circle cx="24" cy="37" r="8" fill="#446563"/><circle cx="48" cy="37" r="9" fill="#e2c190" stroke="#705b48" stroke-width="1.5"/>'
            '<circle cx="74" cy="37" r="8" fill="#446563"/><path d="M47 10v8m-15 2 5 5m27-5-5 5" stroke="#947a52" stroke-width="2" stroke-linecap="round"/>',
        ),
        (
            "talk", "仲間の出し先を残す", "ザ・ゲーム 第2版",
            "手札の数字を特定させることはできませんが、どの列を進めすぎないかは相談できます。",
            "#tg-signal", "場の62を使って、伝えられることを見る",
            '<path d="M12 43h68m-57 9h47" stroke="#975f45" stroke-width="1.8" stroke-linecap="round" opacity=".65"/>'
            '<path d="M22 14h52q6 0 6 6v11q0 6-6 6H52l-8 6v-6H22q-6 0-6-6V20q0-6 6-6Z" fill="#f7d9a5" stroke="#8b523a" stroke-width="1.7"/>'
            '<path d="M30 25h35m-34 5h15" stroke="#7e5543" stroke-width="2" stroke-linecap="round"/>',
        ),
    )
    blocks = []
    for key, row in zip(("the-mind", "the-game"), cases, strict=True):
        palette, heading, name, copy, target, label, drawing = row
        blocks.append(
            f'<article class="coop-compare-card job-{palette}" aria-labelledby="coop-choice-{key}">'
            f'<div class="coop-compare-header"><svg width="98" height="62" viewBox="0 0 98 62" aria-hidden="true" focusable="false">{drawing}</svg>'
            f'<div><h4 id="coop-choice-{key}">{e(heading)}</h4><p>{e(name)}</p></div></div>'
            f'<p>{e(copy)}</p>{link(u, e, guide_path(key) + target, label)}</article>'
        )
    return (
        '<section class="coop-mechanism-compare" id="compare-cooperation" aria-labelledby="coop-mechanism-title">'
        '<h3 id="coop-mechanism-title">同じ協力でも、声の使い方が違う</h3>'
        '<p>黙って息を合わせるか、声をかけて仲間を助けるか。面白さの違いを比べます。</p>'
        '<div class="coop-compare-grid">' + "".join(blocks) + '</div>'
        '<p class="coop-compare-exit">' + link(u, e, "guides/two-player-cooperative/", "2人で協力できる作品を人数・時間で比べる") + '</p>'
        '</section>'
        '<style>'
        '#compare-cooperation{scroll-margin-top:110px;margin:1.35rem 0 2rem;padding:clamp(14px,3vw,24px);border:1px solid #d4cbb9;border-radius:17px;background:#fff8e9;color:#263c41}'
        '#compare-cooperation h3{font-size:clamp(1.22rem,3.2vw,1.5rem);line-height:1.4;margin:0 0 .4rem}'
        '#compare-cooperation p,.coop-compare-card p{line-height:1.7;margin:.25rem 0 .45rem}'
        '.coop-compare-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:.85rem 0}'
        '.coop-compare-card{min-width:0;padding:12px;border-radius:13px;border:1px solid #cbbd9e;background:#edf1e8}'
        '.coop-compare-card.job-talk{background:#f8ebe0}.coop-compare-header{display:flex;gap:.5rem;align-items:center}'
        '.coop-compare-header svg{flex:none;width:clamp(55px,9vw,92px);height:auto}'
        '.coop-compare-header h4{margin:0;font-size:1.04rem;line-height:1.4}.coop-compare-header p{font-size:.88rem;font-weight:650;margin:0}'
        '#compare-cooperation a{min-height:44px;display:inline-flex;align-items:center;text-decoration:underline;text-underline-offset:.17em;color:#234c5b}'
        '#compare-cooperation a:focus-visible{outline:2px solid #80401e;outline-offset:3px}'
        '@media(max-width:680px){.coop-compare-grid{grid-template-columns:1fr}}'
        '</style>'
    )
