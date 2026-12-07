from scripts import build_site as site, experience_links as links
from scripts.rules_azul import JP, RULES, intersections


def test_azul_basic_edition_and_draft_tension():
    p = site.RULES_RENDERERS["azul"](site.shell, site.u, site.asset)
    assert all(x in p for x in [JP, RULES, "2人は5枚、3人は7枚、4人は9枚",
        "ほかの段には分けられません", "横3枚 ＋ 縦2枚 ＝ 5点",
        "縦列は各7点", "同じ色を5枚貼った色は各10点"])
    assert "新しい1枚も両方に含めた合計5点" in intersections()
    assert {s for s, (_, _, games) in links.SCENES.items() if "azul" in games} == {"two-player","couple"}
