from scripts import build_site as site
from scripts.experience_links import atlas_experiences, scene_experiences
from scripts.rules_gobblet import board, render_gobblet_rules


def test_cutaway_uses_a_legal_japanese_edition_sequence_without_a_rescue():
    # Orange S(left), blue S(center), orange M(right), blue L(left),
    # orange L(center), blue L(right). The next player is orange.
    grid = [[], [], []]
    for index, color, size in [(0,"O",1),(1,"B",1),(2,"O",2),
                               (0,"B",3),(1,"O",3),(2,"B",3)]:
        assert not grid[index] or grid[index][-1][1] < size
        grid[index].append((color,size))
    assert [g[-1][0] for g in grid] == ['B','O','B']
    orange = grid[1].pop()
    assert [g[-1][0] for g in grid] == ['B','B','B']
    assert all(g[-1][1] >= orange[1] for g in (grid[0],grid[2]))
    assert board(False).count("gg-big") == 3
    assert board(True).count("gg-row") == 3
    page = render_gobblet_rules(lambda title, desc, body, path: body, lambda p:p, lambda p:p)
    assert "この一手は青の勝ち" in page and "2人・約5分・5歳以上" in page
    assert all("<"+tag not in page for tag in ("canvas","button","input","script"))


def test_rules_guide_connects_only_to_existing_exact_experiences():
    u = lambda p: "/test/"+p
    marker = '/test/guides/rules/gobblet-gobblers/#gg-lift'
    assert marker in atlas_experiences(u, site.e)
    for group in ("two-player", "short", "family"):
        assert marker in scene_experiences(group, u, site.e)
    for group in ("cooperative", "large-group", "first-meeting"):
        assert marker not in scene_experiences(group, u, site.e)
