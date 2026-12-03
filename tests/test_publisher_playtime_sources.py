"""Japanese publisher edition specs are the source of truth for purchase filters.

Sources verified 2026-11-21 against matching currently retained Rakuten offers.
The catalogue must not infer a playtime interval from a publisher's single estimate.
"""
from data.catalog_qa_baseline import CATALOG_COUNT, SHORT_COUNT, SOLO_COUNT
from scripts import build_site as site


VERIFIED = {
    "dobble": (2, 8, 6, 15, "https://hobbyjapan.games/dobble/"),
    "splendor": (2, 4, 10, 30, "https://hobbyjapan.games/splendor/"),
    "gobblet-gobblers": (2, 2, 5, 5, "https://sugorokuya.jp/p/gobblet-gobblers"),
    "lost-cities": (2, 2, 10, 30, "https://www.groupsne.co.jp/products/bg/lostcities/original.html"),
}


def test_four_primary_sources_match_age_players_and_publisher_minutes():
    assert len(site.GAMES) == CATALOG_COUNT
    for gid, (pmin, pmax, age, duration, source) in VERIFIED.items():
        game = site.BY_ID[gid]
        assert (game["players_min"], game["players_max"], game["age"]) == (pmin, pmax, age), gid
        assert (game["play_time_min"], game["play_time_max"]) == (duration, duration), gid
        assert game["specs_source"] == source
        assert site.supports_players(game, 2)
        assert site.format_play_time(game) == str(duration) + "分"


def test_sources_are_visible_on_each_product_detail_without_extra_advertising():
    for gid, (_, _, _, duration, source) in VERIFIED.items():
        html = site.game_page(site.BY_ID[gid])
        assert html.count('href="' + source + '"') == 1
        assert '人数・所要時間・対象年齢の確認元' in html
        assert 'rel="noopener noreferrer"' in html
        assert 'data-track="rakuten_search_click"' in html or 'data-affiliate="rakuten"' in html
        assert ('<span><small>時間</small>' + str(duration) + '分</span>') in html
        assert '<link rel="canonical" href="' + site.canon("games/" + gid + "/") + '"' in html


def test_corrected_playtimes_propagate_to_real_pre_purchase_choices():
    splendor = site.BY_ID["splendor"]
    assert splendor["play_time_max"] == 30
    assert splendor["play_time_max"] <= 30
    assert splendor["play_time_max"] > 20  # Not in the 20-minute finder
    for gid in ("dobble", "gobblet-gobblers"):
        assert site.BY_ID[gid]["play_time_max"] <= 20
    html = site.games_index()
    for gid in VERIFIED:
        assert 'data-game-id="' + gid + '"' in html
    # These are publisher estimates, not actual game-session durations or stock claims.
    assert "価格の比較ではありません" in html
    assert "ゲーム一覧" in html


def test_publisher_specs_do_not_create_a_new_verified_rakuten_offer():
    for gid in VERIFIED:
        game = site.BY_ID[gid]
        assert "rakuten_query" in game
        assert "specs_source" in game
        # The official source is documentation, not an invented affiliate destination.
        assert game["specs_source"].startswith("https://")
        assert not game["specs_source"].startswith("https://hb.afl.rakuten.co.jp/")


def test_scout_and_love_letter_second_edition_publisher_specs():
    for gid,players,age,minutes,source in (
        ("scout",5,9,20,"https://oinkgames.com/ja/games/analog/scout/"),
        ("love-letter",5,10,5,"https://arclightgames.jp/product/246loveletter/"),
    ):
        g = site.BY_ID[gid]
        assert g["players_min"] == 2 and g["players_max"] == players
        assert g["age"] == age and g["play_time_min"] == g["play_time_max"] == minutes
        assert g["specs_source"] == source
        assert site.supports_players(g,5) and not site.supports_players(g,6)
        html = site.game_page(g)
        assert html.count('href="' + source + '"') == 1
        assert site.format_play_time(g) == str(minutes) + "分"
    assert site.BY_ID["love-letter"]["edition"] == "アークライト 第2版"


def test_nine_tiles_and_crew_publisher_estimates_and_short_filter():
    for gid, pmax, age, duration, source in (
        ("nine-tiles", 4, 6, 15, "https://oinkgames.com/ja/games/analog/nine-tiles/"),
        ("the-crew-deep-sea", 5, 10, 20, "https://www.gp-inc.jp/cardgame_thecrew_deepseamission.html"),
    ):
        g = site.BY_ID[gid]
        assert (g["players_min"],g["players_max"],g["age"]) == (2,pmax,age)
        assert (g["play_time_min"],g["play_time_max"]) == (duration,duration)
        assert g["specs_source"] == source
        assert site.format_play_time(g) == str(duration)+"分"
        detail = site.game_page(g)
        assert detail.count('href="'+source+'"') == 1
        assert '<span><small>時間</small>'+str(duration)+'分</span>' in detail
        assert 'data-short-game="'+gid+'"' in site.short_time_finder()
    assert site.BY_ID["the-crew-deep-sea"]["cooperative"]
    assert not site.supports_players(site.BY_ID["nine-tiles"],5)
    guide = site.two_player_cooperative_guide()
    short_group = guide.split("20分以内（",1)[1].split("</section>",1)[0]
    assert 'data-cooperative-game="the-crew-deep-sea"' in short_group
