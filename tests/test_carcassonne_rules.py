from pathlib import Path
from scripts import build_site as site
from scripts import experience_links as discovery
from scripts.rules_carcassonne import MOEBIUS, RULEBOOK, PATH, road_map


def test_static_example_and_edition_are_explicit():
    html = site.RULES_RENDERERS["carcassonne"](site.shell, site.u, site.asset)
    assert site.RULES_GUIDES["carcassonne"] == PATH
    assert "カルカソンヌ21 日本語版" in html and "2〜5人 ・ 約35分 ・ 7歳以上" in html
    assert MOEBIUS in html and RULEBOOK in html
    assert "巡回" not in html and "<canvas" not in html
    for txt in ("3点を得て", "紋章が1つなら", "8点", "4点", "それぞれ全点", "草原"):
        assert txt in html
    assert "右端が開いている" in html and "右の終点まで" in html
    assert road_map(True).count("<circle") == 2
    assert road_map(False).count("<circle") == 1


def test_primary_links_fit_people_and_realistic_time():
    assert discovery.TITLE["carcassonne"][3] == MOEBIUS
    assert {k for k, (_, _, ids) in discovery.SCENES.items() if "carcassonne" in ids} == {"two-player", "family"}
    assert (Path(__file__).resolve().parent.parent / "assets/rules/carcassonne-walled-hills.webp").stat().st_size < 32000
