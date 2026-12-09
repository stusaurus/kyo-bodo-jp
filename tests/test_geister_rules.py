from scripts import build_site as site
from scripts.experience_links import atlas_experiences, scene_experiences
from scripts.rules_geister import ART, LEAFLET, MOBIUS, render_geister_rules

def test_same_capture_opposite_4th_piece_endings():
    u=lambda path: '/check/'+path
    doc=render_geister_rules(lambda t,d,b,p,**k:b,u,u)
    for word in (MOBIUS,LEAFLET,'2人専用・20分・10歳以上','指定された8マス','斜めには動けません',
                 '取ったあなたの勝ち','取らせた相手の勝ち','角に着いただけでは勝ちではありません'):
        assert word in doc
    assert '独自イラスト' in ART and not any(x in doc for x in ('<button','<canvas','<script','<img'))
    jump='/check/guides/rules/geister/#gs-capture'
    assert jump in atlas_experiences(u,site.e)
    assert all(jump in scene_experiences(s,u,site.e) for s in ('two-player','short','couple'))
    assert 'experience-geister' not in scene_experiences('cooperative',u,site.e)
