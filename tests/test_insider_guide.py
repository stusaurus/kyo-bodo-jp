from scripts.rules_insider import PATH, JP, LINES, render_insider_rules
from scripts.experience_links import SCENES, TITLE
from data.catalog import GAMES, COOPERATIVE_IDS
def test_narrative_and_fact_scope():
    row=next(g for g in GAMES if g["game_id"]=="insider-game")
    assert [row[x] for x in ("players_min","players_max","play_time_min","play_time_max","age")]==[4,8,15,15,9]
    assert row["specs_source"]==JP and TITLE["insider-game"][3]==JP
    assert "insider-game" not in COOPERATIVE_IDS
    assert {k for k,v in SCENES.items() if "insider-game" in v[2]}=={'friends','first-meeting','short'}
    assert LINES[-1][:3]==("C","靴べらですか？","正解")
    assert [x[0] for x in LINES].count("B")==2
def test_article_is_static_and_self_contained():
    s=render_insider_rules(lambda t,d,b,p:(p,b),lambda p:p,lambda p:p)
    assert s[0]==PATH and "時間内に当てられないと、インサイダーも含め全員の負け" in s[1]
    assert "質問が鋭いというだけで、正体は決まりません" in s[1]
    assert "実物" not in s[1] and "商品やカードの図ではありません" in s[1]
    assert all(t not in s[1] for t in ("<button","<input","<iframe","<script","<canvas"))
