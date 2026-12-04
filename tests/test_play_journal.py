import importlib.util
from pathlib import Path
from scripts.play_journal import JOURNAL, journal_paths, render_journal, render_article

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_journal", ROOT / "scripts/build_site.py")
m = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(m)

def test_journal_is_discoverable_and_each_article_has_four_original_tips():
    assert len(set(journal_paths())) == 4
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
    assert hub.count('class="journal-art"') == 3
    assert len({journal_art(a) for a in JOURNAL}) == 3
    for article in JOURNAL:
        html = render_article(article, m.shell, m.u, m.e)
        assert 'class="section journal-body"' in html
        assert 'role="img" aria-label=' in html
        assert html.count('class="journal-art"') == 3
        for other in JOURNAL:
            if other != article:
                assert m.u("journal/" + other["slug"] + "/") in html

def test_generated_sitemap_includes_journal_and_rules_library_but_not_proof(tmp_path, monkeypatch):
    from xml.etree import ElementTree
    monkeypatch.delenv("KYO_EDITORIAL_SKYTEAM_PREVIEW", raising=False)
    monkeypatch.delenv("KYO_EDITORIAL_CATAN_PREVIEW", raising=False)
    monkeypatch.delenv("KYO_EDITORIAL_SPLENDOR_PREVIEW", raising=False)
    monkeypatch.delenv("KYO_EDITORIAL_CARCASSONNE_PREVIEW", raising=False)
    fresh = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(fresh)
    monkeypatch.setattr(fresh, "SITE", tmp_path)
    fresh.main()
    xml = ElementTree.parse(tmp_path / "sitemap.xml")
    urls = {i.text for i in xml.findall(".//{*}loc")}
    for path in [*journal_paths(), m.RULES_LIBRARY_PATH]:
        assert m.canon(path) in urls
        assert (tmp_path / path / "index.html").is_file()
    for preview in (m.SKY_TEAM_PROOF_PATH, m.CATAN_PROOF_PATH, m.SPLENDOR_PROOF_PATH):
        assert m.canon(preview) not in urls
        assert not (tmp_path / preview / "index.html").exists()

def test_winter_gathering_has_practical_time_budget_and_group_links():
    article = next(a for a in JOURNAL if a["slug"] == "winter-game-gathering")
    assert article["label"] == "季節の特集"
    assert "40分" in article["sections"][0][0]
    assert all(term in article["sections"][0][1] for term in ("準備5分", "15分", "休憩5分", "25分", "余裕10分"))
    assert {path for path, _ in article["links"]} == {"scenes/large-group/", "scenes/short/", "scenes/family/"}
    assert "2セットや別作品" in article["sections"][1][1]
