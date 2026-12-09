from scripts import build_site as site
from scripts.experience_links import atlas_experiences, scene_experiences
from scripts.rules_penguin_party import ART, MANUAL, OFFICIAL, render_penguin_party_rules


def test_pyramid_rule_and_japanese_two_player_exception():
    u = lambda path: "/test/" + path
    guide = render_penguin_party_rules(lambda t,d,b,p,**k: b,u,u)
    for phrase in (OFFICIAL, MANUAL, "2〜6人・15分・6歳以上", "5人なら余った1枚",
                   "最下段は最大8枚", "下に隣り合う2枚", "上に青を置ける", "上に赤は置けない",
                   "手札1枚につき1点", "2点分まで", "14枚ずつ", "残り8枚", "最下段は7枚まで"):
        assert phrase in guide
    assert ART.count('href="#pp-bird"') == 4
    assert not any(tag in guide for tag in ("<image ", "<button", "<canvas", "<script"))
    at = "/test/guides/rules/penguin-party/"
    assert at + "#pp-stack" in atlas_experiences(u,site.e)
    assert all(at + "#pp-stack" in scene_experiences(s,u,site.e) for s in ("family","short"))
    assert at + "#pp-two" in scene_experiences("two-player",u,site.e)
    assert "penguin-party" not in scene_experiences("cooperative",u,site.e)
