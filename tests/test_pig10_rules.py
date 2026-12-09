from pathlib import Path
import re

from scripts import build_site as site
from scripts.experience_links import atlas_experiences, scene_experiences
from scripts.rules_pig10 import JP, PDF, render_pig10_rules


def test_pig10_exact_scoring_and_sources():
    u = lambda p: '/test/' + p
    g = render_pig10_rules(lambda title, desc, body, path, **kw: body, u, u)
    for proof in (JP, PDF, '2〜8人', '約15分', '6歳以上', '各3枚', '時計回り', '直前に声に出した値',
                  '8 ＋ 2', '8 ＋ 3', '今出した札も含めて', '直前に手番を行った人', '右隣の人',
                  '中央の札はそのまま', '5を足すか引くか', '0より小さくなる引き算',
                  '直前の札が2なら', '9または2', '山札が切れても', '数字の合計ではなく<strong>枚数'):
        assert proof in g
    assert '<button' not in g and '<script' not in g and '<canvas' not in g
    art = Path('assets/rules/pig10-market-rail.svg').read_text()
    assert art.count('href="#ring"') == 10 and '<script' not in art and '<image ' not in art
    route = '/test/guides/rules/pig-10/#p10-ten'
    assert route in atlas_experiences(u, site.e)
    assert all(route in scene_experiences(s, u, site.e) for s in ("family", "short"))
    assert route not in scene_experiences('cooperative', u, site.e)
    assert all(site.supports_players(site.BY_ID['pig-10'], n) for n in range(2,9))
    assert g.count('href="#ring"') == 10 and 'aria-hidden="true"' in g
