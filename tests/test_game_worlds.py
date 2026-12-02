"""Per-title authored worlds are isolated and do not change catalog or purchase semantics."""
from scripts import build_site as m
from scripts.game_worlds import WORLDS, world_parts

def test_worlds_are_distinct_and_nonplayable():
    assert set(WORLDS) == {"lost-cities", "patchwork", "bandido"}
    assert len({w["art"] for w in WORLDS.values()}) == len(WORLDS)
    for g in m.GAMES:
        page = m.game_page(g)
        gid = g["game_id"]
        assert "expedition-trial" not in page
        assert ('world-'+gid+'"' in page) == (gid in WORLDS)
        if gid not in WORLDS:
            assert 'world-artwork' not in page
            continue
        assert page.count('class="world-artwork"') == 1
        assert page.count('class="world-step-art"') == len(g["how_to_play"])
        assert 'きょうボドの独自イメージ' in page
        assert '正式な遊び方は製品の説明書' in page
        assert all(m.e(step) in page for step in g["how_to_play"])
        assert 'data-source="game_detail_hero"' in page
        assert 'data-source="game_detail"' in page
        assert '<link rel="canonical" href="'+m.canon("games/"+gid+"/")+'"' in page
        assert len(WORLDS[gid]["art"].encode()) < 24000
