"""Late-link pages answer first, with labels that the catalog facts must support."""
import re

import pytest

from scripts import build_site as m

SCENES = ("solo", "large-group", "children", "family", "short")


def pages():
    for key in SCENES:
        yield key, m.scene_page(next(s for s in m.SCENES if s["scene_id"] == key))
    yield "three-player", m.three_player_guide()
    yield "gift", m.render_gift_guide(m.BY_ID, m.supports_players, m.card, m.shell, m.e, m.u, m.canon,
                                      m.player_label, m.format_play_time, first_picks=m.first_picks("gift"))


def test_picks_come_right_after_the_hero_with_shop_links():
    for key, html in pages():
        assert html.count('class="section first-picks"') == 1, key
        start = html.index('class="section first-picks"')
        assert html[html.index("<h1"):start].count("<h2") == 0, key
        section = html[start:html.index("</section>", start)]
        ids = re.findall(r'data-first-pick="([^"]+)"', section)
        assert len(ids) == len(set(ids)) == 3, key
        for gid in ids:
            game = m.BY_ID[gid]
            assert m.shop_link(game, "first_picks") in section
            assert game.get("specs_source"), gid
        assert "PR" in section and "人気順・実遊評価ではありません" in section


def test_other_scenes_are_unchanged():
    assert m.first_picks("beginner") == ""


def test_a_label_the_catalog_does_not_support_stops_the_build(monkeypatch):
    monkeypatch.setitem(m.FIRST_PICKS, "short", ("x", (("5分", "catan", {"time": 5}),)))
    with pytest.raises(ValueError):
        m.first_picks("short")
