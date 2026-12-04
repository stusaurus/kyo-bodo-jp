#!/usr/bin/env python3
# Quality-first Rakuten refresh for kyo-bodo-jp.
import json, os, re, sys, time, unicodedata, urllib.parse, urllib.request, urllib.error
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from data.catalog import GAMES

OUT=ROOT/"data"/"rakuten_cache.json"
REPORT=ROOT/"data"/"rakuten_audit.json"
APP_ID=os.environ.get("RAKUTEN_APPLICATION_ID","").strip()
ACCESS_KEY=os.environ.get("RAKUTEN_ACCESS_KEY","").strip()
AFFILIATE_ID=os.environ.get("RAKUTEN_AFFILIATE_ID","").strip()
ENDPOINT="https://openapi.rakuten.co.jp/ichibams/api/IchibaItem/Search/20260701"

GENERIC_BLOCK_TERMS=[
    "英語版","英語バージョン","english edition","english version","並行輸入","輸入版","中古","used","ユーズド","拡張","拡張版","拡張セット","エキスパンション","expansion",
    "カードスリーブ","スリーブ","プレイマット","オーガナイザー","収納ケース","収納ボックス",
    "交換用","交換パーツ","スペアパーツ","プロモカード","プロモーションカード","攻略本",
    "ルールブックのみ","説明書のみ","カードケース","専用ケース","アクセサリー","アクセサリ"
]

# Short / generic titles need an extra product-context anchor.
CONTEXT_RULES={
    "geister":["メビウス","drei magier"],
    "penguin-party":["ニューゲームズオーダー","new games order"],
    "magic-maze-pocket":["心火","synka"],
    "pig-10":["メビウス"],
    "zogen":["オインク","oinkgames"],
    "king-of-tokyo-new":["ホビージャパン","hobbyjapan"],
    "dominion-2nd":["ホビージャパン","hobbyjapan"],
    "deep-sea-adventure-boost":["オインク","oinkgames"],
    "telestrations-2nd":["テンデイズ","tendays"],
    "animal-old-maid":["アークライト"],
    "ding":["アークライト"],
    "eggsposed":["オインク","oinkgames"],
    "ito":["アークライト","ボードゲーム","カードゲーム"],
    "ito-rainbow":["アークライト","ボードゲーム","カードゲーム"],
    "love-letter":["ボードゲーム","カードゲーム","アークライト"],
    "lama":["メビウス","amigo","カードゲーム","ボードゲーム","l.a.m.a."],
    "coyote":["ボードゲーム","カードゲーム"],
    "skull":["ボードゲーム","カードゲーム","ホビージャパン"],
    "hanabi":["ボードゲーム","カードゲーム","ホビージャパン"],
    "scout":["オインク","ボードゲーム","カードゲーム"],
    "quarto":["ボードゲーム","ギガミック","gigamic"],
    "patchwork":["ホビージャパン","lookout"],
    "jaipur":["ボードゲーム","カードゲーム","ホビージャパン"],
    "lost-cities":["ボードゲーム","カードゲーム"],
    "azul":["ボードゲーム","ホビージャパン","nextmove"],
    "pandemic":["ボードゲーム","ホビージャパン"],
    "heat":["ボードゲーム","ヒートペダルトゥザメタル","pedaltothemetal"],
    "neu":["カードゲーム","ノイカード","neu"],
    "harmonies":["ボードゲーム","ホビージャパン","libellud"],
    "take-it-easy":["ボードゲーム","カードゲーム","テーブルゲーム","ふるりん本舗"],
    "cat-in-the-box":["ボードゲーム","カードゲーム","ホビージャパン"],
    "the-game":["ボードゲーム","カードゲーム","アークライト","すごろくや"],
    "bandido":["ボードゲーム","カードゲーム","すごろくや"],
    "sky-team":["ボードゲーム","すごろくや"],
    "wavelength":["ボードゲーム","ホビージャパン"],
    "wingspan":["ボードゲーム","アークライト"],
    "terraforming-mars":["ボードゲーム","アークライト"],
    "timebomb-q":["ボードゲーム","アークライト","タイムボムq"],
    "rhino-hero":["ボードゲーム","haba","すごろくや"],
    "animal-upon-animal":["ボードゲーム","haba","ワニに乗る"],
    "mandala":["ボードゲーム","カードゲーム","lookout","ホビージャパン"],
    "forbidden-island":["完全日本語版","ボードゲーム","アークライト"],
    "ice-cool":["ボードゲーム","ホビージャパン","日本語版"],
    "qwirkle":["ボードゲーム","日本語版","日本版","タイル"],
    "quiz-iisen":["ボードゲーム","アークライト"],
    "cascadia":["ボードゲーム","日本語版","ケンビル"],
    "sagrada":["ボードゲーム","日本語版","engames"],
    # Newly added products: the title alone is insufficient to approve a Rakuten ad.
    "nana-toridori":["アークライト","カードゲーム","ボードゲーム"],
    "incan-gold-rediscovered":["アークライト","ボードゲーム"],
    "ciao-ciao":["メビウス","ボードゲーム","dreihasen"],
    "nmbr9":["メビウス","ボードゲーム","タイルゲーム","abacus"],
    "houseki-ippai":["アークライト","カードゲーム","ボードゲーム"],
}

# Prevent sibling/base variants from being used for another registered game.
PER_GAME_BLOCK={
    "geister":["マグネット","magnet","ミニ","mini","キーホルダー","ぬいぐるみ","コマのみ","まとめ買い","セット販売","2個セット"],
    "penguin-party":["プールパーティ","pool party","スマートゲームズ","キーホルダー","ぬいぐるみ","まとめ買い","セット販売","2個セット"],
    "magic-maze-pocket":["拡張","キッズ","kids","アクセサリー","まとめ買い","セット販売","2個セット"],
    "pig-10":["まとめ買い","セット販売","2個セット","ぬいぐるみ","キーホルダー"],
    "zogen":["セット販売","まとめ買い","2個セット","キーホルダー","アクリル","缶バッジ","ポーチ","ミラー","手鏡"],
    "king-of-tokyo-new":["パワーアップ","power up","邪悪覚醒","モンスターパック","monster pack","モンスターボックス","ダークエディション","オリジン","デュエル","マインドバグ","ハロウィン","サイバートゥース","アヌビス","キングコング","クトゥルフ","ニューヨーク","セット販売","まとめ買い","2個セット","ダイスのみ","フィギュアのみ"],
    "dominion-2nd":["陰謀","海辺","錬金術","繁栄","異郷","暗黒時代","ギルド","収穫祭","冒険","帝国","夜想曲","ルネサンス","移動動物園","同盟","略奪","旭日","基本カード","デュアルセット","セット販売","まとめ買い","2個セット","第1版","初版"],
    "deep-sea-adventure-boost":["拡張ダイス","ジッパーバッグ","ポーチ","ミラー","キーホルダー","アクリル","缶バッジ","セット販売","まとめ買い","2個セット","深版対応"],
    "telestrations-2nd":["アフターダーク","after dark","6人用","6player","12人用","12player","ファミリーパック","family pack","セット販売","まとめ買い","2個セット","マーカーのみ","ペンのみ","イレーサーのみ","初版"],
    "animal-old-maid":["セット販売","まとめ買い","2個セット","ぬいぐるみ"],
    "ding":["リングディング","リング・ディング","セット販売","2個セット"],
    "eggsposed":["セット販売","まとめ買い","2個セット","ミラー","手鏡","鏡","mirror","キーホルダー","アクリルスタンド","缶バッジ"],
    "ito":["レインボー","クラシック"],
    "the-mind":["エクストリーム","extreme"],
    "splendor":["デュエル","duel"],
    "pandemic":["レガシー","legacy","迅速対応","ライジングタイド"],
    "azul":["サマーパビリオン","シントラ","ミニ","mini","summer"],
    # Base-game catalog entries must never auto-link to a licensed/spinoff
    # edition whose contents, age or player range may differ.
    "dobble":["アナと雪の女王","frozen","ディズニー","disney","ポケモン",
              "pokemon","ハリーポッター","harry potter","マーベル",
              "marvel","ミニオンズ","minions","キッズ","kids","ワンピース"],
    "blokus":["トライゴン","trigon","デュオ","duo","シャッフル","shuffle"],
    "haa-game":["2種セット","２種セット","二種セット","2個セット",
                "２個セット","2本セット","２本セット","&はぁって言うゲーム",
                "andはぁって言うゲーム",
                # The 2026-11-21 live API selected a single Rakuten item with
                # 'はぁって言うゲーム 、2，3，4 の4種類からお選び下さい'.
                # A variant selector cannot prove the original box is purchased.
                "種類からお選び","種類から選べ","種類から選択","4種類",
                "2,3,4","2、3、4","2・3・4","2/3/4",
                "はぁって言うゲーム2","はぁって言うゲーム3",
                "はぁって言うゲーム4"],
    "codenames":["デュエット","duet","xxl","ディズニー","disney",
                 "マーベル","marvel","ピクチャーズ","pictures"],
    "quarto":["ミニ","mini"],
    "patchwork":["ドゥードゥル","doodle"],
    "challengers":["ビーチカップ","beachcup"],
    "nine-tiles":["ポケモン","pokemon","ムーミン","サンリオ","パニック","ミッキー","mickey"],
    "machi-koro":["街コロ通","街コロ2","街コロツー","街コロプラス","街コロシャープ","街コロライフ","旧版","旧装版","セット販売","まとめ買い"],
    "cat-in-the-box":["じゃらし","アドメイト","add.mate"],
    "catan":["ジュニア","junior"],
    "splendor-duel":["偽造者","counterfeiters"],
    "seven-wonders-duel":["パンテオン","pantheon","アゴラ","agora"],
    "rhino-hero":["巨大版","superbattle","スーパー"],
    "testplay-no":["黒","レガシー","legacy"],
    "camel-up":["カードゲーム","オフシーズン"],
    "wingspan":["東洋の翼","欧州の翼","大洋の翼","中南米の翼","asia"],
    "bomb-busters":["プロキット","prokit"],
    "heat":["ヘヴィレイン","ヘビーレイン","heavy rain","トンネルヴィジョン","tunnel vision"],
    "the-game":["exit","脱出","エクストリーム","extreme","クワンチャイ"],
    "mandala":["ぬりえ","塗り絵","お絵かき","マンカラ","mancala","タロット","タペストリー","クロス","用シート","キーホルダー","ポーチ","セット販売","まとめ買い"],
    "ticket-ride-europe":["15周年","15th","1912","豪華版","anniversary","アルヴィン","デクスター","セット販売","まとめ買い","キーホルダー"],
    "forbidden-island":["パラサイト","小説","電子書籍"],
    "ice-cool":["アイスクール2","アイスクール 2","icecool2","ice cool2","ice cool 2",
                "リング","ネッククーラー","冷感","クールリング"],
    "qwirkle":["トラベル","ミニ","travel","mini","キューブ",
               "cubes","キューブス","ラミー","rummy","デラックス","deluxe"],
    "quiz-iisen":["恋愛編"],
    "cascadia":["ジュニア","junior","ローリング","rolling","波立つ川","丘の峰"],
    "terraforming-mars":["ダイスゲーム","dice game","カードゲーム","ares","アレス","プレリュード","prelude"],
    "sagrada":["ライフ","life","パッション","passion","グローリー","glory"],
    "sushi-go-party":["中古","スシゴー！ - ピック","sushigo! - the pick"],
    "lama":["ラマダイス","ラマ ダイス","ラマパーティ","ラマ パーティ","ラマ・パーティ","ラマカダブラ","ラマ・カダブラ","lama dice","lama party","lama kadabra"],
    "ark-nova":["マップパック","追加マップ","サンクチュアリ","マリンワールド","marine worlds"],
}

# Accepted title aliases. Default is the catalog title itself.
ALIASES={
    "pig-10":["ぴっぐテン","ピッグテン"],
    "king-of-tokyo-new":["新キングオブトーキョー"],
    "dominion-2nd":["ドミニオン第二版","ドミニオン第2版","ドミニオン二版","ドミニオン2版"],
    "deep-sea-adventure-boost":["海底探険深版","海底探検深版"],
    "telestrations-2nd":["テレストレーション第二版","テレストレーション第2版","テレストレーション二版","テレストレーション2版"],
    "6nimmt":["ニムト","6nimmt"],
    "the-mind":["ザマインド","themind"],
    "hanabi":["花火hanabi","hanabi"],
    "sushi-go-party":["スシゴーパーティ","sushigoparty","寿司パーティー"],
    "cat-in-the-box":["キャットインザボックス","catinthebox"],
    "sea-salt-paper":["シーソルト＆ペーパー","シーソルトアンドペーパー","seasaltpaper"],
    "splendor-duel":["宝石の煌きデュエル","宝石の煌き：デュエル","splendorduel"],
    "seven-wonders-duel":["世界の七不思議デュエル","7wondersduel"],
    "ticket-ride-europe":["チケットトゥライドヨーロッパ","tickettorideeurope"],
    "timebomb-q":["タイムボムq"],
    "werewolf-dx":["人狼dx","会話型心理ゲーム人狼dx"],
    "nmbr9":["ナンバーナイン","nmbr9"],
    # Japanese packaging also uses クゥワークル; generic English Qwirkle must still meet context/variant checks.
    "qwirkle":["クワークル","クゥワークル","qwirkle"],
}

def norm(s):
    s=unicodedata.normalize("NFKC",s or "").lower()
    s=s.replace("＆","and").replace("&","and")
    return re.sub(r"[^0-9a-zぁ-んァ-ヶ一-龠]+","",s)

def has_term(name,term):
    return norm(term) in norm(name)

def title_aliases(g):
    return ALIASES.get(g["game_id"],[g["title"]])

def is_blocked(g,item_name):
    low=unicodedata.normalize("NFKC",item_name or "").lower()
    for term in GENERIC_BLOCK_TERMS+PER_GAME_BLOCK.get(g["game_id"],[]):
        if term.lower() in low:
            return True,term
    return False,""

# Publisher's 2023 Japanese edition (JAN 3558380108337), verified against
# AmiAmi's Rakuten SKU metadata (itemId 12952697, manageNumber below).
SKULL_ITEM_PATH = "/amiami/toy-021416-s006"
SKULL_MOBILE_PATH = "/amiami/i/12952697"
SKULL_ITEM_CODE = "amiami:12952697"

def _exact_skull_product_url(url, *, mobile=False):
    try:
        u = urllib.parse.urlsplit(url or "")
        if u.username or u.password or u.port is not None or u.fragment:
            return False
        path = u.path.rstrip("/")
        if u.scheme == "https" and u.netloc == "item.rakuten.co.jp":
            return path == SKULL_ITEM_PATH
        return mobile and u.scheme in ("https", "http") and u.netloc == "m.rakuten.co.jp" and path == SKULL_MOBILE_PATH
    except (TypeError, ValueError):
        return False

def _exact_skull_outbound(url, *, affiliate_only=False):
    if _exact_skull_product_url(url):
        return not affiliate_only
    try:
        u = urllib.parse.urlsplit(url or "")
        if u.scheme != "https" or u.netloc != "hb.afl.rakuten.co.jp" or not u.path.startswith("/hgc/") or u.fragment:
            return False
        query = urllib.parse.parse_qs(u.query, keep_blank_values=True)
        pc = query.get("pc", [])
        mobile = query.get("m", [])
        return (len(pc) == 1 and _exact_skull_product_url(pc[0])
                and (not mobile or (len(mobile) == 1 and _exact_skull_product_url(mobile[0], mobile=True))))
    except (TypeError, ValueError):
        return False

def match_cached_item(g,hit):
    return match_item(g, {
        "itemName": hit.get("item_name"),
        "itemCode": hit.get("item_code"),
        "itemUrl": hit.get("item_url"),
        "affiliateUrl": hit.get("url"),
    })

def match_item(g,item):
    name=item.get("itemName","") or ""
    if not name:
        return False,"empty_name",0
    blocked,term=is_blocked(g,name)
    if blocked:
        return False,"blocked:"+term,-1000
    alias_hit=next((a for a in title_aliases(g) if has_term(name,a)),None)
    if not alias_hit:
        return False,"title_mismatch",-500
    # Exact product identity rules for titles that Rakuten lists in multiple notations.
    if g["game_id"] == "skull":
        if (any(has_term(name, token) for token in ("スカルキング", "skullking")) or
                not all(has_term(name, token) for token in ("2023年新版", "日本語版", "ホビージャパン"))):
            return False,"skull_edition_unconfirmed",-450
        item_url=item.get("itemUrl")
        affiliate=item.get("affiliateUrl") or item_url
        if (item.get("itemCode") != SKULL_ITEM_CODE or
                not _exact_skull_outbound(item_url) or not _exact_skull_outbound(affiliate, affiliate_only=True)):
            return False,"skull_sku_unconfirmed",-450

    if g["game_id"]=="love-letter":
        # The 2014 edition has different player counts and duration; require the second edition.
        if not ((has_term(name,"第2版") or has_term(name,"第二版")) and has_term(name,"アークライト")):
            return False,"missing_love_letter_second_edition",-450
        if any(has_term(name,term) for term in ("ラブクラフト","ラブレターストーリーズ","東方","ケンニイムラ")):
            return False,"different_love_letter_product",-450
    if g["game_id"]=="sushi-go-party":
        jp_exact=has_term(name,"スシゴーパーティ")
        en_exact=has_term(name,"sushigoparty") and has_term(name,"gamewright")
        ja_import=has_term(name,"寿司パーティー") and has_term(name,"gamewright")
        ja_verified_exact=norm(name)==norm("寿司パーティー！ カードゲーム")
        if not (jp_exact or en_exact or ja_import or ja_verified_exact):
            return False,"missing_party_identity",-450
    if g["game_id"]=="take-it-easy":
        exact_jp=has_term(name,"テイクイットイージー") and has_term(name,"日本語版")
        has_context=any(has_term(name,t) for t in CONTEXT_RULES["take-it-easy"])
        if not (exact_jp or has_context):
            return False,"missing_take_it_easy_identity",-450
    if g["game_id"]=="patchwork":
        exact_jp=has_term(name,"パッチワーク") and has_term(name,"日本語版")
        has_context=any(has_term(name,t) for t in CONTEXT_RULES["patchwork"])
        if not (exact_jp or has_context):
            return False,"missing_patchwork_identity",-450

    if g["game_id"]=="the-game":
        exact_second=(has_term(name,"ザゲーム") and (has_term(name,"第2版") or has_term(name,"第二版")) and has_term(name,"完全日本語版"))
        if not exact_second:
            return False,"missing_the_game_identity",-450
    if g["game_id"]=="ark-nova":
        if not (has_term(name,"アーク・ノヴァ") and has_term(name,"新たなる方舟") and has_term(name,"日本語版")):
            return False,"missing_ark_nova_japanese_base_identity",-450
    if g["game_id"]=="lama":
        if not (has_term(name,"ラマ") or has_term(name,"l.a.m.a.")):
            return False,"missing_lama_identity",-450
    if g["game_id"]=="terraforming-mars":
        exact_base=has_term(name,"テラフォーミングマーズ") and has_term(name,"完全日本語版")
        if not exact_base:
            return False,"missing_terraforming_mars_base_identity",-450

    if g["game_id"]=="mandala":
        exact_jp=has_term(name,"マンダラ") and has_term(name,"日本語版") and (has_term(name,"ボードゲーム") or has_term(name,"カードゲーム"))
        # Exact title from Rakuten Bic, confirmed against publisher and retail JAN.
        exact_retail=norm(name)==norm("ホビージャパン｜Hobby JAPAN 【再販】マンダラ 日本語版")
        if not (exact_jp or exact_retail):
            return False,"missing_mandala_japanese_game_identity",-450
    if g["game_id"]=="ticket-ride-europe":
        if not (has_term(name,"チケットトゥライドヨーロッパ") and has_term(name,"日本語版")):
            return False,"missing_europe_japanese_base_identity",-450
    if g["game_id"]=="sagrada":
        exact_jp=has_term(name,"サグラダ") and (has_term(name,"日本語版") or has_term(name,"engames"))
        if not exact_jp:
            return False,"missing_sagrada_japanese_identity",-450

    if g["game_id"]=="dominion-2nd" and not has_term(name,"日本語版"):
        return False,"missing_dominion_japanese_base_identity",-450
    if g["game_id"]=="king-of-tokyo-new" and not has_term(name,"日本語版"):
        return False,"missing_king_of_tokyo_japanese_edition",-450
    if g["game_id"]=="pig-10" and not (has_term(name,"日本語版") or has_term(name,"日本語説明書付き")):
        return False,"missing_pig10_japanese_edition",-450
    if g["game_id"]=="magic-maze-pocket" and not has_term(name,"日本語版"):
        return False,"missing_magic_maze_pocket_japanese_edition",-450
    if g["game_id"]=="machi-koro" and not (has_term(name,"街コロ") and has_term(name,"新装版") and (has_term(name,"グランディング") or has_term(name,"Grounding"))):
        return False,"missing_machi_koro_new_edition_identity",-450
    required=CONTEXT_RULES.get(g["game_id"])
    if required and g["game_id"] not in ("sushi-go-party","take-it-easy","patchwork","the-game") and not any(has_term(name,t) for t in required):
        return False,"missing_product_context",-400
    # Special-case sibling distinction.
    if g["game_id"]=="ito-rainbow" and not has_term(name,"レインボー"):
        return False,"missing_rainbow",-450
    if g["game_id"]=="codenames-duet" and not (has_term(name,"デュエット") or has_term(name,"duet")):
        return False,"missing_duet",-450
    if g['game_id']=='codenames-duet' and not (has_term(name,'2025') and has_term(name,'日本語版')):
        return False,'duet_edition_unconfirmed',-450
    s=100
    if has_term(name,g["title"]): s+=30
    for t in [z for z in re.split(r"[\s　]+",g.get("rakuten_query","")) if len(norm(z))>=2]:
        if has_term(name,t): s+=3
    if item.get("affiliateUrl"): s+=4
    if item.get("mediumImageUrls"): s+=2
    if item.get("reviewCount") or 0: s+=1
    return True,"ok",s

def is_preorder_listing(name):
    """Derive a conservative reservation flag from the current Rakuten offer title.

    A "再販" or "再生産" label alone is not a reservation; do not infer that.
    This is not an availability or delivery-date guarantee.
    """
    return "予約" in unicodedata.normalize("NFKC", name or "")


def request_items(keyword):
    p={
        "applicationId":APP_ID,
        "keyword":keyword,
        "hits":30,
        "availability":1,
        "imageFlag":1,
        "format":"json",
        "formatVersion":2,
        "elements":"itemName,itemCode,itemUrl,affiliateUrl,mediumImageUrls,reviewAverage,reviewCount,shopName",
    }
    if AFFILIATE_ID:
        p["affiliateId"]=AFFILIATE_ID
    req=urllib.request.Request(
        ENDPOINT+"?"+urllib.parse.urlencode(p),
        headers={
            "accessKey":ACCESS_KEY,
            "Origin":"https://stusaurus.github.io",
            "Referer":"https://stusaurus.github.io/kyo-bodo-jp/",
            "User-Agent":"kyo-bodo-jp/0.3",
        },
    )
    with urllib.request.urlopen(req,timeout=30) as r:
        data=json.loads(r.read().decode("utf-8"))
    items=data.get("Items") or data.get("items") or []
    return [x.get("Item",x.get("item",x)) if isinstance(x,dict) else {} for x in items]

def query_variants(g):
    title=g["title"]
    simple=re.sub(r"[：:・!！?？()（）]"," ",title)
    variants=[g.get("rakuten_query") or title,title,simple+" ボードゲーム"]
    if g["game_id"]=="sushi-go-party":
        variants=[
            "寿司パーティー！ カードゲーム",
            "Gamewright Sushi Go Party",
            "Gamewright 寿司パーティー カードゲーム",
            "スシゴーパーティ",
            "スシゴー パーティ",
            "Sushi Go Party Gamewright",
            "Sushi Go Party ボードゲーム",
        ]+variants
    if g["game_id"]=="take-it-easy":
        variants=[
            "4573591300034",
            "ふるりん本舗 テイクイットイージー",
            "テイクイットイージー 日本語版",
            "テイク・イット・イージー 日本語版",
            "テイクイットイージー ボードゲーム",
        ]+variants
    if g["game_id"]=="patchwork":
        variants=[
            "3558380134831",
            "パッチワーク 2025年新版 日本語版",
        ]+variants
    if g["game_id"]=="qwirkle":
        # Official Japanese retail names alternate クワークル and クゥワークル.
        variants=["クゥワークル 日本語版", "クゥワークル QWIRKLE 日本語版",
                  "クワークル 日本版"]+variants
    if g["game_id"]=="cascadia":
        # Seek the original KenBill base box, not Junior/Rolling/expansions.
        variants=["カスカディア 日本語版 ケンビル",
                  "カスカディア ケンビル ボードゲーム"]+variants
    if g["game_id"]=="nmbr9":
        # Avoid the unrelated fashion brand named NUMBER (N)INE.
        variants=["ナンバーナイン NMBR9 日本語版 ボードゲーム",
                  "NMBR9 メビウスゲームズ タイル"]+variants
    if g["game_id"]=="ticket-ride-europe":
        variants=["ホビージャパン チケット トゥ ライド ヨーロッパ 日本語版", "チケット トゥ ライド ヨーロッパ 日本語版"]+variants
    jan_queries={
        "ticket-ride-europe":"0824968617137",
        "machi-koro":"4560463140249",
        "geister":"4580215110153",
        "penguin-party":"4562365270864",
        "magic-maze-pocket":"0790757739697",
        "pig-10":"4580215110122",
        "zogen":"4571394090701",
        "king-of-tokyo-new":"4981932022680",
        "dominion-2nd":"4981932023069",
        "deep-sea-adventure-boost":"4571394093757",
        "telestrations-2nd":"4560450500865",
        # Manufacturer press release: https://prtimes.jp/main/html/rd/p/000000007.000041113.html
        "animal-old-maid":"4542325120453",
        "eggsposed":"4571394095485",
        "splendor-duel":"3558380101895",
        "catan-junior":"4543471004000",
        "wavelength":"3558380081296",
        "ice-cool":"4981932023021",
        "terraforming-mars":"4542325315200",
        "bomb-busters":"4580071970885",
        "cascadia":"4573346505370",
        "qwirkle":"4573366172019",
        "resistance-avalon":"4981932021201",
        "sagrada":"4580071970045",
        "heat":"0824968113011",
        "the-game":"4542325312223",
        "forbidden-island":"4542325311141",
        "mandala":"4981932024578",
        "quiz-iisen":"4542325120033",
        "nmbr9":"4580215110306",
        "skull":"3558380108337",
    }
    if g["game_id"] in jan_queries:
        variants=[jan_queries[g["game_id"]]]+variants
    out=[]
    for q in variants:
        q=" ".join(q.split()).strip()
        if len(q)>=2 and q not in out:
            out.append(q)
    return out

def fetch_with_retry(keyword):
    last=None
    for attempt in range(4):
        try:
            return request_items(keyword)
        except urllib.error.HTTPError as e:
            last=e
            body=""
            try: body=e.read().decode("utf-8","replace")
            except Exception: pass
            if e.code==429:
                wait=2*(attempt+1)
                print(f"429 for {keyword!r}; retry in {wait}s",file=sys.stderr)
                time.sleep(wait)
                continue
            if e.code==400:
                print(f"400 for {keyword!r}: {body[:240]}",file=sys.stderr)
                return None
            raise
    if last: raise last
    return None

def one(g):
    rejected=[]
    for q in query_variants(g):
        items=fetch_with_retry(q)
        if items is None:
            continue
        candidates=[]
        for item in items:
            ok,reason,s=match_item(g,item)
            if ok:
                candidates.append((s,item,q))
            else:
                rejected.append({"query":q,"item_name":item.get("itemName",""),"reason":reason})
        if candidates:
            candidates.sort(key=lambda z:z[0],reverse=True)
            s,best,q=candidates[0]
            imgs=best.get("mediumImageUrls") or []
            image=""
            if imgs:
                z=imgs[0]
                image=z.get("imageUrl","") if isinstance(z,dict) else str(z)
            hit={
                "item_name":best.get("itemName",""),
                "item_code":best.get("itemCode",""),
                "item_url":best.get("itemUrl") or "",
                "url":best.get("affiliateUrl") or best.get("itemUrl") or "",
                "image_url":image,
                "shop_name":best.get("shopName",""),
                "match_score":s,
                "matched_query":q,
                "preorder":is_preorder_listing(best.get("itemName","")),
            }
            return hit,rejected
        time.sleep(1.1)
    return None,rejected

def valid_url(url):
    try:
        p=urllib.parse.urlparse(url or "")
        return p.scheme=="https" and bool(p.netloc) and (
            p.hostname == "rakuten.co.jp" or (p.hostname or "").endswith(".rakuten.co.jp")
        )
    except Exception:
        return False

def remove_duplicates(out,audit):
    by_code=defaultdict(list)
    for game_id,hit in out.items():
        if hit.get("item_code"):
            by_code[hit["item_code"]].append(game_id)
    duplicate_groups={code:ids for code,ids in by_code.items() if len(ids)>1}
    for code,ids in duplicate_groups.items():
        for game_id in ids:
            audit[game_id]["status"]="unresolved"
            audit[game_id]["reason"]="duplicate_item_code:"+code
            out.pop(game_id,None)
    return duplicate_groups

def main():
    if not APP_ID or not ACCESS_KEY:
        print("Rakuten credentials are not configured; using search fallbacks.")
        OUT.write_text("{}\n",encoding="utf-8")
        REPORT.write_text(json.dumps({"status":"credentials_missing"},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        return
    out={}
    audit={}
    for i,g in enumerate(GAMES,1):
        try:
            hit,rejected=one(g)
            if hit and valid_url(hit.get("url")) and valid_url(hit.get("item_url")):
                out[g["game_id"]]=hit
                audit[g["game_id"]]={
                    "title":g["title"],"status":"ok","reason":"api_current_match",
                    "item_name":hit["item_name"],"item_code":hit["item_code"],
                    "item_url":hit["item_url"],"matched_query":hit["matched_query"],
                    "preorder":hit["preorder"],
                    "rejected_candidates":len(rejected),
                }
                print(f"[{i}/{len(GAMES)}] {g['title']} OK | {hit['item_code']} | {hit['item_name']}")
            else:
                reason="no_safe_match" if not hit else "invalid_rakuten_url"
                audit[g["game_id"]]={"title":g["title"],"status":"unresolved","reason":reason,"rejected_candidates":len(rejected),"rejected_examples":rejected[:8]}
                print(f"[{i}/{len(GAMES)}] {g['title']} UNRESOLVED | {reason}")
                for row in rejected[:5]:
                    print(f"  REJECTED {row['reason']} | {row['item_name']}")
        except Exception as ex:
            audit[g["game_id"]]={"title":g["title"],"status":"unresolved","reason":"error:"+str(ex)}
            print(f"[{i}/{len(GAMES)}] {g['title']} ERROR: {ex}",file=sys.stderr)
        time.sleep(1.1)

    duplicates=remove_duplicates(out,audit)
    if duplicates:
        print("DUPLICATE ITEM CODES REMOVED:",json.dumps(duplicates,ensure_ascii=False),file=sys.stderr)

    # Final safety pass over every retained item.
    bad=[]
    for g in GAMES:
        hit=out.get(g["game_id"])
        if not hit: continue
        ok,reason,_=match_cached_item(g,hit)
        if not ok or not valid_url(hit["url"]) or not valid_url(hit["item_url"]):
            bad.append((g["game_id"],reason))
    for game_id,reason in bad:
        out.pop(game_id,None)
        audit[game_id]["status"]="unresolved"
        audit[game_id]["reason"]="final_validation:"+reason

    OUT.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    summary={
        "total_games":len(GAMES),
        "normal_count":len(out),
        "unresolved_count":len(GAMES)-len(out),
        "duplicate_groups":duplicates,
        "games":audit,
    }
    REPORT.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"RAKUTEN_AUDIT_SUMMARY normal={len(out)}/{len(GAMES)} unresolved={len(GAMES)-len(out)} duplicates={len(duplicates)}")
    for game_id,row in audit.items():
        if row["status"]!="ok":
            print(f"UNRESOLVED {game_id}: {row['reason']}")

if __name__=="__main__":
    main()
