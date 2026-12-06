"""Standalone illustrated instructions belong beside, not instead of, product pages."""
import re
from pathlib import Path

from scripts import build_site as site

EXPECTED = {
    "lost-cities": ("example", "expedition-plate", "6を先に出す"),
    "patchwork": ("pw-example", "pw-sampler", "残り9個"),
    "bandido": ("example", "bd-cutaway", "カードの境目で道を確認"),
    "scout": ("sc-example", "sc-stage-art", "4・5・6をそろえる"),
    "love-letter": ("example", "ll-cover", "今当てるか。先に確かめるか。"),
    "nine-tiles": ("nt-example", "nt-mast-art", "同じ葉でも、どちらを使う？"),
}

def test_distinct_static_guides_have_correct_crosslinks():
    assert set(site.RULES_GUIDES) == set(EXPECTED) == set(site.RULES_RENDERERS)
    for game, (anchor, illustration, detail) in EXPECTED.items():
        path = site.RULES_GUIDES[game]
        html = site.RULES_RENDERERS[game](site.shell, site.u, site.asset)
        assert f'id="{anchor}"' in html and f'href="#{anchor}"' in html
        assert f'class="{illustration}"' in html and detail in html
        assert site.canon(path) in html
        assert site.u(f"games/{game}/") in html
        assert 'data-affiliate=' not in html
        article = re.search(r"<article\b.*?</article>", html, re.S).group()
        assert not re.search(r"<(?:button|img|canvas|iframe|script)\b", article)
        assert len(re.findall(r"<h1(?:\s[^>]*)?>", html)) == 1
        assert f'href="{site.u(path)}"' in site.game_page(site.BY_ID[game])

def test_detailed_rules_status_covers_entire_catalog_without_outrunning_release():
    p = Path(__file__).resolve().parents[1] / "docs" / "rules-guides" / "status.tsv"
    _, *rows = p.read_text().splitlines()
    entries = {line.split("\t")[0] for line in rows}
    assert len(rows) == len(entries) == 100
    assert entries == set(site.BY_ID)


def test_wave_two_titles_have_verifiable_rule_examples():
    scout = site.RULES_RENDERERS["scout"](site.shell, site.u, site.asset)
    for phrase in ("全部まとめて180度", "左端か右端", "4と6の間", "6・7の2枚",
                   "まだ自分の番", "残り22枚", "oinkgames.com/ja/games/analog/scout"):
        assert phrase in scout
    letter = site.RULES_RENDERERS["love-letter"](site.shell, site.u, site.asset)
    for phrase in ("日本語第2版", "基本カード", "16枚", "兵士", "道化", "arclightgames.jp"):
        assert phrase in letter

    tiles = site.RULES_RENDERERS["nine-tiles"](site.shell, site.u, site.asset)
    for phrase in ("7／9か所一致", "9／9か所一致", "模様の数も、置く場所も", "模様は同じ、位置が逆", "同梱の説明書", "oinkgames.com"):
        assert phrase in tiles



def test_nine_tiles_completion_contrast_checks_positions_not_just_counts():
    from scripts.rules_nine_tiles import CHECK_MARKS, CHECK_SWAP, GOAL
    tiles = site.RULES_RENDERERS["nine-tiles"](site.shell, site.u, site.asset)
    assert sorted(GOAL) == sorted(CHECK_SWAP)
    assert [i for i, (a, b) in enumerate(zip(GOAL, CHECK_SWAP)) if a != b] == sorted(CHECK_MARKS)
    assert '表向き4枚' not in tiles and '裏向き2枚' not in tiles
    assert 'bodoge-inst.com' not in tiles
    assert 'メーカーの製品仕様' in tiles
