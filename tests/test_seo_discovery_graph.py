from scripts.seo_discovery_graph import audit_discovery

HOME = "https://example.org/kyo-bodo-jp/"
CATALOG = HOME+"games/"
GAME = CATALOG+"a/"
OTHER = HOME+"scenes/family/"

def test_two_click_discovery_and_query_fragment_deduplication():
    report = audit_discovery(HOME, {HOME,CATALOG,GAME,OTHER}, {
        HOME:["games/", OTHER+"?src=test", "#top"],
        CATALOG:["a/#rules", GAME+"?test=1"],
        GAME:[HOME],
    })
    assert report["reachable_pages"] == 4
    assert report["depth_counts"] == {0:1,1:2,2:1}
    assert report["games_within_two_clicks"] == 1
    assert report["unreachable"] == report["games_beyond_two_clicks"] == []

def test_sitemap_alone_does_not_make_a_page_reachable():
    report = audit_discovery(HOME, {HOME,CATALOG,GAME,OTHER}, {
        HOME:[CATALOG, "https://other.example/kyo-bodo-jp/scenes/family/"],
        CATALOG:[GAME],
    })
    assert report["unreachable"] == [OTHER]
    assert report["games_beyond_two_clicks"] == []

def test_deep_catalog_regression_is_distinct_from_orphan():
    report = audit_discovery(HOME, {HOME,OTHER,CATALOG,GAME}, {
        HOME:[OTHER], OTHER:[CATALOG], CATALOG:[GAME],
    })
    assert report["unreachable"] == []
    assert report["games_beyond_two_clicks"] == [GAME]
    assert report["games_within_two_clicks"] == 0

def test_unlinked_catalog_game_is_not_counted():
    report = audit_discovery(HOME, {HOME,CATALOG,GAME}, {HOME:[CATALOG]})
    assert report["unreachable"] == report["games_beyond_two_clicks"] == [GAME]
