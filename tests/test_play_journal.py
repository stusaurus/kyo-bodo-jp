import importlib.util
from pathlib import Path
from scripts.play_journal import JOURNAL, journal_paths, render_journal, render_article

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_journal", ROOT / "scripts/build_site.py")
m = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(m)

def test_journal_is_discoverable_and_each_article_has_four_original_tips():
    assert len(set(journal_paths())) == 6
    hub = render_journal(m.shell, m.u, m.e)
    assert m.u("journal/") in m.home()
    for article in JOURNAL:
        path = "journal/" + article["slug"] + "/"
        assert m.u(path) in hub and m.u(path) in m.home()
        html = render_article(article, m.shell, m.u, m.e)
        assert html.count("<h1>") == 1
        assert html.count('class="step-card"') == 4
        assert m.canon(path) in html
        assert m.u("journal/") in html
        assert "公式ルールを変更するものではありません" in html
        assert 'data-affiliate=' not in html
        for target, label in article["links"]:
            assert m.u(target) in html

def test_editorial_art_and_related_links_are_independent_of_product_offers():
    from scripts.play_journal import journal_art
    hub = render_journal(m.shell, m.u, m.e)
    assert hub.count('class="journal-art"') == 5
    assert len({journal_art(a) for a in JOURNAL}) == 5
    for article in JOURNAL:
        html = render_article(article, m.shell, m.u, m.e)
        assert 'class="section journal-body"' in html
        assert 'role="img" aria-label=' in html
        assert html.count('class="journal-art"') == 5
        for other in JOURNAL:
            if other != article:
                assert m.u("journal/" + other["slug"] + "/") in html


def test_winter_gathering_has_practical_time_budget_and_group_links():
    article = next(a for a in JOURNAL if a["slug"] == "winter-game-gathering")
    assert article["label"] == "季節の特集"
    assert "40分" in article["sections"][0][0]
    assert all(term in article["sections"][0][1] for term in ("準備5分", "15分", "休憩5分", "25分", "余裕10分"))
    assert {path for path, _ in article["links"]} == {"scenes/large-group/", "scenes/short/", "scenes/family/"}
    assert "2セットや別作品" in article["sections"][1][1]


def test_two_dice_exact_distribution_and_static_fallback():
    from scripts.play_journal import dice_counts, dice_experiment
    counts = dice_counts()
    assert counts == (1,2,3,4,5,6,5,4,3,2,1)
    assert sum(counts) == 36
    assert counts[5] / 36 == 1/6
    html = dice_experiment()
    assert html.count('data-sum="') == 11
    assert '<th scope="row">7</th><td>6/36</td><td>16.7%</td>' in html
    assert '<th scope="row">12</th><td>1/36</td><td>2.8%</td>' in html
    assert '<noscript>' in html
    assert 'id="dice-controls" hidden' in html


def test_mechanism_atlas_has_six_distinct_original_figures():
    from scripts.play_journal import MECHANISMS, mechanism_atlas
    assert len(MECHANISMS) == 6
    assert len({x[-1] for x in MECHANISMS}) == 6
    html = mechanism_atlas(m.u, m.e)
    assert html.count('class="step-card mechanism-entry"') == 6
    assert html.count('role="img"') == 6
    assert html.count("架空の例：") == 6
    assert 'data-affiliate=' not in html
