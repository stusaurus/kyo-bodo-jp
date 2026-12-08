from pathlib import Path
import xml.etree.ElementTree as et

from scripts.build_site import RULES_GUIDES
from scripts.rules_sky_team import PATH, render_sky_team_rules
from scripts.experience_links import SCENES

def test_sky_team_existing_entries():
    assert RULES_GUIDES["sky-team"] == PATH
    for key in ("two-player", "short", "cooperative"):
        assert "sky-team" in SCENES[key][2]

def test_montreal_example_and_final_gate():
    doc = render_sky_team_rules(lambda title, desc, doc, route: doc, lambda path: path, lambda path: path)
    assert "2人専用・20分・12歳以上" in doc
    assert "4−2＝2" in doc and "4＋2＝6" in doc
    assert "その時点の傾きを保ち" in doc
    assert "最終ラウンドは通常の進み方ではなく" in doc
    assert "ブレーキの目盛りより小さければ" in doc and "それ以上進まず" in doc
    assert all(x not in doc for x in ("<canvas", "<iframe", "<button", "<script"))
    f = Path(__file__).resolve().parents[1] / "assets/rules/sky-team-dawn-approach.svg"
    svg = et.parse(f).getroot()
    assert svg.attrib["viewBox"] == "0 0 960 480"
    assert f.stat().st_size < 8000
