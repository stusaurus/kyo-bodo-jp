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


def test_expedition_is_isolated_and_has_static_fallback():
    html = m.game_page(m.BY_ID["lost-cities"])
    assert html.count('id="expedition-trial"') == 1
    assert 'href="#expedition-trial"' in html
    assert 'expedition-trial.js' in html
    assert 'class="expedition-controls" hidden' in html
    assert '21−20＝1点' in html and '14−20＝−6点' in html
    assert '公式デジタル版や本編の試合ではありません' in html
    for game in m.GAMES:
        if game["game_id"] != "lost-cities":
            assert 'id="expedition-trial"' not in m.game_page(game)


def test_expedition_original_art_is_scoped():
    html = m.game_page(m.BY_ID["lost-cities"])
    assert html.count('expedition-world.svg') == 2
    assert '商品と独自の遠征イメージ' in html
    assert 'expedition-world.svg' not in m.game_page(m.BY_ID["dobble"])
    assert (m.ROOT / "assets" / "expedition-world.svg").stat().st_size < 90000
