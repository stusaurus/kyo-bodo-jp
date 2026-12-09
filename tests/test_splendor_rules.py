from scripts.rules_splendor import cost_breakdown, RULES, JP
from scripts import build_site as site, experience_links as exp

def test_revised_splendor_colors_action_limits_and_tie_break_are_distinct_from_duel():
    assert cost_breakdown((2, 1), (1, 0)) == (1, 1)
    assert cost_breakdown((1, 3), (2, 3)) == (0, 0)
    doc=site.RULES_RENDERERS["splendor"](site.shell,site.u,site.asset)
    for p in ("2024年", "2〜4人", "約30分", "10歳以上", "4つのうち1つ", "直前にその色が4枚以上",
              "金があれば1枚", "金を含むトークンが10枚", "貴族が複数でも", "発展カードが少ない人",
              "15点以上", "勝利を分け合います", JP, RULES):
        assert p in doc, p
    assert "splendor-duel" not in doc
    assert {k for k,(_,_,rows) in exp.SCENES.items() if "splendor" in rows}=={"two-player","couple"}
