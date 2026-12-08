from pathlib import Path
from xml.etree import ElementTree as ET
from scripts.rules_dragomino import PATH, JP, RULES, render_dragomino_rules
from scripts import build_site as site
from scripts.experience_links import ATLAS, atlas_experiences, scene_experiences


def test_dragomino_rule_edges_edition_and_no_playable_assets():
    s = render_dragomino_rules(lambda *x: x[2], lambda p: p, lambda p: p)
    assert PATH == 'guides/rules/dragomino/'
    for value in (JP, RULES, '6歳以上', '英語ルールは5歳以上', '森のたまご1個 ＋ 雪のたまご1個', '合計2個',
                  'めくるまでは2点ではありません', '違う地形も置けます', '手番順は変えません', '同点の中で殻が多い'):
        assert value in s
    assert not any(f'<{tag}' in s for tag in ('input', 'script', 'button', 'canvas', 'iframe'))
    p = Path(__file__).resolve().parents[1] / 'assets/rules/dragomino-moss-and-snow.svg'
    svg = ET.parse(p).getroot()
    assert svg.get('viewBox') == '0 0 960 480' and p.stat().st_size < 20000
    assert not any('http:' in (e.get('href') or '') or 'https:' in (e.get('href') or '') for e in svg.iter())


def test_dragomino_uses_four_existing_discovery_routes():
    u = lambda p: '/test/' + p
    fragment = '/test/' + PATH + '#dg-two-eggs'
    assert ATLAS == 'journal/game-mechanisms/'
    assert fragment in atlas_experiences(u, site.e)
    for name in ('short', 'two-player', 'family'):
        assert fragment in scene_experiences(name, u, site.e)
    for name in ('cooperative', 'large-group'):
        assert fragment not in scene_experiences(name, u, site.e)
