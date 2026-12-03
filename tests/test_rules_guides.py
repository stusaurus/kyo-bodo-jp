"""Standalone illustrated instructions belong beside, not instead of, product pages."""
import re
from pathlib import Path

from scripts import build_site as site

EXPECTED = {
    "lost-cities": ("example", "expedition-plate", "6を先に出す"),
    "patchwork": ("pw-example", "pw-sampler", "残り9個"),
    "bandido": ("example", "bd-cutaway", "カードの境目で道を確認"),
}

def test_three_distinct_static_guides_have_correct_crosslinks():
    assert set(site.RULES_GUIDES) == set(EXPECTED) == set(site.RULES_RENDERERS)
    for game, (anchor, illustration, detail) in EXPECTED.items():
        path = site.RULES_GUIDES[game]
        html = site.RULES_RENDERERS[game](site.shell, site.u, site.asset)
        assert f'id="{anchor}"' in html and f'href="#{anchor}"' in html
        assert f'class="{illustration}"' in html and detail in html
        assert site.canon(path) in html
        assert site.u(f"games/{game}/") in html
        assert 'data-affiliate=' not in html
        assert len(re.findall(r"<h1(?:\s[^>]*)?>", html)) == 1
        assert f'href="{site.u(path)}"' in site.game_page(site.BY_ID[game])

def test_detailed_rules_status_covers_entire_catalog_without_outrunning_release():
    p = Path(__file__).resolve().parents[1] / "docs" / "rules-guides" / "status.tsv"
    _, *rows = p.read_text().splitlines()
    entries = {line.split("\t")[0] for line in rows}
    assert len(rows) == len(entries) == 100
    assert entries == set(site.BY_ID)
