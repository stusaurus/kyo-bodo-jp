from pathlib import Path
from xml.etree import ElementTree as ET
from scripts import build_site as site
from scripts.rules_geistesblitz import PATH, JP, RULES, MATCH_EXAMPLE, MISSING_EXAMPLE, example_decision, render_geistesblitz_rules
from scripts.experience_links import atlas_experiences, scene_experiences


def test_two_rules_and_independent_original_art():
    assert example_decision(MATCH_EXAMPLE) == {("本", "青")}
    assert example_decision(MISSING_EXAMPLE) == {("いす", "赤")}
    html = render_geistesblitz_rules(lambda *args: args[2], lambda x: x, lambda x: x)
    for text in (JP, RULES, "2〜8人・20〜30分・8歳以上", "形も色も同じ", "色も形も写っていない", "取るのは青い本", "取るのは赤いいす", "写真カード60枚", "片手で、一つ", "山がなくなったら終了", "獲得したカードがあれば一枚渡します"):
        assert text in html
    assert '<canvas' not in html and '<input' not in html and '<button' not in html and '<iframe' not in html
    source = Path(__file__).resolve().parents[1] / 'assets/rules/geistesblitz-darkroom.svg'
    art = ET.parse(source).getroot()
    assert art.get('viewBox') == '0 0 1000 530' and source.stat().st_size < 9000
    assert not any(elem.tag.split('}')[-1] in {'image', 'foreignObject', 'script'} for elem in art.iter())


def test_sources_and_existing_entry_points_without_short_time_promise():
    u = lambda path: '/' + path
    link = u(PATH) + '#gb-eliminate'
    assert link in atlas_experiences(u, site.e)
    for scene in ('two-player', 'family', 'friends'):
        assert link in scene_experiences(scene, u, site.e)
    for scene in ('short', 'cooperative', 'large-group'):
        assert link not in scene_experiences(scene, u, site.e)
    g = site.BY_ID['geistesblitz']
    assert (g['players_min'], g['players_max'], g['play_time_min'], g['play_time_max'], g['age']) == (2, 8, 20, 30, 8)
    assert 'short' not in g['tags']
    assert site.RULES_GUIDES['geistesblitz'] == PATH
