from scripts import build_site as site
from scripts.experience_links import atlas_experiences, scene_experiences
from scripts.rules_nana_toridori import ART, OFFICIAL, render_nana_toridori_rules

def test_exact_edition_and_two_modes():
    u = lambda p: '/test/' + p
    g = render_nana_toridori_rules(lambda t,d,b,p,**k: b,u,u)
    assert all(site.supports_players(site.BY_ID['nana-toridori'],n) for n in range(2,7))
    for txt in (OFFICIAL,'3〜6人は基本ルール、2人はデュエル','8枚','11枚','残り37枚',
                '手前の札がなければ、パスした時点で負け','手札の順：2、3、2','手札の順：2、2、2',
                'この手番に出したのは3だけ','枚数が多い組','ほかの全員が勝ち'):
        assert txt in g
    assert ART.count('href="#nt-bird"')==3
    assert all(tag not in g for tag in ('<script','<canvas','<input','<button','<image '))
    route='/test/guides/rules/nana-toridori/#nt-join'
    assert route in atlas_experiences(u,site.e)
    assert all(route in scene_experiences(s,u,site.e) for s in ('family','short'))
    assert route not in scene_experiences('cooperative',u,site.e)
    assert route not in scene_experiences('two-player',u,site.e)
    assert '/test/guides/rules/nana-toridori/#nt-duel' in scene_experiences('two-player',u,site.e)
