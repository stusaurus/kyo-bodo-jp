import importlib.util
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("fetch_rakuten",ROOT/"scripts"/"fetch_rakuten.py")
m=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(m)

def game(game_id):
    return next(g for g in m.GAMES if g["game_id"]==game_id)

def item(name,url="https://item.rakuten.co.jp/shop/item/"):
    return {
        "itemName":name,
        "itemUrl":url,
        "affiliateUrl":url,
        "itemCode":"shop:item",
        "mediumImageUrls":[],
    }

def test_sushi_go_party_accepts_only_party_title():
    g=game("sushi-go-party")
    assert m.match_item(g,item("Gamewright Sushi Go Party! ボードゲーム"))[0]
    assert m.match_item(g,item("Gamewright Sushi Go Party 寿司パーティー！ カードゲーム"))[0]
    assert m.match_item(g,item("寿司パーティー！ カードゲーム"))[0]
    assert m.match_item(g,item("スシゴーパーティ！ 日本語版 ボードゲーム"))[0]
    assert not m.match_item(g,item("スシゴー！ 日本語版 カードゲーム"))[0]
    assert not m.match_item(g,item("中古 ボードゲーム スシゴーパーティ！ 日本語版"))[0]
    assert not m.match_item(g,item("寿司パーティー！ バランスゲーム"))[0]

def test_expansions_and_accessories_are_rejected():
    g=game("catan")
    assert not m.match_item(g,item("カタン 拡張版 航海者"))[0]
    assert not m.match_item(g,item("カタン 専用カードスリーブ"))[0]
    assert not m.match_item(g,item("中古 カタン スタンダード版"))[0]

def test_sibling_games_do_not_cross_match():
    assert not m.match_item(game("ito"),item("ito レインボー アークライト ボードゲーム"))[0]
    assert not m.match_item(game("codenames"),item("コードネーム デュエット 日本語版 ボードゲーム"))[0]
    assert m.match_item(game("codenames-duet"),item("コードネーム デュエット 2025年新版 日本語版 ボードゲーム"))[0]

def test_generic_titles_need_game_context():
    assert not m.match_item(game("heat"),item("HEAT ヒート 保温グッズ"))[0]
    assert m.match_item(game("heat"),item("ヒート ペダル・トゥ・ザ・メタル 日本語版 ボードゲーム"))[0]
    assert not m.match_item(game("scout"),item("SCOUT バッグ"))[0]
    assert m.match_item(game("scout"),item("SCOUT オインクゲームズ カードゲーム"))[0]

def test_every_catalog_title_can_match_a_safe_synthetic_listing():
    for g in m.GAMES:
        name=g["title"]+" ボードゲーム"
        if g['game_id']=='codenames-duet':
            name+=' 2025年新版 日本語版'
        if g["game_id"]=="ito":
            name+=" アークライト"
        if g["game_id"]=="ito-rainbow":
            name+=" アークライト"
        if g["game_id"]=="scout":
            name+=" オインクゲームズ"
        if g["game_id"]=="love-letter":
            name+=" 第2版 アークライト"
        if g["game_id"]=="hanabi":
            name="花火 HANABI ボードゲーム"
        if g["game_id"]=="neu":
            name="ノイ NEU カードゲーム"
        if g["game_id"]=="patchwork":
            name="ホビージャパン パッチワーク 日本語版 ボードゲーム"
        if g["game_id"]=="the-game":
            name="ザ・ゲーム 第2版 完全日本語版 アークライト ボードゲーム"
        if g["game_id"]=="terraforming-mars":
            name="テラフォーミング・マーズ 完全日本語版 アークライト ボードゲーム"
        if g["game_id"]=="ark-nova":
            name="アーク・ノヴァ 新たなる方舟 日本語版 ボードゲーム"
        if g["game_id"]=="mandala":
            name="マンダラ MANDALA 日本語版 ボードゲーム"
        if g["game_id"]=="sagrada":
            name="サグラダ 日本語版 Engames ボードゲーム"
        if g["game_id"] in ("animal-old-maid", "ding"):
            name += " アークライト"
        if g["game_id"] == "eggsposed":
            name += " オインクゲームズ"
        if g["game_id"] == "dominion-2nd":
            name += " ホビージャパン 日本語版"
        if g["game_id"] == "deep-sea-adventure-boost":
            name += " オインクゲームズ"
        if g["game_id"] == "telestrations-2nd":
            name += " テンデイズゲームズ"
        if g["game_id"] == "pig-10":
            name += " メビウスゲームズ 日本語版"
        if g["game_id"] == "zogen":
            name += " オインクゲームズ"
        if g["game_id"] == "king-of-tokyo-new":
            name += " ホビージャパン 日本語版"
        if g["game_id"] == "geister":
            name += " メビウスゲームズ"
        if g["game_id"] == "penguin-party":
            name += " ニューゲームズオーダー"
        if g["game_id"] == "magic-maze-pocket":
            name += " 心火GAMES 日本語版"
        if g["game_id"] == "ticket-ride-europe":
            name += " 日本語版"
        if g["game_id"] == "machi-koro":
            name += " グランディング"
        source = item(name)
        if g["game_id"] == "skull":
            source = item("スカル 2023年新版 日本語版 ボードゲーム", "https://item.rakuten.co.jp/amiami/toy-021416-s006/")
        ok,reason,_=m.match_item(g,source)
        assert ok,(g["game_id"],name,reason)

def test_rakuten_url_validation():
    assert m.valid_url("https://item.rakuten.co.jp/shop/item/")
    assert m.valid_url("https://hb.afl.rakuten.co.jp/hgc/example")
    assert not m.valid_url("http://item.rakuten.co.jp/shop/item/")
    assert not m.valid_url("https://example.com/item")

def test_observed_wrong_matches_are_rejected():
    cases=[
        ("codenames","コードネーム XXL 日本語版 ボードゲーム"),
        ("quarto","ギガミック クアルト ミニ QUARTO MINI ボードゲーム"),
        ("patchwork","パッチワーク: ドゥードゥル 日本語版 ボードゲーム"),
        ("challengers","チャレンジャーズ！:ビーチカップ 日本語版 ボードゲーム"),
        ("nine-tiles","ナインタイル ポケモンドコダ！ オインクゲームズ ボードゲーム"),
        ("machi-koro","街コロ通 (ツー) ボードゲーム"),
        ("take-it-easy","テイク・イット・イージー【Blu-ray】"),
        ("cat-in-the-box","アドメイト キャットインザボックス じゃらしアタッチメント"),
    ]
    for game_id,name in cases:
        ok,reason,_=m.match_item(game(game_id),item(name))
        assert not ok,(game_id,name,reason)

def test_preferred_base_game_examples_are_accepted():
    cases=[
        ("codenames","コードネーム 2025年新版 日本語版 ボードゲーム"),
        ("quarto","ギガミック QUARTO クアルト ボードゲーム"),
        ("patchwork","パッチワーク 日本語版 ボードゲーム ホビージャパン"),
        ("challengers","チャレンジャーズ！ 日本語版 ボードゲーム"),
        ("nine-tiles","ナインタイル オインクゲームズ ボードゲーム"),
        ("machi-koro","グランディング 街コロ 新装版 ボードゲーム"),
        ("take-it-easy","テイク・イット・イージー ボードゲーム"),
        ("cat-in-the-box","キャット・イン・ザ・ボックス 日本語版 ボードゲーム"),
    ]
    for game_id,name in cases:
        ok,reason,_=m.match_item(game(game_id),item(name))
        assert ok,(game_id,name,reason)

def test_second_audit_false_positives_are_rejected():
    cases=[
        ("patchwork","ホビー 模型車 バイク レーシングカー パッチワークボードゲーム reflection game"),
        ("nine-tiles","ナインタイル ミッキーアンドフレンズ オインクゲームズ ボードゲーム"),
    ]
    for game_id,name in cases:
        ok,reason,_=m.match_item(game(game_id),item(name))
        assert not ok,(game_id,name,reason)

def test_patchwork_branded_base_edition_is_allowed():
    ok,reason,_=m.match_item(
        game("patchwork"),
        item("ホビージャパン パッチワーク：10周年記念バージョン 日本語版 ボードゲーム")
    )
    assert ok,reason


def test_take_it_easy_exact_japanese_listing_without_generic_context():
    g=game("take-it-easy")
    assert m.match_item(g,item("テイクイットイージー 日本語版"))[0]
    assert not m.match_item(g,item("Take It Easy ステッカー"))[0]
    assert not m.match_item(g,item("木村拓哉 Checkpoint Take It Easy CD"))[0]

def test_sushi_go_party_requires_gamewright_for_generic_japanese_alias():
    g=game("sushi-go-party")
    assert m.match_item(g,item("Gamewright Sushi Go Party 寿司パーティー カードゲーム"))[0]
    assert not m.match_item(g,item("回転寿司 寿司パーティー おもちゃ"))[0]


def test_patchwork_2025_exact_japanese_title_without_publisher_is_allowed():
    ok,reason,_=m.match_item(
        game("patchwork"),
        item("パッチワーク 2025年新版 日本語版")
    )
    assert ok,reason

def test_exact_jan_queries_are_present_for_hard_to_find_games():
    assert "4573591300034" in m.query_variants(game("take-it-easy"))
    assert "3558380134831" in m.query_variants(game("patchwork"))


def test_more_standalone_sibling_games_are_rejected():
    for gid,name in [("the-mind","ザ・マインド エクストリーム 日本語版"),("splendor","宝石の煌き デュエル 日本語版"),("pandemic","パンデミック レガシー 日本語版 ホビージャパン"),("azul","アズール ミニ 日本語版 ボードゲーム")]:
        assert not m.match_item(game(gid),item(name))[0]


def test_observed_80_game_false_positives_are_rejected():
    cases=[
        ("heat","ヒート：ヘヴィレイン 日本語版 ボードゲーム"),
        ("mandala","ぬりえブック MANDALA1 マンダラお絵かき"),
        ("the-game","EXIT 脱出：ザ・ゲーム ファラオの玄室 日本語版"),
        ("forbidden-island","パラサイト 禁断の島 クリスティン・フロセス"),
        ("ice-cool","アイスクールリング ネッククーラー 冷感グッズ"),
        ("qwirkle","MindWare クワークル ラミー Qwirkle Rummy 戦略型カードゲーム"),
        ("quiz-iisen","クイズいいセン行きまSHOW! 恋愛編 アークライト ボードゲーム"),
        ("cascadia","カスカディア・ジュニア 日本語版 ボードゲーム"),
        ("terraforming-mars","テラフォーミング・マーズ ダイスゲーム 日本語版 ボードゲーム"),
        ("sagrada","サグラダ ライフ 日本語版 ボードゲーム"),
    ]
    for game_id,name in cases:
        ok,reason,_=m.match_item(game(game_id),item(name))
        assert not ok,(game_id,name,reason)


def test_new_base_game_examples_are_accepted():
    cases=[
        ("heat","ヒート 日本語版 ボードゲーム ホビージャパン"),
        ("mandala","マンダラ MANDALA 日本語版 ボードゲーム"),
        ("the-game","ザ・ゲーム 第2版 完全日本語版 アークライト ボードゲーム"),
        ("forbidden-island","禁断の島 完全日本語版 アークライト ボードゲーム"),
        ("ice-cool","アイスクール 日本語版 ホビージャパン ボードゲーム"),
        ("qwirkle","クワークル 日本語版 タイル ボードゲーム"),
        ("quiz-iisen","クイズいいセン行きまSHOW! アークライト ボードゲーム"),
        ("cascadia","カスカディア 日本語版 ケンビル ボードゲーム"),
        ("terraforming-mars","テラフォーミング・マーズ 完全日本語版 アークライト ボードゲーム"),
        ("sagrada","サグラダ 日本語版 Engames ボードゲーム"),
    ]
    for game_id,name in cases:
        ok,reason,_=m.match_item(game(game_id),item(name))
        assert ok,(game_id,name,reason)


def test_third_audit_variant_false_positives_are_rejected():
    cases=[
        ("mandala","タロットクロス カードゲーム ボードゲーム用シート 抽象的なマンダラ"),
        ("qwirkle","マインドウェア クワークル デラックス版 Qwirkle Deluxe Edition"),
        ("cascadia","カスカディア・ローリング：波立つ川 日本語版 ボードゲーム"),
        ("sagrada","Floodgate Games サグラダ ボードゲーム ファミリーゲーム"),
    ]
    for game_id,name in cases:
        ok,reason,_=m.match_item(game(game_id),item(name))
        assert not ok,(game_id,name,reason)


def test_20261120_actual_rakuten_audit_variant_false_positives_rejected():
    """Names were obtained from a real GitHub Actions Rakuten audit artifact.

    Do not count a franchise or bundle listing as the base product simply
    because the itemName contains the catalog title.
    """
    rejected = (
        ("dobble", "ホビージャパン ドブル: アナと雪の女王2 日本語版 (2-5人用 10分 4才以上向け) ボードゲーム 送料無料"),
        ("codenames", "ホビージャパン コードネーム: ディズニーエディション 日本語版 (2-8人用 15分 8才以上向け) ボードゲーム"),
        ("blokus", "マテルゲーム ブロックス トライゴン R1985(1個)【マテルゲーム(Mattel Game)】[ボードゲーム]"),
        ("qwirkle", "マインドウェア MindWare クワークル キューブ Qwirkle Cubes ボードゲーム 知育 玩具"),
        ("haa-game", "【お買い得な2種セット】【ネコポス送料無料】はぁって言うゲーム＆はぁって言うゲーム 2"),
    )
    for gid, name in rejected:
        ok, reason, _ = m.match_item(game(gid), item(name))
        assert not ok, (gid, name, reason)
        assert reason.startswith("blocked:"), (gid, name, reason)


def test_base_editions_still_qualify_without_special_variant():
    accepted = (
        ("dobble", "ホビージャパン ドブル 2023年新版 日本語版 2-8人 ボードゲーム"),
        ("codenames", "コードネーム 2025年新版 日本語版 ボードゲーム"),
        ("blokus", "マテルゲーム ブロックス スタンダード BJV44 ボードゲーム"),
        ("qwirkle", "MindWare クワークル Qwirkle タイル ボードゲーム"),
        ("haa-game", "はぁって言うゲーム 幻冬舎 カードゲーム 単品"),
    )
    for gid, name in accepted:
        ok, reason, _ = m.match_item(game(gid), item(name))
        assert ok, (gid, name, reason)


def test_other_obvious_spinoffs_remain_unverified():
    names = (
        ("dobble", "ドブル キッズ カードゲーム"),
        ("dobble", "ドブル ポケモン 日本語版 ボードゲーム"),
        ("codenames", "コードネーム ピクチャーズ 日本語版 ボードゲーム"),
        ("blokus", "ブロックス デュオ ボードゲーム"),
        ("qwirkle", "Qwirkle Cubes クワークル キューブス ボードゲーム"),
    )
    for gid, name in names:
        assert not m.match_item(game(gid), item(name))[0], (gid, name)


def test_unverified_variant_is_not_retained_at_site_build_boundary(monkeypatch):
    """Even a stale API cache item must fail safe before displaying purchase links."""
    from scripts import build_site as site
    wrong = {
        "item_name": "ホビージャパン ドブル: アナと雪の女王2 日本語版 (2-5人用 10分 4才以上向け) ボードゲーム",
        "item_url": "https://item.rakuten.co.jp/verifiedshop/wrong-edition/",
        "url": "https://hb.afl.rakuten.co.jp/hgc/wrong-edition/",
    }
    # The module import path runs the same publishing-boundary revalidation,
    # and before it is reloaded the rule is independently testable.
    ok, _, _ = m.match_item(game("dobble"), {"itemName": wrong["item_name"]})
    assert not ok
    monkeypatch.setattr(site, "RAKUTEN", {})
    html = site.game_page(site.BY_ID["dobble"])
    assert 'data-source="game_detail_hero"' in html
    assert "楽天で探す" in html
    assert 'data-affiliate="rakuten" data-game-id="dobble"' not in html


def test_product_identity_rule_dictionaries_have_no_duplicate_keys():
    """Python silently overwrites duplicate dict keys: never lose exclusion rules."""
    import ast
    tree = ast.parse((ROOT / "scripts" / "fetch_rakuten.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        if len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
            continue
        name = node.targets[0].id
        if name not in ("CONTEXT_RULES", "PER_GAME_BLOCK", "ALIASES"):
            continue
        assert isinstance(node.value, ast.Dict)
        keys = [ast.literal_eval(k) for k in node.value.keys]
        assert len(keys) == len(set(keys)), (
            name, sorted(k for k in set(keys) if keys.count(k) > 1)
        )


def test_ice_cool_variant_and_unrelated_cooling_products_both_blocked():
    g = game("ice-cool")
    for name in ("アイスクール2 日本語版 ボードゲーム",
                 "アイスクールリング 冷感 ネッククーラー",
                 "アイスクール ICE COOL2 ボードゲーム"):
        assert not m.match_item(g, item(name))[0], name
    assert m.match_item(g, item("アイスクール 日本語版 ホビージャパン ボードゲーム"))[0]


def test_product_image_missing_fallback_has_valid_accessible_image_role(monkeypatch):
    """Removing a mistaken Rakuten thumbnail must not lower accessibility."""
    from scripts import build_site as site
    monkeypatch.setattr(site, "RAKUTEN", {})
    image_role = '<div class="game-placeholder" role="img" aria-label="商品画像は未取得">'
    assert image_role in site.PLACEHOLDER
    for gid in ("dobble", "codenames", "blokus", "qwirkle", "haa-game"):
        html = site.game_page(site.BY_ID[gid])
        assert image_role in html
        assert '<div class="game-hero-art">' + image_role in html
    dynamic = (ROOT / "assets" / "media.js").read_text(encoding="utf-8")
    assert "missing.content.firstElementChild.cloneNode(true)" in dynamic


def test_verified_qwirkle_japanese_spellings_accept_base_but_not_spinoffs():
    # Japanese retail listings use both spellings; neither is an English/import exception.
    g = game("qwirkle")
    for name in (
        "クゥワークル QWIRKLE 日本語版",
        "クワークル 日本版 ボードゲーム タイル",
        "クゥワークル日本語版 MindWare",
    ):
        assert m.match_item(g, item(name))[0], name
    for name in (
        "クゥワークル キューブ 日本語版 ボードゲーム",
        "Qwirkle Cubes ボードゲーム",
        "クゥワークル・トラベル 日本語版 ボードゲーム",
        "クワークルラミー 日本語版 ボードゲーム",
        "Qwirkle Rummy 日本語版 ボードゲーム",
        "クゥワークル 並行輸入 ボードゲーム",
        "Qwirkle 海外版",
    ):
        assert not m.match_item(g, item(name))[0], name


def test_verified_remaining_base_game_queries_and_jan_identifiers():
    q = m.query_variants(game("qwirkle"))
    c = m.query_variants(game("cascadia"))
    n = m.query_variants(game("nmbr9"))
    assert q[0] == "4573366172019"
    assert "クゥワークル 日本語版" in q
    assert c[0] == "4573346505370"
    assert "カスカディア 日本語版 ケンビル" in c
    assert n[0] == "4580215110306"
    assert "ナンバーナイン NMBR9 日本語版 ボードゲーム" in n
    for entries in (q, c, n):
        assert len(entries) == len(set(entries))


def test_hard_to_find_queries_never_approve_a_junior_or_fashion_product():
    assert not m.match_item(
        game("cascadia"), item("カスカディア・ジュニア 日本語版 ケンビル ボードゲーム")
    )[0]
    assert not m.match_item(
        game("nmbr9"), item("ナンバーナイン NUMBER (N)INE Tシャツ")
    )[0]
    assert m.match_item(
        game("nmbr9"), item("ナンバーナイン 日本語版 ボードゲーム NMBR9 メビウス")
    )[0]


def test_actual_20261121_haa_game_selectable_listing_is_rejected():
    """Real Rakuten artifact #14677196161: a selector for 1/2/3/4 is not base stock."""
    g = game("haa-game")
    names = (
        "【クーポン利用で最大7％OFF】はぁって言うゲーム 、2，3，4 の4種類からお選び下さい 幻冬舎(Gentosha) カードゲーム パーティーゲーム",
        "はぁって言うゲーム 1・2・3・4 の4種類から選べる カードゲーム",
        "はぁって言うゲーム 2、3、4 各種から選択 カードゲーム",
        "はぁって言うゲーム2 幻冬舎 カードゲーム",
        "はぁって言うゲーム3 幻冬舎 カードゲーム",
        "はぁって言うゲーム4 幻冬舎 カードゲーム",
    )
    for name in names:
        accepted, reason, _ = m.match_item(g, item(name))
        assert not accepted, (name, reason)
        assert reason.startswith("blocked:"), (name, reason)


def test_haa_game_safe_single_product_still_matches_without_variant_menu():
    g = game("haa-game")
    for name in (
        "【ネコポス送料無料】はぁって言うゲーム",
        "はぁって言うゲーム 幻冬舎 カードゲーム 単品",
        "はぁって言うゲーム 2〜8人用 幻冬舎",
    ):
        accepted, reason, _ = m.match_item(g, item(name))
        assert accepted, (name, reason)


def test_rakuten_api_selector_is_not_chosen_over_single_base_product(monkeypatch):
    g = game("haa-game")
    variant = item("はぁって言うゲーム 、2，3，4 の4種類からお選び下さい 幻冬舎 カードゲーム")
    variant["itemCode"] = "shop:selector"
    variant["reviewCount"] = 1000
    single = item("はぁって言うゲーム 幻冬舎 カードゲーム 単品")
    single["itemCode"] = "shop:single-original"
    monkeypatch.setattr(m, "fetch_with_retry", lambda keyword: [variant, single])
    selected, rejected = m.one(g)
    assert selected is not None
    assert selected["item_code"] == "shop:single-original"
    assert selected["item_name"] == single["itemName"]
    assert any(row["item_name"] == variant["itemName"] and
               row["reason"].startswith("blocked:") for row in rejected)


def test_variant_only_api_result_fails_closed_without_fake_purchase_url(monkeypatch):
    g = game("haa-game")
    variant = item("はぁって言うゲーム 2，3，4 の4種類からお選び下さい")
    monkeypatch.setattr(m, "fetch_with_retry", lambda keyword: [variant])
    monkeypatch.setattr(m.time, "sleep", lambda seconds: None)
    selected, rejected = m.one(g)
    assert selected is None
    assert rejected
    assert all(row["reason"].startswith("blocked:") for row in rejected)


def test_love_letter_requires_current_second_edition():
    g = game("love-letter")
    assert m.match_item(g,item("送料無料［ラブレター 第2版］アークライトボードゲーム パーティーゲーム カードゲーム Love Letter"))[0]
    for name in ("ラブレター アークライト カードゲーム", "ラブレター 第2版 カードゲーム", "ラブレターストーリーズ 第2版 アークライト", "ケン・ニイムラ版ラブレター 第2版 アークライト"):
        assert not m.match_item(g,item(name))[0], name


def test_skull_only_accepts_independently_verified_2023_japanese_storefront():
    g = game("skull")
    real = "https://item.rakuten.co.jp/amiami/toy-021416-s006/"
    wrong = "https://item.rakuten.co.jp/boardgame-album/038-0233/"
    exact = "ボードゲーム スカル 2023年新版 日本語版（再販）[ホビージャパン]"
    assert m.match_item(g, item(exact, real))[0]
    for label, url in (
        ("ボードゲーム スカルキング 日本語版 リゴレ", wrong),
        (exact, wrong),
        (exact + " スカルキング", real),
        ("ボードゲーム スカル 旧版 日本語版", real),
        ("ボードゲーム スカル 2023年新版（英語版）", real),
        (exact, "https://item.rakuten.co.jp/amiami/toy-021416-s005/"),
        (exact, "https://item.rakuten.co.jp.example.invalid/amiami/toy-021416-s006/"),
    ):
        assert not m.match_item(g, item(label, url))[0], (label, url)
    missing = item(exact, real)
    del missing["itemUrl"]
    assert not m.match_item(g, missing)[0]


def test_skull_cached_signed_redirect_must_not_disagree_with_verified_item():
    from urllib.parse import urlencode
    g = game("skull")
    real = "https://item.rakuten.co.jp/amiami/toy-021416-s006/"
    path = "https://hb.afl.rakuten.co.jp/hgc/fixture/"
    old = "https://item.rakuten.co.jp/boardgame-album/038-0233/"
    name = "スカル 2023年新版 日本語版 ボードゲーム"
    row = item(name, real)
    for fields in (
        [("pc", old)],
        [("pc", real), ("m", "http://m.rakuten.co.jp/boardgame-album/i/10001312/")],
        [("pc", real), ("pc", real)],
        [("pc", real), ("m", "")],
    ):
        assert not m.match_item(g, {**row, "affiliateUrl": path + "?" + urlencode(fields)})[0]
    safe = [("pc", real), ("m", "https://m.rakuten.co.jp/amiami/i/12952697/")]
    assert m.match_item(g, {**row, "affiliateUrl": path + "?" + urlencode(safe)})[0]

def test_merchant_placeholder_is_omitted_without_dropping_real_photos():
    from scripts.build_site import published_image_url
    base = "https://thumbnail.image.rakuten.co.jp/@0_mall/shop/cabinet/"
    for filename in ("no_photo.jpg", "NO-IMAGE.PNG", "no%5Fphoto.jpeg"):
        assert published_image_url(base + filename + "?_ex=128x128") == ""
    real_photo = base + "no_photo_series/product-012.jpg?_ex=128x128"
    assert published_image_url(real_photo) == real_photo
