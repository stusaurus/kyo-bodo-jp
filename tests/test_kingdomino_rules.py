from scripts import build_site as site
from scripts import experience_links as links
from scripts.rules_kingdomino import JP, RULES, districts


def test_kingdomino_pacing_scoring_and_original_sources():
    p = site.RULES_RENDERERS["kingdomino"](site.shell, site.u, site.asset)
    for term in ("土地24枚 / 場4枚", "土地36枚 / 場3枚", "土地48枚 / 場4枚", "斜めの小さな森は別の領地",
                 "王冠がないので", "城が中央である必要はありません", "王冠の総数", JP, RULES):
        assert term in p
    assert districts().count('fill="#367064"') == 5
    assert districts().count('fill="#ffe19a"') == 3
    assert {s for s, (_, _, games) in links.SCENES.items() if "kingdomino" in games} == {"two-player", "family"}
