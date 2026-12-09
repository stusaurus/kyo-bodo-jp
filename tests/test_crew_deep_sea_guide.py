from pathlib import Path
import xml.etree.ElementTree as ET

from data.catalog import GAMES
from scripts import build_site as site, experience_links as routes, rules_crew_deep_sea as guide


def test_diverting_a_higher_green_card_changes_recipient_of_the_whole_trick():
    assert guide.illustrative_winner(guide.DIVE) == 'B'
    assert guide.illustrative_winner(guide.DIVERT) == 'C'
    assert {a[:2] for a in guide.DIVE} == {a[:2] for a in guide.DIVERT}
    assert guide.illustrative_winner(guide.DIVE[:3] + (("D", "潜水艦", 1),)) == 'D'
    assert guide.SONAR[1][1:] == ('中央', 'その色はこの一枚だけ')


def test_japan_edition_is_not_a_two_player_only_title_and_uses_current_publisher_url():
    g = next(x for x in GAMES if x["game_id"] == "the-crew-deep-sea")
    assert (g['players_min'], g['players_max'], g['play_time_max'], g['age']) == (2, 5, 20, 10)
    assert g["cooperative"] and g["specs_source"] == guide.JP
    html = guide.render_crew_deep_sea_rules(site.shell, site.u, site.asset)
    for phrase in ("通常の3〜5人", "2人は特別ルール", "4543471003461", "潜水艦は切り札", "潜水艦で通信したりはできません", "#page=21"):
        assert phrase in html
    assert {x for x, (_, _, keys) in routes.SCENES.items() if g['game_id'] in keys} == {"cooperative", "friends", "short"}
    assert guide.PATH == site.RULES_PATHS[g["game_id"]] if hasattr(site, "RULES_PATHS") else guide.PATH in html


def test_original_svg_never_embeds_a_product_or_a_script():
    p = Path(__file__).resolve().parents[1] / 'assets/rules/crew-deep-sea-pressure-station.svg'
    root = ET.fromstring(p.read_bytes())
    assert root.attrib['viewBox'] == '0 0 1000 550'
    assert all(not (x.tag.endswith(('{script}', '}image', '}foreignObject', '}text'))) for x in root.iter())
    assert p.stat().st_size < 17500
