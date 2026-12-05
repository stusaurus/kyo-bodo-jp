from scripts.rules_quarto import BOOK, FINISH, MISS, SAMPLES, common, render_quarto_rules


def test_quarto_examples_have_the_documented_common_properties():
    assert len(set(SAMPLES + (FINISH, MISS))) == 5
    assert common(SAMPLES + (FINISH,)) == ("light",)
    assert common(SAMPLES + (MISS,)) == ()


def test_quarto_guide_has_only_static_original_examples_and_holds_indexing():
    html = render_quarto_rules(lambda title, description, html, path, extra: html+extra, lambda path: "/kyo-bodo-jp/"+path, lambda path: path)
    assert 'data-qt-choice="shared"' in html
    assert 'data-qt-choice="broken"' in html
    assert 'name="robots" content="noindex, nofollow"' in html
    assert BOOK in html
    assert '受け取った相手がその場で宣言' in html
    assert '<script' not in html and '<iframe' not in html and '<button' not in html
