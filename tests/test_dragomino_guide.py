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


def test_japanese_catalog_age_and_legal_nonmatching_placement_are_aligned():
    from data.catalog import GAMES, VERIFIED_SPECS_SOURCES

    entry = next(g for g in GAMES if g['game_id'] == 'dragomino')
    assert (entry['players_min'], entry['players_max'], entry['play_time_min'], entry['play_time_max'], entry['age']) == (2, 4, 15, 15, 6)
    assert entry['specs_source'] == VERIFIED_SPECS_SOURCES['dragomino'] == JP
    assert entry['rakuten_query'] == 'ドラゴミノ 日本語版 ボードゲーム'
    choose, place, collect = entry['how_to_play']
    assert '1枚' in choose
    assert '辺で接する' in place and '違う地形でも置ける' in place
    assert '同じ地形が新しく辺で接した組ごと' in collect and '1個' in collect
