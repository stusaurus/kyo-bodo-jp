"""Standalone illustrated instructions belong beside, not instead of, product pages."""
import re
from pathlib import Path

from scripts import build_site as site

EXPECTED = {
    "lost-cities": ("example", "expedition-plate", "6を先に出す"),
    "patchwork": ("pw-example", "pw-sampler", "残り9個"),
    "bandido": ("example", "bd-cutaway", "カードの境目で道を確認"),
    "scout": ("sc-example", "sc-stage-art", "4・5・6をそろえる"),
    "love-letter": ("example", "ll-cover", "今当てるか。先に確かめるか。"),
    "6nimmt": ("sn-example", "sn-field-art", "相手の46が先に入る"),
    "ito": ("ito-example", "ito-collage", "文庫本を先に出すと？"),
    "the-mind": ("mind-example", "mind-portrait", "飛ばした札が複数でも"),
    "lama": ("lama-score", "lama-scene", "5 ＋ 10 ＝ 15失点"),
    "the-game": ("tg-example", "tg-meridian", "43から33へ"),
    "coyote": ("cy-example", "cy-dusk", "直前の数字が合計と同じなら"),
    "dobble": ("db-example", "db-cover", "カードの行き先が逆になる。"),
    "saboteur": ("sa-example", "sa-cover", "新しい道は、入口とつながる？"),
    "geistesblitz": ("gb-example", "gb-hero", "同じコマを取る？ 写っていないコマを探す？"),
    "word-basket": ("wb-example", "wb-cover", "順番はない。言葉を見つけた人から。"),
    "codenames": ("cn-example", "cn-cover", "一言で、味方を何人見つけられる？"),
}

def test_distinct_static_guides_have_correct_crosslinks():
    optional = {gid for gid in ("catan", "sky-team", "splendor", "carcassonne", "nanjamonja", "geister", "blokus") if gid in site.RULES_GUIDES}
    assert set(site.RULES_GUIDES) == set(EXPECTED) | optional == set(site.RULES_RENDERERS)
    for game, (anchor, illustration, detail) in EXPECTED.items():
        path = site.RULES_GUIDES[game]
        html = site.RULES_RENDERERS[game](site.shell, site.u, site.asset)
        assert f'id="{anchor}"' in html and f'href="#{anchor}"' in html
        assert f'class="{illustration}"' in html and detail in html
        assert site.canon(path) in html
        assert site.u(f"games/{game}/") in html
        assert 'data-affiliate=' not in html
        article = re.search(r"<article\b.*?</article>", html, re.S).group()
        assert not re.search(r"<(?:button|canvas|iframe|script)\b", article)
        images = re.findall(r"<img\b[^>]*>", article)
        if game == "coyote":
            assert len(images) == 1 and 'data-editorial-art="coyote"' in images[0]
            assert 'rules-coyote-editorial-640.webp' in images[0] and 'https://' not in images[0]
        else:
            assert not images
        assert len(re.findall(r"<h1(?:\s[^>]*)?>", html)) == 1
        assert f'href="{site.u(path)}"' in site.game_page(site.BY_ID[game])

def test_detailed_rules_status_covers_entire_catalog_without_outrunning_release():
    p = Path(__file__).resolve().parents[1] / "docs" / "rules-guides" / "status.tsv"
    _, *rows = p.read_text().splitlines()
    entries = {line.split("\t")[0] for line in rows}
    assert len(rows) == len(entries) == 100
    assert entries == set(site.BY_ID)


def test_wave_two_titles_have_verifiable_rule_examples():
    scout = site.RULES_RENDERERS["scout"](site.shell, site.u, site.asset)
    for phrase in ("全部まとめて180度", "左端か右端", "4と6の間", "6・7の2枚",
                   "まだ自分の番", "残り22枚", "oinkgames.com/ja/games/analog/scout"):
        assert phrase in scout
    letter = site.RULES_RENDERERS["love-letter"](site.shell, site.u, site.asset)
    for phrase in ("日本語第2版", "基本カード", "16枚", "兵士", "道化", "arclightgames.jp"):
        assert phrase in letter

def test_scout_two_player_uses_the_last_chip_without_passing_the_turn():
    guide = site.RULES_RENDERERS["scout"](site.shell, site.u, site.asset)
    for phrase in ("場札は8が1枚", "左から2・4・7", "場札は0枚",
                   "手札から4を出せます", "チップが0枚でも、ショーできるなら続行",
                   "この場でラウンド終了"):
        assert phrase in guide
    assert guide.count('class="sc-duet-pane ') == 2
    assert '<button' not in guide[guide.index('<figure class="sc-duet"'):guide.index('<footer class="sc-sources"')]


def test_nimmt_identifies_both_types_of_forced_pickup_and_official_scoring():
    from scripts.rules_six_nimmt import FIELD, heads, row_for
    assert (heads(55), heads(70), heads(45), heads(88), heads(57)) == (7, 3, 2, 5, 1)
    assert row_for(FIELD, 48) == 0 and row_for(FIELD, 7) is None
    assert sum(map(heads, FIELD[0] + (46,))) == 5
    guide = site.RULES_RENDERERS["6nimmt"](site.shell, site.u, site.asset)
    for fact in ("1〜104", "手札10枚", "先にA列", "最初の5枚", "4列から1列を選んで",
                 "累計失点が66以上", "同点なら勝利を分け合います", "mobius-games.co.jp", "04910-GB-AmigoRule.pdf"):
        assert fact in guide

def test_ito_original_cooperative_edition_and_life_rules():
    from scripts.rules_ito import EXAMPLE
    assert [n for n, _ in EXAMPLE] == [18, 47, 83]
    html = site.RULES_RENDERERS["ito"](site.shell, site.u, site.asset)
    for phrase in ("2019年版・クモノイト", "ライフは3", "2人では回復なし", "モモちゃん",
                   "ライフが0になれば全員の負け", "47より小さい18", "arclightgames.jp/product/ito/"):
        assert phrase in html


def test_the_mind_base_edition_no_fixed_order_shared_hit_points():
    html = site.RULES_RENDERERS["the-mind"](site.shell, site.u, site.asset)
    for phrase in ("2〜4人・20分・8歳以上", "自分の手札で一番小さい札", "合図でも伝えません",
                   "1回の誤りで失うHPは1つ", "全員が同意", "HPが0", "TheMind_GB.pdf",
                   "mind-recovery-title", "2 → 1", "49は場に残したまま", "配り直さず同じレベル"):
        assert phrase in html
    for count, last in ((2, 12), (3, 10), (4, 8)):
        assert f'<th scope="row">{count}人</th><td>{last}</td><td>{count}</td><td>1</td>' in html


def test_lama_base_game_loop_distinct_penalties_and_final_round():
    html = site.RULES_RENDERERS["lama"](site.shell, site.u, site.asset)
    for phrase in ("2〜6人・20分・8歳以上", "6の上は6かラマ", "ラマの上はラマか1",
                   "引いた札は同じ手番には出せません", "もう山札からは引けません",
                   "5 ＋ 10 ＝ 15失点", "誰かが40失点以上", "01907-DE-AmigoRule.pdf",
                   "手札は4・5・2", "次の手番に5", "山札が残っていても引けない", "2を残して終了し、2失点"):
        assert phrase in html


def test_the_game_japanese_second_edition_is_not_the_original_hand_rule():
    html = site.RULES_RENDERERS["the-game"](site.shell, site.u, site.asset)
    assert "1人なら8枚・2人なら7枚ずつ・3〜5人なら6枚ずつ" in html
    assert "2枚以上" in html and "次の手番から1枚以上" in html
    assert "43から34は差が9" in html and "＋10" in html and "−10" in html
    assert "1〜9枚" in html and "10枚以上" in html
    assert "TheGame2ed_WebRule_JPN.pdf" in html


def test_coyote_uses_japanese_edition_exact_equality_and_tied_fox():
    from scripts.rules_coyote import EXACT, FACES, challenger_loses
    assert EXACT == sum(FACES) == 11
    assert [challenger_loses(v, EXACT) for v in (10, 11, 12)] == [True, True, False]
    html = site.RULES_RENDERERS["coyote"](site.shell, site.u, site.asset)
    for text in ("1以上の整数", "直前より大きい数字", "疑ったCがライフを1", "宣言したBがライフを1",
                 "同じ最大値が複数でも、0になるのは1枚だけ", "3回の負けで脱落",
                 "www.newgamesorder.jp/games/coyote", "1e_hDDhv3XcnOraZ1tvl4CwpiYiq4a1bT"):
        assert text in html


def test_coyote_reading_order_tells_hidden_from_revealed_and_outcomes():
    html = site.RULES_RENDERERS["coyote"](site.shell, site.u, site.asset)
    sequence = re.search(r'<ol class="cy-sequence".*?</ol>', html, re.S).group()
    assert re.findall(r'<strong>(.*?)</strong>', sequence) == ["8", "11", "コヨーテ！"]
    assert sequence.index("A：") < sequence.index("B：") < sequence.index("C：")
    assert "5</strong> ＋ 3 ＋ 2 ＋ 1 ＝ <strong>11" in html
    assert "11 ＝ 11 ｜ 同じ" in html and "12 ＞ 11 ｜ 超えた" in html
    assert "C：直前のBを疑う" in html


def test_tied_maximum_fox_example_zeroes_a_single_card():
    from scripts.rules_coyote import FOX_TIE_NUMBERS, FOX_TIE_TOTAL, challenger_loses
    assert FOX_TIE_NUMBERS.count(max(FOX_TIE_NUMBERS)) == 2
    assert FOX_TIE_TOTAL == 7
    assert challenger_loses(7, FOX_TIE_TOTAL) and not challenger_loses(8, FOX_TIE_TOTAL)
    html = site.RULES_RENDERERS["coyote"](site.shell, site.u, site.asset)
    figure = re.search(r'<figure class="cy-fox-ledger".*?</figure>', html, re.S).group()
    assert figure.count("<li") == 4 and figure.count('class="cy-fox-zero"') == 1
    assert re.search(r'<del>5</del>[^<]*</small><strong>0</strong>', figure)
    assert "0 ＋ 5 ＋ 2 ＝ <strong>7</strong>" in figure
    assert "実物のカードではありません" in figure


def test_dobble_standard_card_routing_and_japanese_primary_source():
    from scripts.rules_dobble import JP_RULES, HJ_EDITION
    result = site.RULES_RENDERERS["dobble"](site.shell, site.u, site.asset)
    for fact in ("55枚", "8つのマーク", "大きさが違っても", "ザ・タワー", "井戸掘り",
                 'aria-label="中央から自分へ"', 'aria-label="自分から中央へ"',
                 "アツアツポテト", "毒された贈り物", "スリーカード", "8枚以下",
                 "最初に自分の山をなくした人", "最も多く取った人",
                 "図は仕組みの説明用で、実物のカードではありません", JP_RULES, HJ_EDITION):
        assert fact in result

def test_dobble_three_cards_require_one_symbol_shared_by_all_three():
    from itertools import combinations
    from scripts.rules_dobble import THREE_MISMATCH, THREE_MATCH
    bad, good = (list(map(set, rows)) for rows in (THREE_MISMATCH, THREE_MATCH))
    assert all(len(a & b) == 1 for a, b in combinations(bad, 2))
    assert not set.intersection(*bad)
    assert set.intersection(*good) == {"wave"}
    result = site.RULES_RENDERERS["dobble"](site.shell, site.u, site.asset)
    for text in ("不成立：組ごとに印が違う", "成立：同じ印が3枚にある", "AとC：赤いひし形",
                 "青い三本波は3枚すべてにある", "比べる印だけを抜き出しています"):
        assert text in result
    assert '<button' not in result.split('<article class="db-guide"', 1)[1].split("</article>", 1)[0]


def test_codenames_standard_turn_and_edition_sources():
    from scripts.rules_codenames import HJ, EDITION, CGE
    result = site.RULES_RENDERERS["codenames"](site.shell, site.u, site.asset)
    for expected in (HJ, EDITION, CGE, "少なくとも1回", "数字＋1回まで", "先攻", "相手の最後の1枚", "選んだチームが即敗北"):
        assert expected in result
    assert '<canvas' not in result


def test_word_basket_standard_end_and_publisher():
    from scripts.rules_word_basket import PUBLISHER, RULEBOOK
    result = site.RULES_RENDERERS["word-basket"](site.shell, site.u, site.asset)
    for expected in (PUBLISHER, RULEBOOK, "こたつ", "つくえ", "えんぴつ", "リーチ", "4文字以上", "ちょうど5文字", "最初に箱の中に入った1枚", "ワイルドが一番上にならない"):
        assert expected in result
    assert result.count("<details>") == 4
    assert "商品画像ではありません" in result


def test_geistesblitz_standard_distinguishes_match_and_absent_candidates():
    from scripts.rules_geistesblitz import JP, PDF
    result = site.RULES_RENDERERS["geistesblitz"](site.shell, site.u, site.asset)
    for word in (JP, PDF, "青い本 ＋ 白いネズミ", "赤い本 ＋ 緑のネズミ", "白いおばけ", "色も形も写っていない", "色も形も同じ", "コマを取らずに答えを声に出します"):
        assert word in result

def test_saboteur_uses_japanese_standard_role_deal_and_prevents_disconnected_extensions():
    from scripts.rules_saboteur import JP
    html = site.RULES_RENDERERS["saboteur"](site.shell, site.u, site.asset)
    assert JP in html and "分断の先だけには置けない" in html
    assert "90度回転は不可" in html and "手番は飛ばさない" in html
    assert "役割は1枚余らせる" in html and "3ラウンド後" in html
    assert re.findall(r"<tr><th scope='row'>(\d+)</th><td>(\d+)</td><td>(\d+)</td><td>(\d+)</td>",html) == [
        tuple(map(str,row)) for row in [(3,3,1,6),(4,4,1,6),(5,4,2,6),(6,5,2,5),(7,5,3,5),(8,6,3,4),(9,7,3,4),(10,7,4,4)]
    ]

def test_saboteur_goal_cards_reveal_only_on_reaching_and_have_a_specific_exception():
    html = site.RULES_RENDERERS["saboteur"](site.shell, site.u, site.asset)
    section = re.search(r'<aside class="sa-goals".*?</aside>', html, re.S).group()
    for text in ("上だけをめくる", "上下の両方をめくる", "下は伏せたまま",
                 "どちらか一方に金塊", "表にしたゴール札だけの例外",
                 "手札から出す通路札にはこの例外を使えません"):
        assert text in section
    assert section.count('role="img"') == 2
    assert not re.search(r'<(?:button|canvas|iframe|script)\b', section)


def test_sky_team_preview_is_gated_unindexed_and_distinguishes_sum_and_difference():
    from scripts.rules_sky_team import ART, PATH, render_sky_team_rules
    html = render_sky_team_rules(site.shell, site.u, site.asset)
    for key in ("エンジンは合計。傾きは差。", "滑走路へ1マス", "今の傾きのまま",
                "ブレーキ値<strong>未満", "同じでは止まりきれず敗北", "noindex, nofollow",
                "英語PDF", "スカイチームの作品情報"):
        assert key in html
    assert f'src="{site.asset(ART)}"' in html
    assert site.canon(PATH) in html and 'data-affiliate=' not in html
    article = re.search(r"<article\b.*?</article>", html, re.S)
    assert article and "data-editorial-art" in article.group()
    assert not re.search(r"<(?:button|canvas|iframe|script)\b", article.group())
    assert site.SKY_TEAM_PREVIEW == ("sky-team" in site.RULES_GUIDES)
    if not site.SKY_TEAM_PREVIEW:
        assert f'href="{site.u(PATH)}"' not in site.game_page(site.BY_ID["sky-team"])

def test_catan_preview_trades_one_wool_and_does_not_claim_japanese_manual_verified():
    from scripts.rules_catan import EN, FAQ, JP, PATH, render_catan_rules
    html = render_catan_rules(site.shell, site.u, site.asset)
    assert all(k in html for k in [EN, FAQ, JP, 'noindex, nofollow', '約60分', '8歳以上',
        '羊毛 2', 'レンガ 1', '隣の交点に建物', '自分の手番で、10点', '日本語基本説明書の現物は未照合'])
    article = re.search(r'<article\b.*?</article>', html, re.S)
    assert article and re.search(r'<svg[^>]+id|<svg[^>]+role="img"', article.group())
    assert not re.search(r'<(?:canvas|iframe|button|script)\b|data-affiliate=', article.group())
    assert site.CATAN_PREVIEW == ('catan' in site.RULES_GUIDES)
    if not site.CATAN_PREVIEW:
        assert site.u(PATH) not in site.game_page(site.BY_ID['catan'])


def test_splendor_preview_shows_real_discount_conditions_without_public_route():
    from scripts.rules_splendor import EN, JP, PATH, SKU, render_splendor_rules
    html = render_splendor_rules(site.shell, site.u, site.asset)
    for term in (EN, JP, SKU, 'sp-art-title', '白 −2', '緑 −1', '白 1', '緑 1', '取る前に場に4枚以上', '手札に3枚まで', '10枚を超えたら', 'それも同じなら', '日本語版の同梱説明書は未照合'):
        assert term in html
    assert 'noindex, nofollow' in html and 'data-affiliate=' not in html
    article = re.search(r'<article\b.*?</article>', html, re.S).group()
    assert not re.search(r'<(?:button|canvas|iframe|script)\b', article)
    assert site.SPLENDOR_PREVIEW == ('splendor' in site.RULES_GUIDES)
    if not site.SPLENDOR_PREVIEW:
        assert site.u(PATH) not in site.game_page(site.BY_ID['splendor'])


def test_carcassonne21_explains_scoring_without_reusing_official_components():
    from scripts.rules_carcassonne import JP, PATH, SUPPLEMENT, render_carcassonne_rules
    html = render_carcassonne_rules(site.shell, site.u, site.asset)
    assert 'noindex, nofollow' in html and '1枚1点' in html and '同数最多なら全員が満点' in html
    assert 'タイル3枚 → 3点' in html and '周囲8枚' in html and '同梱の日本語説明書は未照合' in html
    assert JP in html and SUPPLEMENT in html
    article = re.search(r"<article\b.*?</article>", html, re.S).group()
    assert not re.search(r"<(?:img|button|iframe|canvas|script)\b", article)
    detail = site.game_page(site.BY_ID['carcassonne'])
    assert site.CARCASSONNE_PREVIEW == ('carcassonne' in site.RULES_GUIDES)
    assert site.CARCASSONNE_PREVIEW == (site.u(PATH) in detail)


def test_lost_cities_score_ledger_multiply_before_bonus_and_count_wagers():
    from scripts.rules_guides import lost_cities_rules
    h = lost_cities_rules(lambda title, desc, body, path, extra: body, str, str)
    assert h.index('遠征費を引く') < h.index('賭けの倍率を掛ける') < h.index('8枚以上なら20点を足す')
    assert '賭けカードも枚数に含める' in h
    assert '−4点' in h and '（27 − 20）× 3 ＋ 20' in h and '＝ 41点' in h
    assert h.count('class="expedition-stake"') == 2


def test_bandido_proposed_placement_compares_both_shared_edges():
    from scripts.rules_bandido import _join

    good, bad = _join("good", True), _join("bad", False)
    for chart in (good, bad):
        assert chart.count('class="bd-joint-old"') == 1
        assert chart.count('class="bd-joint-new"') == 1
        assert chart.count('class="bd-joint-seam"') == 1
        assert 'aria-describedby=' in chart
        assert chart.count('class="bd-joint-badge"') == 1
    assert 'bd-joint-no' not in good and 'bd-joint-no' in bad
    assert '上の通路が壁に当たる' in bad


def test_patchwork_contiguity_not_area_earns_bonus():
    from scripts.rules_patchwork import bonus_patch_cells

    def possible(covered):
        return any(all((dx + x, dy + y) in covered for x in range(7) for y in range(7))
                   for dx in range(3) for dy in range(3))

    yes, no = bonus_patch_cells(True), bonus_patch_cells(False)
    assert len(yes) == len(no) == 49
    assert possible(yes) and not possible(no)
    assert yes - no == {(3, 3)} and no - yes == {(7, 3)}

def test_nanjamonja_keeps_basic_and_optional_modes_separate_and_preview_only():
    from scripts.rules_nanjamonja import render_nanjamonja_rules, PATH, WHITE, GREEN
    h = render_nanjamonja_rules(site.shell, site.u, site.asset)
    assert 'data-nn-edition="one"' in h and 'どちらか1箱' in h and '2〜6人' in h
    assert 'data-nn-edition="both"' in h and 'シロ＋ミドリ' in h and '最大12人' in h
    assert site.BY_ID["nanjamonja"]["players_max"] == 6
    assert all(x in h for x in [WHITE, GREEN, "中央の3枚全部", "誰が先か決められない", "別のルール", '<meta name="robots" content="noindex, nofollow">'])
    assert all(x not in h for x in ["<canvas", "<iframe", "1124513554455"])
    detail = site.game_page(site.BY_ID["nanjamonja"])
    assert (site.u(PATH) in detail) == site.NANJAMONJA_PREVIEW
    if site.NANJAMONJA_PREVIEW:
        assert f'href="{site.u(PATH)}" rel="nofollow"' in detail

def test_geister_three_conditions_and_staged_route():
    from scripts.rules_geister import PATH, render_geister_rules
    h = render_geister_rules(site.shell, site.u, site.asset)
    assert 'noindex, nofollow' in h
    assert h.index('data-goal="capture"') < h.index('data-goal="sacrifice"') < h.index('data-goal="escape"')
    assert '角に着くだけでは勝ちではありません' in h and '矢印の向きに盤の外' in h
    assert (site.u(PATH) in site.game_page(site.BY_ID["geister"])) == site.GEISTER_PREVIEW


def test_blokus_corner_edges_cells_and_preview_boundary():
    from scripts.rules_blokus import PATH, RULEBOOK, OLD, CASES, render_blokus_rules
    h = render_blokus_rules(site.shell, site.u, site.asset)
    side = lambda p, q: abs(p[0]-q[0])+abs(p[1]-q[1]) == 1
    corner = lambda p, q: abs(p[0]-q[0]) == abs(p[1]-q[1]) == 1
    for key,_,_,cells,_,_ in CASES:
        assert not set(cells).intersection(OLD)
        assert any(side(p,q) for p in cells for q in OLD) == (key == "own-edge")
        assert any(corner(p,q) for p in cells for q in OLD)
    assert "残り6マスで勝ち" in h and "3ピース" in h and RULEBOOK in h
    assert "noindex, nofollow" in h and "data-affiliate=" not in h
    assert (site.u(PATH) in site.game_page(site.BY_ID["blokus"])) == site.BLOKUS_PREVIEW
