from scripts.rules_tokyo import example_signal, JP, RULES
from scripts import build_site as site, experience_links as exp

def test_japanese_revision_keeps_entry_and_yield_in_different_phases():
    guide=site.RULES_RENDERERS["king-of-tokyo-new"](site.shell,site.u,site.asset)
    assert example_signal()==({"A":5,"B":7,"C":8},(3,1,4),1)
    for needle in ("2016年日本語基本版","2〜6人","約30分","8歳以上","ライフ10、勝利点0",
                   "振り直しは2回まで","攻撃の目は不要です","カードの効果でライフが減っただけでは退けません",
                   "2〜4人はシティだけ。5〜6人なら湾も使う","残りが4人以下","20点以上","この手番で4点",JP,RULES):
        assert needle in guide,needle
    assert {s for s,(_,_,titles) in exp.SCENES.items() if "king-of-tokyo-new" in titles}=={"family","friends","two-player"}
