from pathlib import Path
from xml.etree import ElementTree
from scripts.rules_hanabi import PATH,JP,JP_SPEC,RULES,render_hanabi_rules

def test_hanabi_scope_and_example():
    s=render_hanabi_rules(lambda *a:a[2],lambda x:x,lambda x:x)
    assert PATH=="guides/rules/hanabi/"
    for fragment in (JP,JP_SPEC,RULES,'2〜5人・約30分','両方指します','赤ではない','青が8個全部残っている','ミスが3回','最後の札を引いた人も含め','国内公式の製品ページと第二版資料で異なる'):
        assert fragment in s
    assert s.count('class="hn-hit"')==4
    assert not any(f'<{tag}' in s for tag in ['canvas','button','iframe','script','input'])
    p=Path(__file__).resolve().parents[1]/'assets/rules/hanabi-midnight-river.svg'
    x=ElementTree.parse(p).getroot()
    assert x.attrib['viewBox']=='0 0 1000 520' and p.stat().st_size<38000
