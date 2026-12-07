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


def test_wager_figure_applies_both_signs_after_cost_and_retains_existing_routes():
    from scripts.experience_links import atlas_experiences, scene_experiences
    from scripts.rules_guides import lost_cities_ledger

    html = lost_cities_ledger(m.u)
    assert 'id="lc-wager"' in html
    assert "3 ＋ 6 ＋ 9 − 20 ＝ −2" in html and "× 2 → −4点" in html
    assert "3 ＋ 6 ＋ 9 ＋ 10 − 20 ＝ ＋8" in html and "× 2 → ＋16点" in html
    assert re.findall(r'class="lc-survey-route" d="M12 32H(\d+)"', html) == ["156", "236"]
    assert html.count('class="lc-cost-gate" d="M172') == 2
    assert '8枚ボーナスはありません' in html and '最後の1枚が先に引かれたら置けません' in html
    assert m.u("scenes/two-player/#two-player-quick-filter") in html
    jump = m.u("guides/rules/lost-cities/#lc-wager")
    assert jump in atlas_experiences(m.u, m.e) and jump in scene_experiences("two-player", m.u, m.e)
    assert jump not in scene_experiences("short", m.u, m.e)
