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


def test_nimmt_large_group_and_atlas_link_to_same_static_sixth_card_example():
    from scripts.experience_links import scene_experiences
    from scripts.rules_six_nimmt import render_six_nimmt_rules
    u = lambda p: "/test/" + p
    route = '/test/guides/rules/6nimmt/#sn-sixth'
    assert route in atlas_experiences(u, site.e)
    assert route in scene_experiences("large-group", u, site.e)
    assert route not in scene_experiences("short", u, site.e)
    assert "/test/scenes/large-group/#group-size-comparison" in related_experience("6nimmt", u, site.e)
    assert TITLE["6nimmt"][-1] == "https://www.mobius-games.co.jp/Amigo/6nimmt.htm"
    g = render_six_nimmt_rules(lambda title, desc, body, path, **extra: body, u, u)
    d = g.split('id="sn-sixth"', 1)[1].split('</section>', 1)[0]
    assert d.index("相手の46が5枚目") < d.index("最初の5枚を引き取る") < d.index("48だけがA列に残る")
    assert "失点5" in d and d.count("<li>") == 3 and "<button" not in d and "<script" not in d


def test_lama_returns_to_existing_short_finder_and_atlas():
    from scripts.experience_links import scene_experiences
    from scripts.rules_lama import render_lama_rules
    u = lambda p: "/test/" + p
    link = '/test/guides/rules/lama/#lama-stop'
    assert link in atlas_experiences(u, site.e)
    assert link in scene_experiences("short", u, site.e)
    assert link not in scene_experiences("large-group", u, site.e)
    assert "/test/scenes/short/#short-time-finder" in related_experience("lama", u, site.e)
    assert TITLE["lama"][-1] == "https://www.mobius-games.co.jp/Amigo/LAMA.html"
    game = site.BY_ID["lama"]
    assert game["age"] == 8 and game["play_time_max"] == 20
    assert [n for n in range(1, 11) if site.supports_players(game, n)] == [2, 3, 4, 5, 6]
    body = render_lama_rules(lambda title, desc, body, path, **extra: body, u, u)
    diagram = body.split('id="lama-stop"', 1)[1].split('</figure>', 1)[0]
    assert "1＋4＝5失点" in diagram and "手番終了" in diagram and "さらに10失点" in diagram
    assert diagram.count("<li>") == 2 and "<button" not in diagram and "<script" not in diagram


def test_the_game_keeps_hidden_number_but_links_an_exact_conversation_example():
    from scripts.experience_links import scene_experiences
    from scripts.rules_the_game import render_the_game_rules
    u = lambda p: "/test/" + p
    route = "/test/guides/rules/the-game/#tg-signal"
    assert route in atlas_experiences(u, site.e)
    assert route in scene_experiences("cooperative", u, site.e)
    assert route not in scene_experiences("short", u, site.e)
    assert "/test/scenes/cooperative/" in related_experience("the-game", u, site.e)
    assert TITLE["the-game"][-1] == "https://www.arclight.co.jp/ag/data/TheGame2ed_WebRule_JPN.pdf"
    assert site.BY_ID["the-game"]["cooperative"]
    assert [n for n in range(1, 11) if site.supports_players(site.BY_ID["the-game"], n)] == [1, 2, 3, 4, 5]
    out = render_the_game_rules(lambda title, desc, body, path, **extra: body, u, u)
    sec = out.split('id="tg-signal"', 1)[1].split("</figure>", 1)[0]
    assert "言える：「この上り列は進めすぎないで」" in sec
    assert "言えない：「この上り列を10戻せる」" in sec
    assert "62から10戻せる札は52だけ" in sec and "それぞれの手番で2枚以上" in sec
    assert "15〜20分、説明書で15〜30分" in out
    assert "<button" not in sec and "<script" not in sec and "<canvas" not in sec


def test_patchwork_moving_on_top_has_different_next_turn_from_passing():
    from scripts.experience_links import scene_experiences
    from scripts.rules_patchwork import render_patchwork_rules
    import re
    u = lambda p: "/test/" + p
    path = '/test/guides/rules/patchwork/#pw-tempo'
    for output in (atlas_experiences(u, site.e),
                   scene_experiences("two-player", u, site.e),
                   scene_experiences("couple", u, site.e)):
        assert output.count(path) == 1
    assert path not in scene_experiences("short", u, site.e)
    h = render_patchwork_rules(lambda title, desc, body, path, **kw:body, u, u)
    d = h.split('id="pw-tempo"', 1)[1].split('</section>', 1)[0]
    assert "2から4へ。次も自分。" in d and "2から5へ。次は相手。" in d
    assert 'href="#pw-ledger"' in d and "/test/scenes/two-player/#two-player-quick-filter" in d
    assert '<i class="pw-spool pw-spool-other"></i><i class="pw-spool pw-spool-self"></i>' in d
    assert len(re.findall('class="pw-tempo-rail"',d)) == 3
    assert not re.search(r'<(button|script|canvas|input)\b', d)
