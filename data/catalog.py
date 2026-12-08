def g(game_id,title,pmin,pmax,tmin,tmax,age,ratings,appeal,how,scenes,query,tags=""):
    d,s,l,c,e,co,b,cp,f,ch,lg,p,sp=[int(x) for x in ratings]
    steps=how.split("|")
    scene_list=scenes.split("|")
    return {
        "game_id":game_id,"title":title,"players_min":pmin,"players_max":pmax,
        "play_time_min":tmin,"play_time_max":tmax,"age":age,
        "difficulty":d,"strategy":s,"luck":l,"conversation":c,"excitement":e,
        "cooperation":co,"beginner":b,"couple":cp,"family":f,"children":ch,
        "large_group":lg,"party":p,"short_play":sp,
        "description":appeal,"appeal":appeal,"atmosphere":appeal,
        "how_to_play":steps,"recommended_scene":scene_list,
        "rakuten_query":query,"tags":[x for x in tags.split("|") if x],
    }

def supports_players(game, count):
    maximum = game['players_max']
    return game['players_min'] <= count and (count <= maximum if maximum is not None else
        game.get('players_open_ended') is True and bool(game.get('players_source')))


def player_label(game):
    if game['players_max'] is None:
        return f"{game['players_min']}人以上" if game.get('players_open_ended') and game.get('players_source') else '人数未確認'
    if game['players_min'] == game['players_max']:
        return f"{game['players_min']}人対応"
    return f"{game['players_min']}〜{game['players_max']}人"


GAMES=[
g("catan","カタン",3,4,60,60,8,"3434413143121","資源交換のひと言から毎回ドラマが生まれる定番戦略ゲーム。","出目に合う土地から全員が資源を受け取る|資源を交換して街道や開拓地を建てる|自分の手番で10点以上に達すれば勝ち","友達とじっくり|家族の休日|戦略ゲーム","カタン スタンダード ボードゲーム","friends|family|strategy"),
g("carcassonne","カルカソンヌ",2,5,35,45,7,"2422314454222","タイルを置くだけなのに先読みが止まらない。","地形タイルを1枚引く|絵がつながるように置く|完成した地形から得点する","夫婦で30分|家族|配置ゲーム","カルカソンヌ 日本語版 ボードゲーム","couple|family|strategy"),
g("splendor","宝石の煌き",2,4,30,30,10,"2412314443112","軽いルールでしっかり考えられる宝石集め。","宝石トークンを取る|宝石でカードを買う|誰かが15点に達したラウンドの終了時、最も得点が高い人が勝ち","夫婦|友達|初心者戦略","宝石の煌き 日本語版 ボードゲーム","couple|friends|strategy"),
g("dobble","ドブル",2,8,15,15,6,"1123513554555","見つけた瞬間に声が出る反射神経ゲーム。","カードを2枚見る|共通するマークを探す|先に見つけて宣言する","小学生|短時間|大人数","ドブル 日本語版 ボードゲーム","children|family|large_group|beginner"),
g("ito","ito",2,10,30,30,8,"1125545444554","価値観のズレがそのまま笑いになる会話ゲーム。","秘密の数字を受け取る|お題に沿って数字の大きさを言葉で表す|相談して数字順に並べる","初対面|友達|大人数","ito アークライト ボードゲーム","friends|family|large_group|beginner"),
g("ito-rainbow","ito レインボー",2,14,5,15,8,"1125545444555","大人数ほど価値観のズレが面白い短時間版。","数字カードを受け取る|お題で数字感を表現する|みんなで順番を予想する","大人数|初対面|短時間","ito レインボー ボードゲーム","friends|large_group|beginner"),
g("nanjamonja","ナンジャモンジャ",2,6,15,15,4,"1124513554455","変な名前を付けた瞬間からもう面白い。","新しいキャラに名前を付ける|同じキャラが出たら名前を呼ぶ|早く正しく呼んだ人がカードを取る","子ども|家族|笑いたい","ナンジャモンジャ ボードゲーム","children|family|friends|beginner"),
g("hannin-wa-odoru","犯人は踊る",3,8,10,20,8,"1224513444555","犯人カードが誰の手にあるか最後まで読めない。","カードを配る|順番にカード効果を使う|探偵で犯人を当てるか犯人が逃げ切る","友達|大人数|短時間","犯人は踊る ボードゲーム","friends|large_group|party"),
g("codenames","コードネーム",4,8,15,30,10,"2344512334554","一言ヒントで仲間と頭がつながるチーム戦。","2チームに分かれる|ヒント役が一言と数字を伝える|仲間が正しい単語を当てる","友達|大人数|初対面","コードネーム 日本語版 ボードゲーム","friends|large_group|party"),
g("codenames-duet","コードネーム：デュエット",2,2,15,30,10,"2343425552224","2人で相談しながら単語を当てる協力型。","2人で盤面を見る|交互に一言ヒントを出す|時間内にすべての正解語を当てる","夫婦|カップル|協力","コードネーム デュエット 日本語版","couple|cooperative"),
g("love-letter","ラブレター",2,5,5,5,10,"2223424543235","手元の1枚をどう使うか、短い手番で読み合いを楽しむカードゲーム。","カードを1枚引く|1枚使って効果を処理する|最後まで残るか最も強い札で勝つ","2人|短時間|駆け引き","ラブレター 第2版 アークライト","couple|friends|short"),
g("coyote","コヨーテ",2,10,15,30,10,"1234543444554","自分だけ見えない数字を読むハッタリ勝負。","数字カードを額に出す|場の合計を予想して数字を上げる|無理だと思ったらコヨーテを宣言","友達|大人数|笑える","コヨーテ ボードゲーム","friends|large_group|party"),
g("haa-game","はぁって言うゲーム",3,8,15,30,8,"1125553444554","同じ一言なのに演技だけで意味が変わる。","お題と演技指示を確認する|声と表情だけで演じる|ほかの人がどの意味か当てる","飲み会|友達|初対面","はぁって言うゲーム","friends|large_group|party"),
g("ubongo","ウボンゴ",1,4,20,30,8,"2322414554233","ピースがハマった瞬間が気持ちいいパズル競争。","問題カードを選ぶ|指定ピースを枠にはめる|早く完成して宝石を得る","家族|小学生|頭を使う","ウボンゴ スタンダード ボードゲーム","family|children|strategy"),
g("blokus","ブロックス",2,4,20,30,7,"2421314553123","角だけでつなぐ簡単ルールが奥深い。","自分の色のピースを持つ|同色同士は角だけ接するよう置く|より多く置けた人が有利","家族|2人|頭を使う","ブロックス ボードゲーム","family|children|strategy"),
g("word-basket","ワードバスケット",2,8,10,20,10,"2124543444555","しりとりがリアルタイム競技になる。","場の文字を確認する|手札の文字で始終文字が合う言葉を言う|カードを出し切れば勝ち","友達|短時間|言葉遊び","ワードバスケット ボードゲーム","friends|party|short"),
g("onsoku-hanten","音速飯店",2,6,15,15,6,"1114544554555","中華料理名を叫びながらカードを出すスピード勝負。","手札を持つ|場につながる音のカードを素早く出す|先に手札をなくす","家族|友達|笑える","音速飯店 カードゲーム","family|friends|party|short"),
g("6nimmt","ニムト",2,10,30,45,8,"2333434443542","数字を1枚出すだけなのに全員の読みがぶつかる。","手札から1枚選ぶ|全員同時に公開する|数字順に列へ置き6枚目なら列を取る","友達|大人数|定番","ニムト 6 nimmt 日本語版","friends|large_group|strategy"),
g("skull","スカル",3,6,15,30,10,"2313532344544","ブラフだけで盛り上がるシンプルな度胸試し。","手元のディスクを伏せる|何枚めくれるか競り上げる|宣言枚数を安全にめくれば成功","友達|飲み会|駆け引き","スカル 2023年新版 日本語版 3558380108337","friends|party"),
g("just-one","ジャスト・ワン",3,7,20,30,8,"1115544554553","ヒントがかぶると消える協力ワードゲーム。","回答者以外が一語ヒントを書く|同じヒントは除外する|残ったヒントで答えを当てる","家族|友達|協力","ジャストワン 日本語版 ボードゲーム","family|friends|cooperative"),
g("the-mind","ザ・マインド",2,4,20,20,8,"1221534543434","会話なしで数字を順に出す不思議な協力感。","数字カードを配る|相談せず小さい順と思った時に出す|全員のカードを順番通り出せれば成功","夫婦|友達|協力","ザ マインド ボードゲーム","couple|friends|cooperative"),
g("hanabi","花火",2,5,20,30,8,"2432534443433","自分の手札だけ見えない協力カードゲーム。","自分以外の手札を見る|限られたヒントを伝える|色ごとに数字を順番に並べる","協力|家族|考える","花火 HANABI ボードゲーム","family|cooperative|strategy"),
g("dixit","ディクシット",3,8,30,45,8,"1125523444542","絵を見て浮かぶ言葉から人柄が見える。","語り手が絵に一言つける|他の人も似た絵を混ぜる|語り手の絵を当てる","家族|友達|会話","ディクシット 日本語版","family|friends|party"),
g("sushi-go-party","スシゴー パーティ",2,8,20,30,8,"2233434554543","かわいい寿司を回して集めるドラフトゲーム。","手札から1枚選ぶ|残りを隣へ回す|組み合わせで得点する","家族|友達|大人数","Gamewright Sushi Go Party","family|friends|large_group"),
g("scout","SCOUT",2,5,20,20,9,"2432323543334","手札の並び替え禁止が悩ましいカードゲーム。","配られた手札順を保つ|場より強い組を出すか1枚取る|手札を減らして得点する","友達|短時間|カード好き","SCOUT オインクゲームズ","friends|strategy|short"),
g("insider-game","インサイダー・ゲーム",4,8,15,15,9,"1225542444554","答えを知る内通者を会話から探す。","マスターとインサイダーがお題を知る|5分以内に質問でお題を当てる|正解後に全員でインサイダーを探す","友達|初対面|大人数","インサイダーゲーム オインクゲームズ","friends|large_group|party"),
g("fake-artist","エセ芸術家ニューヨークへ行く",5,10,20,30,8,"1125552344553","1本ずつ線を描きエセ芸術家を見破る。","お題を共有するが1人だけ知らない|順番に線を1本描く|お題を知らない人を投票する","大人数|友達|笑える","エセ芸術家ニューヨークへ行く","friends|large_group|party"),
g("cockroach-poker","ごきぶりポーカー",2,6,20,30,8,"1324543444543","嘘をつくか見抜くかだけで笑えるブラフゲーム。","カードを伏せて誰かへ渡す|内容を宣言する|受け手は本当か嘘かを判断する","友達|飲み会|ブラフ","ごきぶりポーカー 日本語版","friends|party"),
g("geistesblitz","おばけキャッチ",2,8,20,30,8,"1123514554554","条件に合うコマを最速でつかむ反射神経ゲーム。","カードをめくる|条件に合うコマを判断する|一番早く正しいコマを取る","家族|子ども|友達","おばけキャッチ 日本語版","family|children|friends"),
g("quarto","クアルト",2,2,15,15,6,"2511115531114","相手が渡した駒を置く2人専用の美しい頭脳戦。","相手に置かせる駒を選ぶ|渡された駒を盤面へ置く|共通特徴4個を一直線に並べたら勝ち","夫婦|2人|頭を使う","クアルト ボードゲーム","couple|strategy"),
g("gobblet-gobblers","ゴブレットゴブラーズ",2,2,5,5,5,"2311215551115","かぶせて動かせる○×ゲーム。","自分のコマを置く|大きいコマで小さいコマをかぶせる|3つ一直線で勝ち","親子|2人|短時間","ゴブレットゴブラーズ","couple|children|family|short"),
g("patchwork","パッチワーク",2,2,30,30,8,"3511215531112","布タイルを買って自分だけの盤面を作る2人戦。","ボタンで布タイルを買う|自分の盤面へ配置する|空きマスを減らし得点を競う","夫婦|2人|じっくり","パッチワーク 日本語版 ボードゲーム","couple|strategy"),
g("jaipur","ジャイプル",2,2,30,30,12,"3432314531113","商品を集めて売るテンポのよい2人専用商売ゲーム。","市場から商品かラクダを取る|同種商品をまとめて売る|より多く得点してラウンドを取る","夫婦|2人|駆け引き","ジャイプル ボードゲーム 日本語版","couple|strategy"),
g("lost-cities","ロストシティ",2,2,30,30,10,"3432314531113","出すか捨てるかの悩みが濃い2人カードゲーム。","カードを遠征に出すか捨てて、手札を補充する|各色の数字カードを小さい順に並べる|開始した遠征ごとに20点のコストを引いて得点を計算する","夫婦|2人|カード","ロストシティ ボードゲーム","couple|strategy"),
g("azul","アズール",2,4,30,45,8,"2431214543122","美しいタイルを取り合う見た目も強い戦略ゲーム。","中央から同色タイルを取る|自分の列へためる|完成列を壁へ移し得点する","夫婦|家族|見た目重視","アズール 日本語版 ボードゲーム","couple|family|strategy"),
g("pandemic","パンデミック",2,4,45,60,8,"3432543443221","世界を救うため役割分担する王道協力ゲーム。","都市を移動する|感染を治療しカードを集める|4つの治療薬を完成させる","家族|友達|協力","パンデミック 新たなる試練 日本語版","family|friends|cooperative"),
g("the-crew-deep-sea","ザ・クルー 深海に眠る遺跡",2,5,20,20,10,"3442542333233","相談制限のある協力トリックテイキング。","ミッション条件を確認する|順番にカードを出す|指定条件を全員で達成する","友達|協力|カード好き","ザ クルー 深海に眠る遺跡 日本語版","friends|cooperative|strategy"),
g("heat","ヒート",1,6,45,60,10,"3432313333121","スピードを上げすぎると曲がれないレースゲーム。","速度カードを選ぶ|車を進める|カーブの速度制限と熱管理をしながらゴールを目指す","友達|家族|じっくり","ヒート ボードゲーム 日本語版","friends|family|strategy"),
g("challengers","チャレンジャーズ！",1,8,45,60,8,"2332423434441","デッキを強くして自動バトルする大会型ゲーム。","カードを選びデッキを強化する|相手とバトルする|複数試合の成績で決勝を目指す","友達|大人数|じっくり","チャレンジャーズ ボードゲーム 日本語版","friends|large_group"),
g("dorfromantik","ドーフロマンティック",1,6,30,60,8,"2431434552322","みんなで穏やかな景色を作る協力タイル配置。","タイルを引く|地形がつながるよう置く|目標を達成しハイスコアを狙う","家族|協力|ゆっくり","ドーフロマンティック ボードゲーム 日本語版","family|cooperative"),
g("nine-tiles","ナインタイル",2,4,15,15,6,"1112514554555","9枚のタイルをお題通りに並べる超直感パズル。","お題カードをめくる|自分の9枚を表裏使って並べる|最速で同じ模様にする","子ども|家族|短時間","ナインタイル ボードゲーム","children|family|short"),
g("machi-koro","街コロ（新装版）",2,5,30,30,7,"2333434543232","サイコロで収入を増やし街を育てる。","サイコロを振る|出目に対応した施設から収入を得る|建物を買いランドマークを完成する","家族|初心者|街づくり","街コロ 新装版 グランディング ボードゲーム","family|beginner"),
g("kingdomino","キングドミノ",2,4,20,30,8,"2431324543233","ドミノ感覚で王国を広げる軽量戦略。","地形タイルを選ぶ|同じ地形につなげて置く|王冠数と土地面積で得点する","家族|初心者|30分","キングドミノ 日本語版","family|beginner|strategy"),
g("take-it-easy","テイク・イット・イージー",1,6,30,45,10,"2421214543332","全員同条件で六角タイルを置くパズル競争。","同じタイルを全員受け取る|自分の盤面へ配置する|線をつなげて得点する","家族|大人数|頭を使う","テイクイットイージー 日本語版","family|strategy"),
g("neu","ノイ",2,7,10,20,7,"1224514554555","合計101を超えないよう数字を出す定番カード。","手札から数字カードを出す|場の合計を更新する|101を超えた人が負け","家族|友達|短時間","ノイ Neu カードゲーム","family|friends|short"),
g("haigyo","ハゲタカのえじき",2,6,20,20,8,"1324144554555","全員同時に数字を出し同じ数字は無効になる読み合い。","得点カードを公開する|全員が数字カードを同時に出す|条件に合う人が得点カードを取る","家族|友達|短時間","ハゲタカのえじき 日本語版","family|friends|short"),
g("bohnanza","ボーナンザ",3,5,30,45,10,"2324513412422","手札順を変えられない制約の中で豆を交渉する。","手札先頭から豆を植える|他の人と豆を交渉する|同じ豆を育て収穫して得点する","友達|家族|会話","ボーナンザ 日本語版 ボードゲーム","friends|family|negotiation"),
g("cat-in-the-box","キャット・イン・ザ・ボックス",2,5,30,45,13,"3521412321212","色が未確定のカードを宣言していく独特なトリックテイキング。","数字カードを出す時に色を宣言する|宣言済み組み合わせは再利用できない|予想した勝利数と盤面つながりで得点する","カードゲーム経験者|頭を使う|友達","キャットインザボックス 日本語版","friends|strategy"),
g("sea-salt-paper","シーソルト＆ペーパー",2,4,20,30,8,"2331424542123","美しい折り紙カードを組み合わせる軽量カードゲーム。","山札か捨て札からカードを取る|ペアを作って特殊効果を使う|得点条件を満たしたらラウンド終了を宣言する","夫婦|旅行|軽い戦略","シーソルト ペーパー 日本語版","couple|friends|short"),
g("harmonies","ハーモニーズ",1,4,30,45,10,"2421214543122","色とりどりのトークンで景色を作る配置ゲーム。","場から地形トークンのセットを取る|自分の盤面へ配置する|動物条件を満たして得点する","夫婦|家族|見た目重視","ハーモニーズ ボードゲーム 日本語版","couple|family|strategy"),
g("splendor-duel","宝石の煌き：デュエル",2,2,30,30,10,"3511313511112","宝石集めの気持ちよさを2人専用の濃い駆け引きに凝縮。","盤面から宝石や真珠を取る|資源を使ってカードを獲得する|3つある勝利条件のどれかを先に満たす","夫婦|2人|戦略","宝石の煌き デュエル 日本語版","couple|strategy"),
g("sky-team","スカイチーム",2,2,20,20,12,"3432453511113","会話できない緊張感の中、2人で旅客機を着陸させる協力ゲーム。","機長と副操縦士に分かれる|振ったダイスを相談せず交互に配置する|速度や姿勢を整えて安全な着陸を目指す","夫婦|2人|協力","スカイチーム すごろくや ボードゲーム","couple|cooperative|strategy"),
g("seven-wonders-duel","世界の七不思議：デュエル",2,2,30,30,10,"4521312511112","文明を育てながら軍事・科学・得点の3方向で競う2人専用戦略。","場からカードを1枚選ぶ|資源や建造物を増やす|軍事・科学の即時勝利か最終得点を狙う","夫婦|2人|戦略","世界の七不思議 デュエル 多言語版","couple|strategy"),
g("mandala","マンダラ",2,2,20,20,7,"3421213511113","色カードを置く場所ひとつで読み合いが生まれる美しい2人戦。","2つのマンダラへ色カードを置く|6色そろったマンダラを完成させる|獲得した色の価値を高めて得点する","夫婦|2人|短時間","マンダラ MANDALA 日本語版 ボードゲーム","couple|strategy|short"),
g("the-game","ザ・ゲーム",1,5,15,20,8,"2333355344124","数字を出し切れるか、全員でギリギリをつなぐ協力カードゲーム。","昇順と降順の列を用意する|手札から条件に合う数字を出す|相談しながら全カードを出し切る","家族|協力|短時間","ザ ゲーム 第2版 完全日本語版","family|cooperative|beginner|short"),
g("bandido","バンディド",1,4,15,15,6,"1244355355125","伸び続けるトンネルをみんなで塞ぐ、子どもとも遊びやすい協力作。","中央の牢屋カードを置く|通路がつながるようカードを足す|山札が尽きる前に出口をすべて塞ぐ","家族|子ども|協力","バンディド 日本語版 すごろくや","family|children|cooperative|beginner|short"),
g("zombie-kidz","ゾンビキッズ：進化の封印",2,4,15,15,7,"1244455255125","遊ぶたびにルールが育つ、家族で続きが気になる協力ゲーム。","学校内を移動してゾンビを追い払う|仲間と同じ門に集まって鍵をかける|4つの門をすべて封鎖すれば勝利","家族|小学生|協力","ゾンビキッズ 進化の封印 すごろくや","family|children|cooperative|beginner|short"),
g("forbidden-island","禁断の島",2,4,30,30,10,"2344454354123","沈みゆく島から宝を集めて脱出する王道の協力冒険。","島タイルを移動し浸水を防ぐ|同じ宝のカードを集めて宝物を取る|島が沈む前に全員でヘリポートから脱出する","家族|協力|冒険","禁断の島 完全日本語版 ボードゲーム","family|cooperative|beginner"),
g("mysterium-park","ミステリウムパーク",2,6,28,30,10,"2244454354232","不思議な絵のヒントから全員で真相を絞る、会話が弾む協力推理。","幽霊役が絵カードでヒントを出す|他の人は容疑者や場所を推理する|限られたラウンドで事件の真相にたどり着く","家族|友達|協力","ミステリウムパーク 日本語版","family|friends|cooperative"),
g("bomb-busters","ボムバスターズ",2,5,30,30,10,"3433553443122","見えない数字を推理し、チームで導線を切る爆弾解除ゲーム。","自分だけ見える導線タイルを並べる|仲間の数字を推理して同じ番号の導線を切る|ミッションごとの条件を満たして爆弾解除を目指す","友達|夫婦|協力","ボムバスターズ 日本語版 Engames","friends|couple|cooperative|strategy"),
g("catan-junior","カタン ジュニア版",2,4,30,30,6,"1244415255133","カタンの交換と開拓の楽しさを6歳から遊びやすくした入門版。","サイコロで資源を受け取る|資源を使って船や海賊の拠点を作る|先に7つの海賊キャンプを建てる","家族|子ども|初心者","カタン ジュニア版 ジーピー ボードゲーム","family|children|beginner"),
g("rhino-hero","キャプテン・リノ",2,5,10,10,5,"1153515255145","カードのビルを高く積むだけで大人も子どもも声が出る。","壁カードを立てる|指示に合わせて床カードを重ねる|崩さず手札をなくした人が勝ち","家族|子ども|短時間","キャプテン リノ HABA ボードゲーム","family|children|beginner|short"),
g("animal-upon-animal","ワニに乗る？",2,4,15,15,4,"1153415255135","木の動物をワニの上へ積む、4歳から楽しめる定番バランスゲーム。","サイコロを振る|指示された数の動物をワニの上へ積む|先に自分の動物を置ききれば勝ち","家族|幼児|子ども","ワニに乗る HABA ボードゲーム","family|children|beginner|short"),
g("dragomino","ドラゴミノ",2,4,15,15,6,"1242415255125","地形をつなぎながらドラゴンの赤ちゃんを探すキッズ向けタイルゲーム。","場から地形ドミノを1枚選ぶ|自分の島に辺で接するように置く（違う地形でも置ける）|同じ地形が新しく辺で接した組ごとに、たまごを1個めくる","家族|子ども|短時間","ドラゴミノ 日本語版 ボードゲーム","family|children|beginner|short"),
g("ice-cool","アイスクール",2,4,30,30,6,"1143515255143","ペンギン駒を指ではじいて校内を走らせる爽快アクションゲーム。","箱を組み合わせて学校を作る|ペンギン駒を指ではじいて魚を集める|風紀委員は他のペンギンを捕まえる","家族|子ども|アクション","アイスクール 日本語版 ボードゲーム","family|children|beginner|party"),
g("qwirkle","クワークル",2,4,30,60,6,"2422314355122","色か形をそろえて並べるだけなのに先を読むほど伸びるタイルゲーム。","手札のタイルを場へ並べる|色か形のルールを守って列を伸ばす|6枚そろうクワークルで高得点を狙う","家族|小学生|考える","クワークル 日本語版 Qwirkle","family|children|strategy"),
g("resistance-avalon","レジスタンス：アヴァロン",5,10,30,30,13,"3435522111552","正体を隠した善悪陣営が会話で主導権を奪い合う大人数の名作。","秘密の役職を受け取る|代表メンバーを選んで任務へ送る|任務の成否と会話から敵味方を見抜く","大人数|友達|心理戦","レジスタンス アヴァロン 日本語版 ボードゲーム","friends|large_group|party"),
g("testplay-no","テストプレイなんてしてないよ",2,10,1,5,13,"1154515233555","何が起きるか分からない理不尽さを笑う、超短時間パーティーカード。","カードを数枚配る|自分の番にカードを1枚出して効果を読む|カードに書かれた勝利条件を満たしたら即勝利","友達|大人数|短時間","テストプレイなんてしてないよ カードゲーム","friends|large_group|party|beginner|short"),
g("quiz-iisen","クイズいいセン行きまSHOW！",3,10,10,30,8,"1235515354553","正解を知らなくても、みんなの真ん中を狙えば勝てるクイズゲーム。","数値で答えるお題を読む|全員が予想した数字を書く|並べた答えの中央値に近い人が得点する","家族|友達|大人数","クイズいいセン行きまSHOW アークライト","family|friends|large_group|party|beginner"),
g("wavelength","ウェーブレングス",2,12,30,45,14,"2235524342552","「暑い↔寒い」のどこ？感覚のズレを話すほど盛り上がる大人数ゲーム。","2つの対極ワードを確認する|出題者が目標位置を連想させるヒントを出す|チームで目盛り位置を相談して得点する","大人数|友達|会話","ウェーブレングス 日本語版 ボードゲーム","friends|large_group|party"),
g("saboteur","お邪魔者",3,10,30,30,8,"2345524233552","金鉱掘りの中に潜むお邪魔者を探しながら道をつなぐ正体隠匿。","役職カードを秘密に受け取る|道カードをつないで金塊を目指す|金鉱掘りは到達、お邪魔者は妨害を狙う","友達|大人数|心理戦","お邪魔者 日本語版 Saboteur","friends|large_group|party"),
g("camel-up","キャメルアップ",3,8,30,45,8,"2254514254451","積み重なるラクダの予測不能なレースに賭けるだけで観戦まで面白い。","ラクダのレース状況を確認する|勝ちそうなラクダへ賭けるかダイスを進める|レース終了時に最もお金を持つ人が勝ち","家族|友達|盛り上がる","キャメルアップ 2019年版 日本語版","family|friends|party"),
g("werewolf-dx","人狼DX 新装版",4,20,10,50,10,"3335522122552","最大20人まで遊べる、会話から嘘と役職を見抜く王道の人狼セット。","役職カードを秘密に配る|昼は会話と投票、夜は役職ごとの行動を行う|市民か人狼どちらかの勝利条件を満たす","大人数|友達|心理戦","人狼DX 新装版 幻冬舎","friends|large_group|party"),
g("timebomb-q","タイムボムQ",2,8,15,30,10,"2345524233454","途中脱落なしで最後まで騙し合える、短時間のチーム心理戦。","陣営を秘密に決めてカードを配置する|会話しながら誰のカードを開くか選ぶ|解除側と妨害側がそれぞれの勝利条件を狙う","友達|短時間|心理戦","タイムボムQ アークライト ボードゲーム","friends|party|short"),
g("cascadia","カスカディア",1,4,30,45,10,"2421214454112","地形と動物を心地よく並べながら得点条件を組み立てるタイル配置。","地形タイルと動物ディスクの組を選ぶ|自分の土地へ地形をつなげ動物を配置する|動物ごとの条件と広い地形で得点する","夫婦|家族|じっくり","カスカディア 日本語版 ボードゲーム","couple|family|strategy"),
g("ticket-ride-europe","チケット・トゥ・ライド ヨーロッパ",2,5,30,60,13,"2333414354221","列車カードを集めてヨーロッパに路線を伸ばす、分かりやすい鉄道戦略。","目的地カードを受け取る|同色の列車カードを集める|カードを使って都市間の路線をつなぎ目的地を達成する","家族|友達|定番","チケット トゥ ライド ヨーロッパ 日本語版","family|friends|strategy"),
g("wingspan","ウイングスパン",1,5,40,70,10,"4531212331111","美しい鳥カードを集め、能力を連鎖させて自分の保護区を育てる。","鳥カードや餌、卵を集める|条件を満たして鳥を生息地へ配置する|各生息地の能力を連鎖させ得点を伸ばす","大人|じっくり|戦略","ウイングスパン 完全日本語版","strategy|long"),
g("terraforming-mars","テラフォーミング・マーズ",1,5,90,120,12,"5522311321111","企業を率いて火星を開発する、長時間でも没頭できる重量級の代表作。","企業と初期カードを決める|カードを使って資源生産と都市開発を進める|気温・酸素・海洋を満たし最終得点を競う","大人|長時間|戦略","テラフォーミング マーズ 完全日本語版","strategy|long"),
g("sagrada","サグラダ",1,4,30,45,13,"3441313443112","カラフルなダイスでステンドグラスを作る、見た目と悩ましさが両立。","ダイスを振って共有場へ置く|色と数字の配置制限を守って窓へ置く|目標条件を満たして最も高得点を狙う","夫婦|友達|見た目重視","サグラダ 日本語版 Engames","couple|friends|strategy"),
g("hellapagos","ヘルパゴス",3,12,20,20,10,"2245523232553","無人島で協力するはずが、資源不足で裏切りも始まる大人数サバイバル。","水・食料・木材を集める行動を選ぶ|全員が生き残れるよう資源といかだを準備する|足りなければ相談と投票で生存者を決める","大人数|友達|会話","ヘルパゴス すごろくや ボードゲーム","friends|large_group|party"),
g("nana-card-game","ナナカードゲーム",2,5,15,15,6,"1333315454235","自分とみんなの手札の端を見ながら同じ数字3枚を探す、記憶と推理のカードゲーム。","数字カードを配り残りを中央に伏せる|誰かの手札の最小・最大か中央の札を1枚公開する|同じ数字3枚をそろえて組を集める","家族|小学生|友達|短時間","ナナカードゲーム Mob+ 日本語版","family|children|beginner|short"),
g("lama","ラマ",2,6,20,20,8,"1243415343345","出す・引く・降りるを選び、失点を小さく抑える駆け引きが楽しいカードゲーム。","数字かラマのカードを配って山札をめくる|同じ数字か次の数字のカードを出す・引く・降りるを選ぶ|残った手札の失点を数え、合計の少なさを競う","家族|友達|短時間","ラマ L.A.M.A. メビウスゲームズ カードゲーム","family|friends|beginner|short"),
g("ark-nova","アーク・ノヴァ 新たなる方舟",1,4,90,150,14,"5522211311111","動物園の建設と保全活動を計画し、動物カードと施設を組み合わせる本格戦略ゲーム。","アクションカードを使って施設・動物・保全活動を進める|動物園の収入や評判を伸ばしながら計画を組み立てる|ゲーム終了時に魅力度と保全点によって勝敗を決める","大人|1人|じっくり|長時間","アーク・ノヴァ 新たなる方舟 日本語版 テンデイズゲームズ","strategy|long"),
g("nana-toridori","ナナトリドリ",2,6,10,20,6,"2222414454455","手札を並び替えずに同じ数字をそろえる、鳥たちの数字カードゲーム。","数字カードを配り手札の順番を維持する|隣り合う同じ数字をまとめて出して場のカードを回収する|手札を早くなくし最後の1人にならないようにする","家族|友達|2人|短時間","ナナトリドリ アークライト 日本語版","family|friends|children|short|beginner"),
g("incan-gold-rediscovered","インカの黄金 再発掘",3,8,20,40,8,"2234514354542","宝を持ち帰るか先へ進むか、全員が同時に決断する探検のチキンレース。","遺跡の宝物や危険カードを公開する|危険を承知で進むか手持ちの宝を持ち帰るか決める|探索を重ねて持ち帰った財宝の多さを競う","友達|大人数|家族","インカの黄金 再発掘 日本語版 アークライト","friends|family|large_group|party"),
g("ciao-ciao","チャオチャオ",2,4,20,25,8,"1234514444342","サイコロの目を秘密にして宣言し、うそを見抜くブラフゲーム。","筒の中でサイコロを振って出目を秘密にする|進む数を宣言し、ほかの人は本当かどうか疑う|見破られたうそのコマが落とされるなかでゴールを目指す","友達|家族|2人|駆け引き","チャオチャオ メビウスゲームズ ボードゲーム","friends|family|couple|strategy"),
g("nmbr9","ナンバーナイン",1,4,20,20,8,"3311114443315","同じ数字タイルを使い、上の段ほど得点が高くなる配置パズル。","数字カードをめくり全員が同じ数字タイルを受け取る|タイル同士がつながるように重ねて高い段を作る|全20枚を置き終えたら高さと数字による得点を比べる","1人|家族|パズル|短時間","ナンバーナイン NMBR9 日本語版 メビウスゲームズ","solo|family|children|strategy|short"),
g("houseki-ippai","宝石がいっぱい！",2,6,5,5,4,"1113415555555","カードをめくって宝石を発見する、5分の記憶と運のゲーム。","裏向きの採掘カードを広げる|順番にめくり見つかった宝石などを受け取る|宝石が11個見つかったら得点を比べる","親子|幼児|家族|短時間","宝石がいっぱい アークライト カードゲーム","family|children|beginner|short|party"),
g("animal-old-maid","どうぶつババ抜き",2,6,15,15,6,"1124514454555","動物の鳴き声を手がかりに、カードを引く相手や欲しいカードを考えるババ抜き。","カードを配る|相手からカードを引き動物の鳴き声をまねる|組を捨てながら最後にカラスを持たないようにする","家族|小学生|短時間","どうぶつババ抜き アークライト カードゲーム","family|children|beginner|short|party"),
g("ding","ディング！",2,7,10,10,8,"1124514444555","周囲の状況を観察して割り込みの機会を探す手札消化ゲーム。","手札を配る|色か数字が合うカードを出し特殊条件なら宣言して割り込む|先に手札を使い切る","家族|友達|大人数|短時間","ディング アークライト カードゲーム","family|friends|large_group|party|short|beginner"),
g("eggsposed","ばれたま",3,8,20,20,9,"2235513344554","鳥の陣営を隠しながら巣のタマゴと参加者の発言を手がかりに推理するゲーム。","役割を秘密に確認する|会話しながら巣のタマゴをめぐって行動する|自分の陣営の勝利条件を目指す","友達|大人数|心理戦","ばれたま オインクゲームズ ボードゲーム","friends|large_group|party|short"),
g("dominion-2nd","ドミニオン：第二版",2,4,30,30,14,"4522313422112","財宝や王国カードを購入して自分の山札を育て、勝利点を競うデッキ構築ゲーム。","初期カードを各自の山札にする|カードの効果を使い財宝や王国カードを購入する|終了時に勝利点を比べる","友達|戦略|じっくり","ドミニオン 第二版 日本語版 ホビージャパン","friends|strategy"),
g("deep-sea-adventure-boost","海底探険 深版",2,6,30,30,8,"2333514454543","全員が共有する空気の残量を考えながら、海底の財宝を持ち帰る競争。","ダイスを振り進む数を選ぶ|財宝を拾うか潜水艦へ戻るか考える|無事に持ち帰った財宝の得点を比べる","家族|友達|駆け引き","海底探険 深版 オインクゲームズ","family|friends|large_group|party"),
g("telestrations-2nd","テレストレーション（二版）",4,8,30,30,12,"1125513354553","お題の絵と、その絵から推測した言葉を交互に伝えるお絵描き伝言ゲーム。","お題を確認して絵を描く|隣の人の絵や言葉を見て交互に伝える|最後に最初のお題と伝言の変化を見比べる","友達|大人数|会話","テレストレーション 二版 テンデイズゲームズ 日本語版","friends|large_group|party|beginner"),
g("pig-10","ぴっぐテン",2,8,15,15,6,"1122414454555","場の数字を足しながら、ぴったり10を作ってカードを集めるゲーム。","手札から数字カードを1枚出す|合計を10にするか特殊な数字の効果を使う|カードを最も多く集めた人が勝ち","家族|小学生|短時間","ぴっぐテン メビウスゲームズ 日本語版","family|children|friends|short|beginner|large_group"),
g("zogen","ゾーゲン",2,6,20,20,6,"1124514454555","微生物が1体増減するカードを探して素早く出す反射神経ゲーム。","中央のカードに注目する|微生物が1体増減するカードを名前を呼びながら出す|最初に手札を3枚まで減らすと1位","家族|友達|短時間","ゾーゲン オインクゲームズ カードゲーム","family|children|friends|short|party|beginner"),
g("king-of-tokyo-new","新・キング・オブ・トーキョー",2,6,30,30,8,"2342513444542","怪獣を操り、ダイスの結果で攻撃や回復、能力強化を行う対戦ゲーム。","ダイスを振り必要な目を残す|攻撃や回復、エネルギーなどを処理する|勝利点20点を得るか最後の1体になると勝ち","家族|友達|対戦","新 キング オブ トーキョー ホビージャパン 日本語版","family|friends|party|beginner"),
g("geister","ガイスター",2,2,20,20,10,"2413311542115","正体を隠した2種類のおばけを動かし、相手の狙いを読み合う2人専用対戦ゲーム。","よいおばけと悪いおばけを秘密に配置する|自分の駒を1マス動かし相手の駒を取る|よいおばけの脱出など3つの勝利条件のいずれかを目指す","2人|友達|駆け引き","ガイスター メビウスゲームズ ボードゲーム","couple|friends|strategy|short|beginner"),
g("penguin-party","ペンギンパーティ",2,6,15,15,6,"1322314454545","同じ色のカードがつながるようにペンギンのピラミッドを作り、手札を減らすカードゲーム。","各自にペンギンカードを配る|下段のカードと色が合う位置にカードを置く|カードを置けなくなったときの失点を抑える","家族|小学生|短時間","ペンギンパーティ ニューゲームズオーダー カードゲーム","family|children|friends|short|beginner"),
g("magic-maze-pocket","マジックメイズ・ポケット",2,8,15,15,8,"2231453454545","担当する方向の動きだけを使い、限られた会話で仲間と協力するリアルタイムゲーム。","担当する操作を確認する|限られた会話で仲間と駒を動かす|制限時間内に全員の目標を達成する","家族|友達|協力|短時間","マジックメイズ ポケット 心火GAMES 日本語版","family|friends|cooperative|short|large_group"),
]

# Shared-goal cooperation is a game mode, not a synonym for conversation.
# Keep this explicit so subjective editorial ratings cannot turn a competitive
# game into a cooperative recommendation.
COOPERATIVE_IDS={"magic-maze-pocket","ito","ito-rainbow","codenames-duet","just-one","the-mind","hanabi","pandemic","the-crew-deep-sea","dorfromantik","sky-team","the-game","bandido","zombie-kidz","forbidden-island","mysterium-park","bomb-busters"}
VERIFIED_SPECS_SOURCES = {
    "wingspan": "https://arclightgames.jp/product/437byw/",
    "catan": "https://gp-inc.biz/items/catan-standard/",
    "dragomino": "https://tendaysgames.shop-pro.jp/?pid=163285200",  # テンデイズゲームズ日本語版
    # 2026-12-03: primary maker/distributor and retained Japanese product titles.
    "nine-tiles": "https://oinkgames.com/ja/games/analog/nine-tiles/",
    "insider-game": "https://oinkgames.com/ja/games/analog/insider/",
    "the-crew-deep-sea": "https://gp-inc.biz/items/thecrew_deepseamission/",
    "mandala": "https://hobbyjapan.games/mandala/",
    "ticket-ride-europe": "https://hobbyjapan.games/ttr_euro/",
    # Japanese distributor/publisher specifications checked 2026-11-27.
    "geister": "https://mobiusgames.shop-pro.jp/?pid=144929015",
    "penguin-party": "https://www.newgamesorder.jp/games/penguinparty",
    "magic-maze-pocket": "https://gamemarket.jp/game/186831",
    # Japanese publisher specifications checked 2026-11-27.
    "pig-10": "https://mobiusgames.shop-pro.jp/?pid=145076352",
    "zogen": "https://oinkgames.com/ja/games/analog/zogen/",
    "king-of-tokyo-new": "https://hobbyjapan.games/shin_kot/",
    # Japanese editions checked 2026-11-27; Telestrations duration also checked against retail JAN listing.
    "dominion-2nd": "https://hobbyjapan.games/dominion_2nd/",
    "deep-sea-adventure-boost": "https://oinkgames.com/ja/games/analog/deep-sea-adventure-boost/",
    "telestrations-2nd": "https://tendaysgames.shop/?pid=147417014",
    "nanjamonja": "https://sugorokuya.jp/p/nanjamonja/",
    # Japanese publisher facts verified 2026-11-25.
    "animal-old-maid": "https://arclightgames.jp/product/%E3%81%A9%E3%81%86%E3%81%B6%E3%81%A4%E3%83%90%E3%83%90%E6%8A%9C%E3%81%8D/",
    "ding": "https://arclightgames.jp/product/517nds/",
    "eggsposed": "https://oinkgames.com/ja/games/analog/eggsposed/",
    # Primary Japanese-edition distributor/manufacturer facts checked 2026-11-21:
    # Dobble 2023 edition ~15min; Splendor 2024 edition ~30min;
    # Gobblet Gobblers Japanese edition 5min; Lost Cities: Original 2025 30min.
    "dobble": "https://hobbyjapan.games/dobble/",
    "splendor": "https://hobbyjapan.games/splendor/",
    "gobblet-gobblers": "https://sugorokuya.jp/p/gobblet-gobblers",
    "lost-cities": "https://www.groupsne.co.jp/products/bg/lostcities/original.html",
    "nana-card-game": "https://suppe.sugorokuya.jp/items/220738",
    "lama": "https://mobiusgames.shop-pro.jp/?pid=145076594",
    "ark-nova": "https://tendaysgames.shop-pro.jp/?pid=166436141",
    # Authoritative makers / authorized Japanese distributors as of 2026-11-18.
    "sky-team": "https://suppe.sugorokuya.jp/items/220360",
    "codenames-duet": "https://hobbyjapan.games/codename_duet/",
    "bandido": "https://suppe.sugorokuya.jp/items/190126",
    "the-game": "https://arclightgames.jp/product/%E3%82%B6%E3%82%B2%E3%83%BC%E3%83%A0%E7%AC%AC2%E7%89%88/",
    "ito-rainbow": "https://arclightgames.jp/product/705rainbow/",
    "ito": "https://arclightgames.jp/product/ito/",
    # 2026-12-02: checked official specifications and current retained product titles.
    "scout": "https://oinkgames.com/ja/games/analog/scout/",
    "love-letter": "https://arclightgames.jp/product/246loveletter/",
    "zombie-kidz": "https://suppe.sugorokuya.jp/items/190088",
    "the-mind": "https://suppe.sugorokuya.jp/items/180261",
    # Five new editions checked against Japanese publishers/authorized stores on 2026-11-19.
    "nana-toridori": "https://arclightgames.jp/product/767toridori/",
    "incan-gold-rediscovered": "https://arclightgames.jp/product/298whp/",
    "ciao-ciao": "https://mobiusgames.shop-pro.jp/?pid=144935571",
    "nmbr9": "https://mobiusgames.shop-pro.jp/?pid=145075144",
    "houseki-ippai": "https://arclightgames.jp/product/576houseki/",
    "machi-koro": "https://prtimes.jp/main/html/rd/p/000000016.000086022.html",
    # Two-player products checked against exact Japanese distributor/retailer pages on 2026-11-19.
    "quarto": "https://suppe.sugorokuya.jp/items/80138",
    "patchwork": "https://hobbyjapan.games/patchwork/",
    "jaipur": "https://hobbyjapan.games/jaipur/",
    "splendor-duel": "https://hobbyjapan.games/splendor_duel/",
    "seven-wonders-duel": "https://hobbyjapan.games/7_wonders_duel/",
}
for game in GAMES:
    if game["game_id"] in VERIFIED_SPECS_SOURCES:
        game["specs_source"] = VERIFIED_SPECS_SOURCES[game["game_id"]]
    if game['game_id'] == 'codenames-duet':
        # Publisher description specifies 2+, not a maximum of two.
        game['players_max'] = None
        game['players_open_ended'] = True
        game['players_source'] = 'https://hobbyjapan.games/codename_duet/'
        # The retained Rakuten offer is the explicitly named 2025 Japanese edition.
        game['edition'] = '2025年新版 日本語版'
        game['play_time_min'] = game['play_time_max'] = 15
        game['age'] = 11
        game['rakuten_query'] = 'コードネーム デュエット 2025 日本語版'
    if game['game_id'] == 'love-letter':
        game['edition'] = 'アークライト 第2版'
    game['players_label'] = player_label(game)
    game["cooperative"]=game["game_id"] in COOPERATIVE_IDS
    if game["cooperative"]:
        game["cooperation"]=5
    elif game["cooperation"]>=4:
        game["cooperation"]=2
