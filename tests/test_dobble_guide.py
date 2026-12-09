from pathlib import Path
from xml.etree import ElementTree as ET
from scripts.rules_dobble import PATH, JP, RULES, render_dobble_rules
from scripts import build_site as site
from scripts.experience_links import atlas_experiences, scene_experiences


def test_dobble_tower_round_and_original_nonplayable_diagrams():
    html = render_dobble_rules(lambda *args: args[2], lambda path: path, lambda path: path)
    for text in (JP, RULES, "2〜8人・約15分・6歳以上", "同じ印は一つだけ", "大きさが違っても",
                 "小さい青い風車", "大きい青い風車", "順番はありません", "裏向きで配ります",
                 "残りは中央に表向きで重ねます", "自分の山に表向きで重ねます", "先に取った人",
                 "いちばん多くカードを集めた人", "3人以上の同点"):
        assert text in html
    assert not any(f'<{tag}' in html for tag in ('input','script','button','canvas','iframe'))
    source = Path(__file__).resolve().parents[1]/'assets/rules/dobble-signal-observatory.svg'
    svg = ET.parse(source).getroot()
    assert svg.get('viewBox') == '0 0 920 480' and source.stat().st_size < 6000
    assert all(elem.tag.split('}')[-1] not in {'image','foreignObject','script'} for elem in svg.iter())


def test_guide_is_linked_from_four_existing_experiences():
    u = lambda path: '/' + path
    dest = u(PATH) + '#do-match'
    assert dest in atlas_experiences(u, site.e)
    for scene in ('short','family','two-player'):
        assert dest in scene_experiences(scene, u, site.e)
    for scene in ('cooperative','large-group'):
        assert dest not in scene_experiences(scene, u, site.e)
    assert site.RULES_GUIDES['dobble'] == PATH
