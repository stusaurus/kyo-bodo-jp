from html import escape
from scripts.experience_links import atlas_experiences, scene_experiences
from scripts.rules_coyote import render_coyote_rules

def test_coyote_fox_reference_keeps_only_one_highest_removed():
    u = lambda p: "/kyo-bodo-jp/" + p
    content = render_coyote_rules(lambda title, desc, body, path, **kw: body, u, None)
    assert content.count('id="cy-fox"') == 1
    assert "もう一方の5は残り、<strong>合計は7</strong>" in content
    assert 'href="#cy-example"' in content
    assert 'href="' + u("games/coyote/") + '"' in content
    for html in (atlas_experiences(u, escape), scene_experiences("large-group", u, escape)):
        assert html.count('href="' + u("guides/rules/coyote/#cy-fox") + '"') == 1
    assert "coyote/#cy-fox" not in scene_experiences("short", u, escape)
