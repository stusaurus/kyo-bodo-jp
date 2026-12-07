from scripts import build_site as site
from scripts.experience_links import scene_experiences, atlas_experiences
from scripts.rules_blokus import render_blokus_rules, PDF
import re

def test_blokus_japanese_bjv44_is_static_and_color_rules_match_exact_context():
    u = lambda p: "/test/" + p
    g = render_blokus_rules(lambda title,desc,body,path,**kw:body, u, u)
    assert PDF in g and "BJV44" in g and "2〜4人" in g and "15〜20分" in g
    for s in ("隅のマスを覆う", "別色・辺：接してよい", "同色・辺：置けない", "マスの合計", "出し切れば＋15点", "さらに＋5点", "対角の2隅", "共有色は誰の得点にも"):
        assert s in g
    assert g.count('class="bk-paper-grid"') == 3 and not re.search(r'<(button|input|script|canvas)\b',g)
    assert all(site.supports_players(site.BY_ID['blokus'],n) for n in (2,3,4))
    link = "/test/guides/rules/blokus/#bk-corners"
    assert link in atlas_experiences(u, site.e)
    assert all(link in scene_experiences(s, u, site.e) for s in ('two-player','family'))
    assert link not in scene_experiences('short', u, site.e)
