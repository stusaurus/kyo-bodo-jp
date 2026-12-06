from html import escape
from scripts.rules_the_mind import render_the_mind_rules
from scripts.experience_links import atlas_experiences,scene_experiences
import re

def test_level_two_two_missed_cost_one_shared_life_with_no_restart():
    page=render_the_mind_rules(lambda title,desc,body,p,**kwargs:body, lambda p:"/"+p,None)
    section=page.split('id="mind-recover"')[1].split('</section>')[0]
    assert re.findall(r'class="mind-missed">(\d+)</b>',section)==['11','22']
    played=int(re.search(r'class="mind-on-table">(\d+)</b>',section)[1])
    assert all(n<played for n in (11,22))
    assert [n for n in (11,58,70,22,84) if n>played]==[58,70,84]
    assert "−1" in section and "配り直さず" in section and "35は場に残ります" in section
    assert "HPが0なら負け" in section and "公式カードや製品の画像ではありません" in section
    assert 'href="#mind-example"' in section

def test_existing_discovery_entries_link_directly_to_new_example():
    u=lambda p:"/"+p
    anchor='href="/guides/rules/the-mind/#mind-recover"'
    for h in (atlas_experiences(u,escape),scene_experiences("cooperative",u,escape),scene_experiences("short",u,escape)):
        assert h.count(anchor)==1
    assert anchor not in scene_experiences("large-group",u,escape)
