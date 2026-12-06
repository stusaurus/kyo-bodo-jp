import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import build_site as site
from scripts.experience_links import TITLE, SCENES, ATLAS, atlas_experiences, related_experience


def test_experience_examples_use_existing_verified_paths():
    assert set(TITLE) <= set(site.RULES_GUIDES)
    assert all(site.RULES_GUIDES[k]==f"guides/rules/{k}/" for k in TITLE)
    assert all(row[-1].startswith("https://") for row in TITLE.values())
    for sid, (_, _, keys) in SCENES.items():
        assert sid in {s["scene_id"] for s in site.SCENES}
        for k in keys:
            g=site.BY_ID[k]
            if sid in ("two-player","couple"): assert site.supports_players(g, 2)
            if sid=="short": assert g["play_time_max"] <= 20
            if sid=="cooperative": assert g["cooperative"]
            if sid=="large-group": assert site.supports_players(g, 5) and site.supports_players(g, 10)


def test_experience_links_are_contextual_and_do_not_need_javascript():
    u=lambda p:"/test/"+p
    e=site.e
    a=atlas_experiences(u,e)
    for k in TITLE:
        assert f'id="experience-{k}"' in a
        assert f'href="/test/guides/rules/{k}/"' in a
        s=related_experience(k,u,e)
        assert f'href="/test/{ATLAS}#experience-{k}"' in s
        assert '<script' not in a+s and 'data-affiliate' not in a+s
    assert related_experience("skull",u,e)==""


def test_short_scene_compares_two_distinct_card_game_decisions():
    assert SCENES["short"][2][:2] == ("love-letter", "scout")
    assert "第2版" in TITLE["love-letter"][0]
    assert "オインク版" in TITLE["scout"][2]
    for sid in ("cooperative", "large-group"):
        assert not {"scout", "love-letter"} & set(SCENES[sid][2])


def test_scout_short_entry_targets_static_two_person_turn_explanation():
    from scripts.experience_links import scene_experiences
    sc = scene_experiences("short", lambda p: "/test/" + p, site.e)
    assert 'href="/test/guides/rules/scout/#sc-two"' in sc
    from scripts.rules_scout import render_scout_rules
    g = render_scout_rules(lambda title, desc, body, path, **extra: body,
                           lambda path: path, lambda path: path)
    assert g.count('id="sc-two"') == 1 and 'チップは残り2枚' in g
    assert "まだあなたの番。" in g and '<button' not in g


def test_short_scene_love_letter_links_to_full_last_turn_not_an_instant_stop():
    from scripts.experience_links import scene_experiences
    from scripts.rules_love_letter import render_love_letter_rules
    import re
    link = '/test/guides/rules/love-letter/#ll-last-draw'
    html = scene_experiences("short", lambda p: "/test/" + p, site.e)
    assert html.count(f'href="{link}"') == 1
    assert '山札が空になったあと、最後の一手を見る' in html
    guide = render_love_letter_rules(lambda title, desc, body, path, **extra: body,
                                    lambda path: path, lambda path: path)
    assert guide.count('id="ll-last-draw"') == 1
    diagram = re.search(r'<figure class="ll-last".*?</figure>', guide, re.S)[0]
    assert diagram.index("最後の1枚を引く") < diagram.index("1枚を出す") < diagram.index("手番の後に手札を比べる")
    assert "残りが1人になったら、比較せず" in diagram
    assert diagram.count('aria-hidden="true"') == 3
    assert not re.search(r'<(button|input|canvas|script)\b', diagram)
