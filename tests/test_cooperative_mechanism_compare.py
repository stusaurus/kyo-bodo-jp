from html import escape
from scripts.experience_links import cooperative_table_compare, scene_experiences
from scripts.play_journal import mechanism_atlas


def url(v):
    return "/kyo-bodo-jp/" + v


def test_compare_keeps_exact_existing_title_specific_routes_and_accessible_copy():
    html = cooperative_table_compare(url, escape)
    assert html.count('class="coop-compare-card') == 2
    assert '/guides/rules/the-mind/#mind-play' in html
    assert '/guides/rules/the-game/#tg-signal' in html
    assert '/guides/two-player-cooperative/' in html
    assert '数字や合図で相談せず' in html
    assert 'どの列を進めすぎないかは相談できます' in html
    assert '<button' not in html and '<script' not in html
    assert html.count('aria-hidden="true"') == 2


def test_existing_atlas_and_cooperative_scene_anchor_the_comparison_only():
    html = mechanism_atlas(url, escape)
    assert html.count('class="step-card mechanism-entry"') == 6
    assert html.count('id="compare-cooperation"') == 1 and 'href="#compare-cooperation"' in html
    assert 'journal/game-mechanisms/#compare-cooperation' in scene_experiences("cooperative", url, escape)
    for other in ("short", "two-player", "couple", "large-group"):
        assert '#compare-cooperation' not in scene_experiences(other, url, escape)
