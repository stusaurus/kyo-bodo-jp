from data.catalog import GAMES
from scripts.experience_links import TITLE, SCENES
from scripts.rules_wingspan import JP, RULES, render_wingspan_rules

def test_wingspan_edition_reuses_intents_and_keeps_both_publisher_sources():
    row = next(x for x in GAMES if x["game_id"] == "wingspan")
    assert [row[k] for k in ("players_min","players_max","play_time_min","play_time_max","age")] == [1,5,40,70,10]
    assert row["specs_source"] == TITLE["wingspan"][3] == JP
    assert {key for key,v in SCENES.items() if "wingspan" in v[2]} == {"solo","long","think"}

def test_wingspan_static_chain_and_score():
    html = render_wingspan_rules(lambda a,b,c,d:c,str,str)
    timeline = html.split('<ol class="wn-flight">', 1)[1].split("</ol>", 1)[0]
    reading = [timeline.index(t) for t in ("左端の空き枠で、まず2枚引く","右の鳥へ","左の鳥へ")]
    assert reading == sorted(reading)
    assert all(t in html for t in ("四つの行動から一つ","森林・草原の鳥はこの手番の連鎖に入りません","8 → 7 → 6 → 5",JP,RULES))
    assert not any(f"<{tag}" in html for tag in ("button","input","canvas","script","iframe"))
