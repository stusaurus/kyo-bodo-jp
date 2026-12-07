from scripts.rules_dixit import example_points, JP, RULES
from scripts import build_site as site, experience_links as exp

def test_dixit_refresh_exact_scoring_three_play_and_discovery():
    assert example_points(("B","C","D"), ("B",), {"B":2}) == (3,5,0,0)
    assert example_points(("B","C","D"), (), {"B":2, "C":1}) == (0,4,3,2)
    assert example_points(("B","C","D"), ("B","C","D"), {}) == (0,2,2,2)
    page=site.RULES_RENDERERS["dixit"](site.shell,site.u,site.asset)
    for needle in ("3〜8人","約30分","8歳以上","手札は6枚。3人なら7枚","場は5枚","自分の2枚には投票できません","30点以上","山札切れだけで終了にはなりません","3＋2＝5点",JP,RULES):
        assert needle in page, needle
    assert {g for g,(_,_,ids) in exp.SCENES.items() if "dixit" in ids}=={"family","friends"}
