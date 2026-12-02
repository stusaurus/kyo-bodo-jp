"""End-to-end facts for the youngest-child × party size × time comparison."""
import json
import re
from html.parser import HTMLParser

from scripts import build_site as m


class ChildRows(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []

    def handle_starttag(self, tag, attrs):
        if tag != "li":
            return
        values = dict(attrs)
        if "data-child-game" in values:
            self.rows.append(values)


def eligible():
    # The scene is intentionally bounded to 6–12 year-old age controls and
    # actual compatibility with at least one supported group size 2–6.
    return [
        g for g in m.GAMES if g["age"] <= 12
        and any(m.supports_players(g, n) for n in range(2, 7))
    ]


def test_age_filter_uses_all_real_catalog_entries_and_only_valid_metadata():
    html = m.children_age_filter()
    parser = ChildRows()
    parser.feed(html)
    expected = eligible()
    assert len(expected) > 12  # Different from the 12-card editorial shortlist.
    assert len(parser.rows) == len(expected)
    assert [r["data-child-game"] for r in parser.rows] == [g["game_id"] for g in expected]
    for row, g in zip(parser.rows, expected):
        assert int(row["data-child-age"]) == g["age"]
        assert int(row["data-child-minutes"]) == g["play_time_max"]
        assert int(row["data-child-beginner"]) == int(g["difficulty"] <= 2 and g["beginner"] >= 4)
        assert int(row["data-child-cooperative"]) == int(g["cooperative"])
        supported = [int(n) for n in row["data-child-players"].split()]
        assert supported == [n for n in range(2, 7) if m.supports_players(g, n)]
        assert f'href="{m.u("games/" + g["game_id"] + "/")}"' in html
        assert f'data-game-id="{g["game_id"]}"' in html
        assert f'data-source="children_age_filter"' in html


def test_fallback_is_6_years_2_people_20_minutes_and_does_not_claim_ranking():
    html = m.children_age_filter()
    parser = ChildRows()
    parser.feed(html)
    default_ids = {
        g["game_id"] for g in eligible()
        if g["age"] <= 6 and m.supports_players(g, 2) and g["play_time_max"] <= 20
    }
    displayed_ids = {r["data-child-game"] for r in parser.rows if "hidden" not in r}
    assert default_ids and displayed_ids == default_ids
    assert f'id="children-choice-count">{len(default_ids)}本' in html
    assert 'id="children-choice-form"' in html
    assert 'id="children-choice-empty" hidden' in html
    assert '<noscript>' in html and "全作品から探す" in html
    assert "人気順や実際に遊んだ評価ではありません" in html
    assert "学年・理解度" in html and "ルール説明・準備" in html
    assert 'data-track="game_detail_click"' in html
    assert '<option value="6" selected>' in html
    assert '<option value="2" selected>' in html
    assert '<option value="20" selected>' in html


def test_all_age_counts_are_consistent_with_source_catalog():
    expected_counts = {
        age: sum(1 for g in eligible() if g["age"] <= age)
        for age in range(6, 13)
    }
    # Minimum known coverage from the 83-game baseline; expansions are allowed.
    assert expected_counts[6] >= 14
    assert expected_counts[8] >= 47
    assert expected_counts[6] < expected_counts[8] <= expected_counts[10] <= expected_counts[12]



def test_nine_year_age_option_is_available_without_assuming_grade_or_reviews():
    html = m.children_age_filter()
    options = re.findall(r'<option value="(\d+)"(?: selected)?>\d+歳</option>', html)
    assert options == [str(n) for n in range(6, 13)]
    assert html.count('<option value="9">9歳</option>') == 1
    age9 = [g for g in eligible() if g["age"] == 9]
    assert [g["game_id"] for g in age9] == ["scout", "insider-game", "eggsposed"]
    for g in age9:
        assert f'href="{m.u("games/" + g["game_id"] + "/")}"' in html
        assert g["title"] in html
    # A four-player 20-minute selection at nine includes the newly eligible
    # games that an eight-year-old's age selection correctly excludes.
    def selected(age):
        return [g["game_id"] for g in eligible()
                if g["age"] <= age
                and m.supports_players(g, 4)
                and g["play_time_max"] <= 20]
    assert set(selected(9)) - set(selected(8)) == {"scout", "insider-game", "eggsposed"}
    assert "小学校の学年や9歳の子に必ず合うという保証ではありません" in html
    assert "最年少の子どもの年齢を6〜12歳の1歳刻み" in html

def test_only_children_scene_changes_and_schema_remains_true():
    child = next(s for s in m.SCENES if s["scene_id"] == "children")
    html = m.scene_page(child)
    assert html.count('id="children-age-compare"') == 1
    assert f'href="#children-age-compare">掲載{len(eligible())}作品を年齢・人数・時間で絞り込む' in html
    assert 'id="children-experience" name="experience"' in html
    assert "初心者向け（編集評価）" in html
    assert "難しさ5段階中2以下、初心者向け評価4以上" in html
    assert "6〜12歳の子どもの年齢・人数・時間から候補を絞る" in html
    assert "6〜12歳・人数・時間で比較" in html
    assert "assets/children-filter.js" in html
    assert '<link rel="canonical" href="' + m.canon("scenes/children/") + '"' in html
    # Initial ItemList remains the published 12 representatives, not an invented ranking.
    ranked = m.scene_representatives(child)
    assert len(ranked) == 12
    schema = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html).group(1))
    assert len(schema["itemListElement"]) == len(ranked)
    assert [x["name"] for x in schema["itemListElement"]] == [g["title"] for g in ranked]
    for sid in ("two-player", "solo", "family", "short"):
        other = m.scene_page(next(s for s in m.SCENES if s["scene_id"] == sid))
        assert 'id="children-age-compare"' not in other
        assert "children-filter.js" not in other

def test_nine_year_quick_filter_uses_existing_controls_without_child_age_telemetry():
    from pathlib import Path
    html = m.children_age_filter()
    js = Path("assets/children-filter.js").read_text(encoding="utf-8")
    assert html.count('id="children-nine-quick" hidden') == 1
    assert "9歳・2人・30分以内の候補を表示" in html
    assert "nineQuick.hidden=false" in js
    for assignment in ("ages.value='9'", "players.value='2'", "times.value='30'"):
        assert assignment in js
    assert "track('nine_year_quick',render())" in js
    assert "child_age:" not in js and "age:ages.value" not in js
    matching = [g for g in eligible() if g["age"] <= 9
                and m.supports_players(g, 2) and g["play_time_max"] <= 30]
    assert matching
    assert 'id="children-choice-reset"' in html
    assert "ages.value='6'" in js and "players.value='2'" in js


def test_four_player_family_comparison_uses_exact_catalog_constraints():
    html = m.family_four_player_choices()
    expected = [g for g in m.GAMES if m.supports_players(g, 4)
                and g["play_time_max"] <= 30 and g["age"] <= 12]
    actual = re.findall(r'data-family-game="([^"]+)"', html)
    assert expected
    assert len(actual) == len(set(actual)) == len(expected)
    assert set(actual) == {g["game_id"] for g in expected}
    assert "gobblet-gobblers" not in actual
    for low, high in ((0, 5), (6, 7), (8, 9), (10, 12)):
        group = [g["game_id"] for g in expected if low <= g["age"] <= high]
        if group:
            assert any(re.findall(r'data-family-game="([^"]+)"', block) == group
                       for block in html.split("</details>"))
    for g in expected:
        assert f'href="{m.u("games/" + g["game_id"] + "/")}"' in html
        assert f'対象{g["age"]}歳〜' in html
    assert 'data-source="family_four_player"' in html
    assert "人気順・実遊評価ではありません" in html
    assert "<details open>" in html
    for scene in m.SCENES:
        page = m.scene_page(scene)
        assert ('id="family-four-player"' in page) == (scene["scene_id"] == "family")
        if scene["scene_id"] == "family":
            assert 'href="#family-four-player"' in page
            assert 'id="children-age-compare"' not in page


def test_group_size_comparison_exact_membership_and_scene_isolation():
    html = m.group_size_choices()
    for n in (4, 5, 6, 7, 8):
        panel = re.search(rf'<details id="group-size-{n}" data-group-size="{n}">(.*?)</details>', html, re.S)
        assert panel
        ids = re.findall(r'data-group-game="([^"]+)"', panel[1])
        expected = [g["game_id"] for g in m.GAMES if m.supports_players(g, n)]
        assert ids == expected and len(ids) == len(set(ids))
        assert f'{n}人で遊べる作品（{len(expected)}本）' in panel[1]
        assert "gobblet-gobblers" not in ids
        if n == 8:
            assert "just-one" not in ids
        for gid in ids:
            assert f'href="{m.u("games/" + gid + "/")}"' in panel[1]
    for scene in m.SCENES:
        page = m.scene_page(scene)
        assert ('id="group-size-comparison"' in page) == (scene["scene_id"] == "large-group")
        if scene["scene_id"] == "large-group":
            assert 'href="#group-size-comparison"' in page
            assert '4・5・6・7・8人で比較' in page
    assert "人気順や実遊評価ではありません" in html


def test_children_search_answer_counts_all_seven_ages_and_uses_varied_examples():
    html = m.children_search_answer()
    used = set()
    for age in range(6, 13):
        row = re.search(rf'<li data-example-age="{age}">(.*?)</li>', html, re.S)
        assert row
        candidates = [g for g in eligible() if g["age"] <= age
                      and m.supports_players(g, 3) and g["play_time_max"] <= 30]
        if not candidates:
            assert "0本" in row[1]
            continue
        assert f"条件に合う掲載作品 {len(candidates)}本" in row[1]
        gid = re.search(r'data-game-id="([^"]+)"', row[1])[1]
        unused = [g for g in candidates if g["game_id"] not in used]
        expected = max(unused or candidates, key=lambda g: g["age"])
        assert gid == expected["game_id"]
        assert f'対象{expected["age"]}歳〜' in row[1]
        assert f'href="{m.u("games/" + gid + "/")}"' in row[1]
        used.add(gid)
        if age == 9:
            assert expected["age"] == 9
    assert len(used) >= 5
    assert "人気順や実際に遊んだ評価ではありません" in html


def test_age_examples_offer_exact_filter_shortcuts_and_keep_static_links():
    from pathlib import Path
    html = m.children_search_answer()
    for age in range(6, 13):
        candidates = [g for g in eligible() if g["age"] <= age and m.supports_players(g, 3)
                      and g["play_time_max"] <= 30]
        if candidates:
            assert f'data-child-example-age="{age}" aria-controls="children-age-compare" hidden>{age}歳の{len(candidates)}本を比較' in html
    js = Path("assets/children-filter.js").read_text(encoding="utf-8")
    assert "track('age_example_quick',render())" in js
    assert "最年少の子どもの年齢が掲載対象年齢以上" in m.children_age_filter()


def test_family_exact_age_filter_metadata_and_static_fallback():
    html = m.family_four_player_choices()
    expected = [g for g in m.GAMES if m.supports_players(g, 4) and g["play_time_max"] <= 30 and g["age"] <= 12]
    assert dict(re.findall(r'data-family-game="([^"]+)" data-family-age="(\d+)"', html)) == {g["game_id"]: str(g["age"]) for g in expected}
    assert 'id="family-age-form" hidden' in html
    for age in range(4, 13):
        assert f'<option value="{age}">{age}歳</option>' in html
    assert "family-age-filter.js" in html
    assert "4歳未満はこの絞り込みの対象外" in html


def test_context_links_connect_home_children_and_family_to_existing_comparison():
    family_target = m.u("scenes/family/") + "#family-four-player"
    children_target = m.u("scenes/children/") + "#children-age-compare"
    home = m.home()
    child = m.scene_page(next(x for x in m.SCENES if x["scene_id"] == "children"))
    family = m.scene_page(next(x for x in m.SCENES if x["scene_id"] == "family"))
    assert f'href="{family_target}"' in home and f'href="{children_target}"' in home
    assert f'href="{family_target}"' in child and "4〜5歳のきょうだい" in child
    assert f'href="{children_target}"' in family
    assert 'id="family-four-player"' in family and 'id="children-age-compare"' in child
    for scene in m.SCENES:
        if scene["scene_id"] not in ("children", "family"):
            assert f'href="{family_target}"' not in m.scene_page(scene)


def test_children_cooperative_control_is_opt_in_and_static_default_unchanged():
    html = m.children_age_filter()
    assert 'id="children-style" name="play_style"' in html
    assert '<option value="cooperative">協力型のみ</option>' in html
    assert '協力型は掲載カタログの分類' in html
    assert '難しさ・遊び方指定なし' in html
    parser = ChildRows()
    parser.feed(html)
    assert {r["data-child-game"] for r in parser.rows if r["data-child-cooperative"] == "1"} == {g["game_id"] for g in eligible() if g["cooperative"]}
