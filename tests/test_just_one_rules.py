from scripts import build_site as site
from scripts.rules_just_one import render_just_one_rules
from scripts.experience_links import atlas_experiences, scene_experiences

def test_2025_japanese_specific_rules_and_linked_discovery():
    p = render_just_one_rules(lambda title, desc, body, path: body, lambda x:x, lambda x:x)
    for s in ('13枚の山札','3〜4人用','イーゼルを2つ','両方消える','<del>星</del>・<del>星</del>', '月・天文台','山札が空なら、可能なときは成功の山から1枚','アークライト'):
        assert s in p
    assert not any('<'+tag in p for tag in ('button','script','iframe','canvas'))
    assert '3〜7人・20分・8歳以上' in p
    u=lambda x:'/test/'+x
    anchor='/test/guides/rules/just-one/#jo-cut'
    assert anchor in atlas_experiences(u,site.e)
    for page in ('cooperative','friends','family'):
        assert anchor in scene_experiences(page,u,site.e)
    for page in ('two-player','couple','large-group','short'):
        assert anchor not in scene_experiences(page,u,site.e)
