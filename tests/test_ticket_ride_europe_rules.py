from data.catalog import GAMES
from scripts.experience_links import TITLE, SCENES
from scripts.rules_ticket_ride_europe import JP, PUBLISHER, RULES, render_ticket_ride_europe_rules


def test_ticket_europe_sources_and_existing_scene_selection():
    game = next(v for v in GAMES if v['game_id'] == 'ticket-ride-europe')
    assert [game[k] for k in ('players_min', 'players_max', 'play_time_min', 'play_time_max', 'age')] == [2, 5, 30, 60, 13]
    assert game['specs_source'] == TITLE['ticket-ride-europe'][3] == JP
    assert {key for key, row in SCENES.items() if 'ticket-ride-europe' in row[2]} == {'two-player', 'long', 'think'}


def test_ticket_europe_four_actions_special_routes_and_end():
    html = render_ticket_ride_europe_rules(lambda a,b,c,d: c, str, str)
    assert all(url in html for url in (JP, PUBLISHER, RULES))
    assert '紫・SL・白' in html and 'あと2枚' in html and 'その手番は終了' in html
    assert '長距離1枚＋ふつうのチケット3枚' in html and '少なくとも2枚' in html
    assert '2・3人では' in html and '複線は片方だけ' in html
    assert '借りる区間を変えることはできません' in html
    assert '1個につき4点' in html and '連続ルートは10点' in html and '6マスで15点、8マスで21点' in html
    assert '合図を出した人も含めて全員' in html
    assert not any(k in html for k in ('data-affiliate=', '<canvas', '<iframe'))
