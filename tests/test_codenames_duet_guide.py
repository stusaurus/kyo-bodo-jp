from scripts.rules_codenames_duet import PATH, render_codenames_duet_rules
from scripts.experience_links import SCENES
from scripts import build_site as b

def test_duet_is_assessed_from_clue_giver_side_and_is_two_or_more():
    h = render_codenames_duet_rules(b.shell, b.u, b.asset)
    assert b.RULES_GUIDES["codenames-duet"] == PATH
    for scene in ("two-player", "short", "cooperative"):
        assert "codenames-duet" in SCENES[scene][2]
    for t in ("2人から・約15分・11歳以上", "自分の面だけ", "Aの面では暗殺者", "Bの面では味方", "18語ではなく15語", "時計ではなく", "時間トークン9枚"):
        assert t in h
    assert not any(s in h for s in ("<canvas", "<iframe", "<button"))
