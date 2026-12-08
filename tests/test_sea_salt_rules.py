from scripts import build_site as site
from scripts.experience_links import atlas_experiences,scene_experiences
from scripts.rules_sea_salt import render_sea_salt_rules

def test_tie_wins_before_color_bonus_and_all_route_links_are_exact():
    page = render_sea_salt_rules(lambda title, desc, body, path: body,lambda p:p,lambda p:p)
    for t in ("色ボーナスを足す前", "同点なら賭けに勝つ", "11点", "2点", "3点", "9点", "40点", "35点", "30点"):
        assert t in page
    for tag in ("button","iframe","canvas","script"):
        assert "<"+tag not in page
    u=lambda p:"/test/"+p
    mark="/test/guides/rules/sea-salt-paper/#ss-tide"
    assert mark in atlas_experiences(u,site.e)
    for g in ("two-player","friends","couple"):
        assert mark in scene_experiences(g,u,site.e)
    for g in ("short","cooperative","large-group"):
        assert mark not in scene_experiences(g,u,site.e)
