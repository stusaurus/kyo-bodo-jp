"""Lost Cities: verify factual copy, page isolation and correct two-player alternatives."""
import re
from scripts import build_site as m


def test_lost_cities_rules_and_version_are_clear():
    g = m.BY_ID["lost-cities"]
    html = m.game_page(g)
    assert g["players_min"] == g["players_max"] == 2
    assert g["age"] == 10 and g["play_time_max"] == 30
    assert "20点のコスト" in html
    assert "17−20＝−3点" in html and "21−20＝1点" in html
    assert "遠征を始めない：0点" in html
    assert "数字カードのみの例" in html
    assert "マイルストーン" in html
    assert "ロストシティ：オリジナル" in html
    assert "https://www.groupsne.co.jp/products/bg/lostcities/original.html" in html
    assert "ロストシティのルール・得点例" in html
    assert html.count('id="lost-cities-guide"') == 1
    related = html.split('class="section related-section"', 1)[1]
    for gid in ("jaipur", "mandala", "patchwork"):
        other = m.BY_ID[gid]
        assert other["players_min"] == other["players_max"] == 2
        assert m.u("games/" + gid + "/") in related
    assert m.u("games/carcassonne/") not in related
    assert m.u("games/blokus/") not in related
    assert 'id="lost-cities-guide"' not in m.game_page(m.BY_ID["dobble"])
    for source in ("game_detail_hero", "game_detail"):
        assert 'data-source="' + source + '"' in html
    assert '<link rel="canonical" href="' + m.canon("games/lost-cities/") + '"' in html


def test_static_editorial_diagram_and_official_source():
    html = m.game_page(m.BY_ID["lost-cities"])
    assert html.count('class="lost-score-figure"') == 1
    assert html.count('class="lost-score-threshold"') == 2
    assert 'JAN：4580552551602' in html
    assert '2025年8月29日発売' in html
    assert 'ゲームデザイン：ライナー・クニツィア' in html
    assert 'href="https://www.groupsne.co.jp/products/bg/lostcities/original.html" target="_blank" rel="noopener noreferrer"' in html
    for game in m.GAMES:
        rendered = m.game_page(game)
        assert 'expedition-trial' not in rendered
        if game["game_id"] != "lost-cities":
            assert 'lost-score-figure' not in rendered
