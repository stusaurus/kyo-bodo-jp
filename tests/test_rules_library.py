from pathlib import Path
import re

from scripts import build_site as b
from scripts.rules_library import GROUPS, PATH, VERIFIED_GUIDES

def test_rules_library_allowlist_and_routes():
    assert set(VERIFIED_GUIDES) == {
        "coyote","6nimmt","bandido","ito","lama","lost-cities","love-letter",
        "patchwork","scout","the-game","the-mind"}
    assert len(VERIFIED_GUIDES) == 11
    html = b.render_rules_library(b.shell,b.u,b.asset,b.e,b.RULES_GUIDES,b.BY_ID)
    assert re.findall(r'data-rules-slug="([^"]+)"',html) == list(VERIFIED_GUIDES)
    assert all(f'href="{b.u(b.RULES_GUIDES[gid])}"' in html for gid in VERIFIED_GUIDES)
    assert not re.search(r'data-affiliate|<canvas|<iframe|<button|/rules/sky-team/',html)
    for gid, _, _, _ in GROUPS:
        assert f'href="#lib-{gid}"' in html and f'id="lib-{gid}"' in html
    assert f'<link rel="canonical" href="{b.canon(PATH)}">' in html
    assert f'href="{b.u(PATH)}"' in b.home() and f'href="{b.u(PATH)}"' in b.games_index()

def test_library_cover_assets_are_the_existing_coyote_illustration():
    assert all((Path(__file__).resolve().parents[1]/'assets'/f'rules-coyote-editorial-{w}.webp').is_file() for w in (640,1120))
