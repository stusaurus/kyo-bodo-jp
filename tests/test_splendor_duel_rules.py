from scripts import build_site as site
from scripts.rules_splendor_duel import PATH, render_splendor_duel_rules
from scripts.experience_links import atlas_experiences, scene_experiences

def test_base_duel_primary_rules_and_legal_example():
    p=render_splendor_duel_rules(lambda title,desc,body,path: body,lambda x:x,lambda x:x)
    for s in ('2人専用・約30分・10歳以上','金を飛び越せません','赤・真珠・緑','20点','王冠10個','同色10点','3個目、6個目','金がない','スペイン語PDF','偽造者'):
        assert s in p
    assert p.count('class="sd-route"')==3 and p.count('class="sd-block"')==2
    assert not any('<'+tag in p for tag in ('button','script','iframe','canvas'))
    u=lambda x:'/test/'+x
    link=u(PATH)+'#sd-line'
    assert link in atlas_experiences(u,site.e)
    for k in ('two-player','couple'):
        assert link in scene_experiences(k,u,site.e)
    for k in ('short','large-group','cooperative','friends','family'):
        assert link not in scene_experiences(k,u,site.e)
