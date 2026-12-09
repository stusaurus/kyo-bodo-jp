from scripts import build_site as site, experience_links as links
from scripts.rules_cascadia import JP, RULES, watershed


def test_cascadia_two_way_puzzle_and_existing_discovery():
    h = site.RULES_RENDERERS["cascadia"](site.shell, site.u, site.asset)
    assert all(x in h for x in [
        "1〜4人 / 30〜45分", "2人43枚、3人63枚、4人83枚",
        "今回のタイルでなくても", "対応する動物を置くともらえます",
        "20手ずつ", "自然トークンが多い人", JP, RULES,
    ])
    assert "辺でつながる森3枚と、離れた森1枚" in watershed()
    assert {s for s, (_, _, games) in links.SCENES.items() if "cascadia" in games} == {"two-player", "couple"}
