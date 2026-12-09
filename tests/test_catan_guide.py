from data.catalog import GAMES
from scripts.experience_links import TITLE, SCENES
from scripts.rules_catan import JP, HOW, FAQ, render_catan_rules


def test_catan_version_metadata_and_existing_intents():
    row = next(x for x in GAMES if x["game_id"] == "catan")
    assert [row[x] for x in ("players_min", "players_max", "play_time_min", "play_time_max", "age")] == [3, 4, 60, 60, 8]
    assert row["specs_source"] == TITLE["catan"][3] == JP
    assert {k for k, v in SCENES.items() if "catan" in v[2]} == {"friends", "family", "long"}


def test_catan_one_turn_and_ending_are_static_and_checkable():
    html = render_catan_rules(lambda _t, _d, body, _p: body, str, str)
    for exp in ("木材2、レンガ1、小麦1", "木材1枚を渡して羊毛1枚を受け取る",
                "間隔ルール", "自分の手番で10点以上", "端数は切り捨て", JP, HOW, FAQ):
        assert exp in html
    assert not any(f"<{tag}" in html for tag in ("button", "input", "canvas", "script", "iframe"))
