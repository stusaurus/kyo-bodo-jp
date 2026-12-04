import importlib
import json
from urllib.parse import urlencode

import pytest

from data.catalog import GAMES
from scripts.fetch_rakuten import match_item, query_variants

SKULL = next(g for g in GAMES if g["game_id"] == "skull")
TITLE = "ボードゲーム スカル 2023年新版 日本語版（再販）[ホビージャパン]"
ITEM_CODE = "amiami:12952697"
RIGHT = "https://item.rakuten.co.jp/amiami/toy-021416-s006/"
MOBILE = "http://m.rakuten.co.jp/amiami/i/12952697/"
WRONG = "https://item.rakuten.co.jp/boardgame-album/038-0233/"


def tracking(dst=RIGHT, mobile=MOBILE):
    return "https://hb.afl.rakuten.co.jp/hgc/example/?" + urlencode({"pc": dst, "m": mobile})


def listing(**changes):
    return {"itemName": TITLE, "itemCode": ITEM_CODE, "itemUrl": RIGHT,
            "affiliateUrl": tracking(), **changes}


def cache_row(api):
    return dict(zip(("item_name", "item_code", "item_url", "url"),
                    (api["itemName"], api["itemCode"], api["itemUrl"], api["affiliateUrl"])),
                image_url="https://thumbnail.image.rakuten.co.jp/@0_mall/amiami/cabinet/fixture.jpg")


def test_publisher_edition_and_exact_lookup():
    assert SKULL["edition"] == "2023年新版 日本語版"
    assert (SKULL["players_min"], SKULL["players_max"], SKULL["play_time_min"],
            SKULL["play_time_max"], SKULL["age"]) == (3, 6, 15, 45, 10)
    assert SKULL["specs_source"] == "https://hobbyjapan.games/skull/"
    assert query_variants(SKULL)[0] == "3558380108337"
    assert match_item(SKULL, listing())[0]
    assert match_item(SKULL, listing(itemUrl=tracking()))[0]


@pytest.mark.parametrize("changes", [
    {"itemName": "送料無料［スカルキング］日本語版 リゴレボードゲーム カードゲーム",
     "itemCode": "boardgame-album:10001312", "itemUrl": WRONG, "affiliateUrl": tracking(WRONG)},
    {"itemName": "スカル・キング 2023年新版 日本語版 ホビージャパン"},
    {"itemName": "スカル 日本語版 ホビージャパン"},
    {"itemName": "スカル 2023年新版 日本語版 ホビージャパン 中古"},
    {"itemCode": "amiami:12952698"},
    {"itemUrl": WRONG},
    {"affiliateUrl": tracking(WRONG)},
    {"affiliateUrl": tracking(mobile="https://m.rakuten.co.jp/amiami/i/12952698/")},
    {"affiliateUrl": tracking() + "&pc=" + WRONG},
    {"affiliateUrl": RIGHT},
    {"affiliateUrl": ""},
])
def test_wrong_edition_or_destination_never_qualifies(changes):
    assert not match_item(SKULL, listing(**changes))[0]


def test_build_revalidates_bad_cache_before_html_and_client_json(tmp_path, monkeypatch):
    # Use the real asset tree; only the cached response and output directory
    # are swapped. Revalidation is exercised by importing the builder fresh.
    import scripts.build_site as build
    fake_rows = {
        "skull": cache_row(listing(affiliateUrl=tracking(WRONG))),
    }
    real_read=build.Path.read_text
    def read(p,*args,**kwargs):
        if p.name=="rakuten_cache.json":
            return json.dumps(fake_rows)
        return real_read(p,*args,**kwargs)
    monkeypatch.setattr(build.Path,"read_text",read)
    real_exists=build.Path.exists
    monkeypatch.setattr(build.Path,"exists",
                        lambda p: True if p.name=="rakuten_cache.json" else real_exists(p))
    try:
        build=importlib.reload(build)
        assert "skull" not in build.RAKUTEN
        page=build.game_page(SKULL)
        assert "15〜45分" in page
        assert "先に2勝すると勝ち" in page
        assert '商品画像は未取得' in page
        assert 'data-track="rakuten_search_click" data-game-id="skull"' in page
        assert 'data-affiliate="rakuten" data-game-id="skull"' not in page
        assert page.count(RIGHT) == 2
        assert "商品ページを見る（通常リンク）" in page
        assert WRONG not in page
        card = next(g for g in build.public_game_data() if g["game_id"] == "skull")
        assert "2023年新版" in card["rakuten_query"]
        fake_rows["skull"]=cache_row(listing())
        build=importlib.reload(build)
        assert build.RAKUTEN["skull"]["url"] == tracking()
    finally:
        monkeypatch.undo()
        importlib.reload(build)
