from pathlib import Path
from xml.etree import ElementTree
from scripts.rules_jaipur import PATH,render_jaipur_rules,JP,RULES
def test_original_reader_distinguishes_market_and_sale_without_trial():
    render=render_jaipur_rules(lambda *a:a[2],lambda x:x,lambda x:x)
    assert all(s in render for s in ('2人専用・約30分・12歳以上','片方だけ','手番終了時に7枚','市場のラクダ全部','最低2枚','同数ならどちらも','最低2枚','「優秀の証」を先に2枚',JP,RULES))
    assert PATH in 'guides/rules/jaipur/'
    for forbidden in ('<button','<script','<canvas','<input','<iframe'):
        assert forbidden not in render
    root=ElementTree.parse(Path(__file__).resolve().parents[1]/'assets/rules/jaipur-indigo-bazaar.svg').getroot()
    assert root.attrib['viewBox']=='0 0 960 480'
    assert all(e.tag.split('}')[-1] not in {'image','script','foreignObject'} for e in root.iter())
