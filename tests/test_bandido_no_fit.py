from scripts import build_site as site
from scripts.experience_links import atlas_experiences, scene_experiences
from scripts.rules_bandido import render_bandido_rules


def test_bandido_swap_is_conditional_and_distinguishes_both_deck_edges():
    html = render_bandido_rules(site.shell, site.u, site.asset)
    for text in ("どれも場につなげられないときだけ", "温存したいときの交換ではありません",
                 "3枚とも下に戻す", "上から新しく3枚", "通常の補充は1枚",
                 "手札そのものは見せません"):
        assert text in html
    assert 'id="bd-no-fit"' in html and 'href="#example"' in html


def test_bandido_no_fit_is_reachable_from_existing_discovery_entries():
    path = site.u("guides/rules/bandido/") + "#bd-no-fit"
    for html in (atlas_experiences(site.u, site.e), scene_experiences("short", site.u, site.e),
                 scene_experiences("cooperative", site.u, site.e)):
        assert path in html
