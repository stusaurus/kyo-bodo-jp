"""Standalone illustrated instructions belong beside, not instead of, product pages."""
import re
from pathlib import Path

from scripts import build_site as site

EXPECTED = {
    "zogen": ("zg-diff", "zg-micro-art", "入れ替えは、数が同じでも2つの変化"),
    "zombie-kidz": ("zk-meet", "zk-gate-art", "二人が同じ校庭に着いて、初めて施錠できる"),
    "challengers": ("ch-tie", "ch-arena", "守りが5。攻めの2＋3でも旗を取れる"),
    "pandemic": ("pd-chain", "pd-oproom", "同じ色の4個目は置かない。隣へ広がる"),
    "cat-in-the-box": ("cbx-trick", "cbx-art", "青の5はすでに出た。黄の5なら出せる"),
    "mandala": ("md-six", "md-sand-art", "紫2枚 × 4点 ＝ 8点"),
    "bomb-busters": ("bb-match", "bb-hero-art", "自分の5は伏せたまま。"),
    "nmbr9": ("nm-support", "nm-hero-art", "下のA・Bの両方に乗り"),
    "qwirkle": ("qw-junction", "qw-hero-art", "横と縦の6点"),
    "wavelength": ("wl-example", "wl-street-image", "的の中心が右か左か"),
    "harmonies": ("ha-height", "ha-riparian-art", "高さ2の樹木なら、茶1枚の上に緑1枚。"),
    "mysterium-park": ("mp-clue", "mp-lantern-art", "ランタンと水たまり。どちらを手がかりに読む？"),
    "sagrada": ("sg-neighbor", "sg-glazier-art", "青の2と黄の4。両方の隣に置けるのは？"),
    "ticket-ride-europe": ("te-tunnel", "te-night-rail", "紫3枚で始めたトンネル。追加は2枚。"),
    "wingspan": ("wn-chain", "wn-marsh-art", "カードを引いたら、湿地の右の鳥から戻る"),
    "catan": ("ct-market", "ct-coast", "同じ「8」で、二人に木材。道が分かれるのはそのあと"),
    "insider-game": ("in-replay", "in-roundtable", "答えに近づいた質問が、次の手がかり"),
    "the-crew-deep-sea": ("cd-pass", "cd-cover", "勝てるときに、勝たない"),
    "geistesblitz": ("gb-eliminate", "gb-cover", "取るのは赤いいす。"),
    "dobble": ("do-match", "do-observatory", "大きさは違っても、同じ印"),
    "dragomino": ("dg-two-eggs", "dg-landscape", "森のたまご1個 ＋ 雪のたまご1個"),
    "hanabi": ("hn-signal", "hn-art", "該当する1番と3番を両方指します"),
    "jaipur": ("ja-ledger", "ja-routes", "今の手番で布を2枚売る"),
    "codenames-duet": ("du-facing", "du-two-views", "Bがヒントを出す"),
    "sky-team": ("st-example", "st-compare", "4＋2＝6"),
    "deep-sea-adventure-boost": ("db-boost", "db-art", "空気1つで合計を8にできる"),
    "splendor-duel": ("sd-line", "sd-art", "赤・真珠・緑は斜めに取れる"),
    "just-one": ("jo-cut", "jo-desk-art", "「星」が二つなら、両方消える"),
    "sea-salt-paper": ("ss-tide", "ss-tide-art", "同点なら賭けに勝つ"),
    "gobblet-gobblers": ("gg-lift", "gg-cutaway", "この一手は青の勝ち"),
    "codenames": ("cn-example", "cn-room-art", "惑星・2"),
    "king-of-tokyo-new": ("kt-swap", "kt-signal-art", "この手番で4点"),
    "dixit": ("dx-score", "dx-hero", "3＋2＝5点"),
    "splendor": ("sl-ledger-example", "sl-art", "青2・白1の定価 → 青1・白1を支払う。"),
    "azul": ("az-cross", "az-art", "横3枚 ＋ 縦2枚 ＝ 5点。"),
    "cascadia": ("cas-corridor", "cas-panorama", "つながった森3枚 ＋ 離れた森1枚 → 最長の森は3点。"),
    "kingdomino": ("kd-score", "kd-map-art", "つながった森4マス × 王冠2個 ＝ 8点"),
    "carcassonne": ("cc-join", "cc-cover", "自分は3点を得て"),
    "haigyo": ("hg-collision", "hg-cover", "単独で最も大きい9"),
    "geister": ("gs-capture", "gs-cover", "取らせた相手の勝ち"),
    "penguin-party": ("pp-stack", "pp-banner", "青・黄"),
    "nana-toridori": ("nt-join", "nt-cover-art", "手前の札がなければ、パスした時点で負け"),
    "pig-10": ("p10-ten", "p10-art", "10なら自分、超えたら前の人"),
    "blokus": ("bk-corners", "bk-paper-grid", "同色・角だけ：置ける"),
    "lost-cities": ("example", "expedition-plate", "6を先に出す"),
    "patchwork": ("pw-example", "pw-sampler", "残り9個"),
    "bandido": ("example", "bd-cutaway", "カードの境目で道を確認"),
    "scout": ("sc-example", "sc-stage-art", "4・5・6をそろえる"),
    "love-letter": ("example", "ll-cover", "今当てるか。先に確かめるか。"),
    "6nimmt": ("sn-example", "sn-field-art", "相手の46が先に入る"),
    "ito": ("ito-example", "ito-collage", "文庫本を先に出すと？"),
    "the-mind": ("mind-example", "mind-portrait", "飛ばした札が複数でも"),
    "lama": ("lama-score", "lama-scene", "5 ＋ 10 ＝ 15失点"),
    "the-game": ("tg-example", "tg-meridian", "43から33へ"),
    "quarto": ("qt-handoff", "qt-art", "渡す駒で、右端の結果が変わる"),
    "onsoku-hanten": ("os-service", "os-wok", "「チャー」のあと、出せる一声は？"),
    "nanjamonja": ("nm-example", "nm-print", "全部で3枚、最後の1枚だけじゃない"),
    "coyote": ("cy-example", "cy-dusk", "直前の数字が合計と同じなら"),
}

def test_distinct_static_guides_have_correct_crosslinks():
    assert set(site.RULES_GUIDES) == set(EXPECTED) == set(site.RULES_RENDERERS)
    for game, (anchor, illustration, detail) in EXPECTED.items():
        path = site.RULES_GUIDES[game]
        html = site.RULES_RENDERERS[game](site.shell, site.u, site.asset)
        assert f'id="{anchor}"' in html and f'href="#{anchor}"' in html
        assert f'class="{illustration}"' in html and detail in html
        assert site.canon(path) in html
        assert site.u(f"games/{game}/") in html
        assert 'data-affiliate=' not in html
        article = re.search(r"<article\b.*?</article>", html, re.S).group()
        approved_editorial = {
            "zogen": ("zg-micro-art", "rules/zogen-microscope-register.svg", 520, "実物のカードや商品画像ではありません。"),
            "zombie-kidz": ("zk-gate-art", "rules/zombie-kidz-evening-gate.svg", 520, "実物の盤や商品画像ではありません。"),
            "challengers": ("ch-arena", "rules/challengers-arena-lights.svg", 500, "公式のカードや盤ではありません。"),
            "pandemic": ("pd-oproom", "rules/pandemic-night-operations.svg", 400, "公式の盤やカードではありません。"),
            "cat-in-the-box": ("cbx-art", "rules/cat-box-night-window.svg", 500, "公式のカードや盤ではありません。"),
            "mandala": ("md-sand-art", "rules/mandala-pigment-delta.svg", 520, "実物のカードや商品画像ではありません。"),
            "bomb-busters": ("bb-hero-art", "rules/bomb-busters-signal-archive.svg", 680, "実物のタイルや商品画像ではありません。"),
            "nmbr9": ("nm-hero-art", "rules/nmbr9-strata-pavilion.svg", 720, "実物のタイルや商品画像ではありません。"),
            "qwirkle": ("qw-hero-art", "rules/qwirkle-glaze-register.svg", 720, "実物のタイルや商品画像ではありません。"),
            "wavelength": ("wl-street-image", "rules/wavelength-blue-hour-signal.webp", 720, "製品・盤面・カードではありません。"),
            "mysterium-park": ("mp-lantern-art", "rules/mysterium-park-closing-time.webp", 720, "商品やカードの画像ではありません。"),
            "harmonies": ("ha-riparian-art", "rules/harmonies-riparian-field-note.webp", 720, "商品や盤面の画像ではありません。"),
            "sagrada": ("sg-glazier-art", "rules/sagrada-glazier-workshop.webp", 720, "商品画像や実際の盤面ではありません。"),
            "ticket-ride-europe": ("te-night-rail", "rules/ticket-ride-europe-night-viaduct.webp", 720, "商品画像や実際の盤面ではありません。"),
            "wingspan": ("wn-marsh-art", "rules/wingspan-reed-observatory.webp", 792, "商品画像や実際のカードではありません。"),
            "catan": ("ct-coast", "rules/catan-copper-estuary.svg", 560, "商品画像や実際の盤面ではありません。"),
            "insider-game": ("in-roundtable", "rules/insider-roundtable-echo.svg", 620, "商品やカードの図ではありません。"),
            "the-crew-deep-sea": ("cd-cover", "rules/crew-deep-sea-pressure-station.svg", 550, "実物のカードや商品画像ではありません。"),
            "geistesblitz": ("gb-cover", "rules/geistesblitz-darkroom.svg", 530, "実物のカードや商品画像ではありません。"),
            "dobble": ("do-observatory", "rules/dobble-signal-observatory.svg", 480, "実物のカードや商品画像ではありません。"),
            "dragomino": ("dg-landscape", "rules/dragomino-moss-and-snow.svg", 480, "実物のタイルや商品画像ではありません。"),
            "hanabi": ("hn-art", "rules/hanabi-midnight-river.svg", 520, "実物のカード・商品画像ではありません。"),
            "jaipur": ("ja-art", "rules/jaipur-indigo-bazaar.svg", 480, "実物のカード・商品画像ではありません。"),
            "codenames-duet": ("du-art", "rules/duet-two-windows.svg", 480, "実物のカード・商品画像ではありません。"),
            "sky-team": ("st-approach", "rules/sky-team-dawn-approach.svg", 480, "実物のコンポーネントや商品画像ではありません。"),
            "deep-sea-adventure-boost": ("db-art", "rules/deep-sea-boost-dive-log.svg", 480, "実物のコンポーネントや商品画像ではありません。"),
            "splendor-duel": ("sd-art", "rules/splendor-duel-cutter.svg", 480, "カードや製品を描いた画像ではありません。"),
            "just-one": ("jo-desk-art", "rules/just-one-proofing-desk.svg", 480, "実物のカードや商品画像ではありません。"),
            "sea-salt-paper": ("ss-tide-art", "rules/sea-salt-tidal-evening.svg", 500, "実物のカードや商品画像ではありません。"),
            "gobblet-gobblers": ("gg-cutaway", "rules/gobblet-cutaway.svg", 480, "実物の商品画像ではありません。"),
            "codenames": ("cn-room-art", "rules/codenames-dispatch-room.svg", 500, "製品の絵ではありません。"),
            "king-of-tokyo-new": ("kt-signal-art", "rules/tokyo-after-dark-signal.webp", 500, "製品の絵ではありません。"),
            "dixit": ("dx-hero", "rules/dixit-thread-of-night.webp", 420, "製品やカードの絵ではありません。"),
            "splendor": ("sl-art", "rules/splendor-gem-ledger.webp", 426, "製品やカードの絵ではありません。"),
            "azul": ("az-art", "rules/azul-glazed-atelier.webp", 438, "製品・タイルとは異なるオリジナル挿絵。"),
            "cascadia": ("cas-panorama", "rules/cascadia-watershed.webp", 475, "製品・タイルとは異なるオリジナル挿絵。"),
            "kingdomino": ("kd-map-art", "rules/kingdomino-surveyor-map.webp", 416, "製品・タイルとは異なるオリジナル挿絵。"),
            "carcassonne": ("cc-cover", "rules/carcassonne-walled-hills.webp", 488, "製品・タイルとは異なるオリジナル挿絵。"),
            "lost-cities": ("expedition-plate", "rules/lost-cities-mist-crossing.webp", 408, "製品やカードの絵ではありません。"),
            "haigyo": ("hg-cover", "rules/hagetaka-dusk-ridge.webp", 408, "製品やカードの絵ではありません。"),
            "bandido": ("bd-cutaway", "rules/bandido-shale-tableau.webp", 408, "盤面の図ではありません。"),
            "patchwork": ("pw-sampler", "rules/patchwork-tailors-table.webp", 370, "付属品や配置を再現した図ではありません。"),
        }
        if game in approved_editorial:
            css_class, artwork_path, height, disclaimer = approved_editorial[game]
            pattern = (r'<img class="' + css_class + r'" src="' + re.escape(site.asset(artwork_path))
                       + fr'" width="{1080 if game in ("ticket-ride-europe", "sagrada", "harmonies", "mysterium-park", "wavelength", "qwirkle", "nmbr9", "mandala", "zogen", "zombie-kidz", "cat-in-the-box") else 1060 if game == "bomb-busters" else 1056 if game == "wingspan" else 900 if game == "insider-game" else 920 if game == "dobble" else 1000 if game in ("hanabi", "geistesblitz", "the-crew-deep-sea", "catan") else 840 if game == "gobblet-gobblers" else 960 if game in ("codenames","sea-salt-paper","just-one","splendor-duel","deep-sea-adventure-boost","sky-team","codenames-duet","jaipur","dragomino") else 1180 if game == "king-of-tokyo-new" else 1140 if game == "cascadia" else 1100 if game == "pandemic" else 1120}" height="{height}" decoding="async" alt="[^"]+' + re.escape(disclaimer) + r'">')
            article, count = re.subn(pattern, "", article)
            assert count == 1
        assert not re.search(r"<(?:button|img|canvas|iframe|script)\b", article)
        assert len(re.findall(r"<h1(?:\s[^>]*)?>", html)) == 1
        assert f'href="{site.u(path)}"' in site.game_page(site.BY_ID[game])

def test_detailed_rules_status_covers_entire_catalog_without_outrunning_release():
    p = Path(__file__).resolve().parents[1] / "docs" / "rules-guides" / "status.tsv"
    _, *rows = p.read_text().splitlines()
    entries = {line.split("\t")[0] for line in rows}
    assert len(rows) == len(entries) == 100
    assert entries == set(site.BY_ID)


def test_wave_two_titles_have_verifiable_rule_examples():
    scout = site.RULES_RENDERERS["scout"](site.shell, site.u, site.asset)
    for phrase in ("全部まとめて180度", "左端か右端", "4と6の間", "6・7の2枚",
                   "まだ自分の番", "残り22枚", "oinkgames.com/ja/games/analog/scout"):
        assert phrase in scout
    letter = site.RULES_RENDERERS["love-letter"](site.shell, site.u, site.asset)
    for phrase in ("日本語第2版", "基本カード", "16枚", "兵士", "道化", "arclightgames.jp"):
        assert phrase in letter

def test_nimmt_identifies_both_types_of_forced_pickup_and_official_scoring():
    from scripts.rules_six_nimmt import FIELD, heads, row_for
    assert (heads(55), heads(70), heads(45), heads(88), heads(57)) == (7, 3, 2, 5, 1)
    assert row_for(FIELD, 48) == 0 and row_for(FIELD, 7) is None
    assert sum(map(heads, FIELD[0] + (46,))) == 5
    guide = site.RULES_RENDERERS["6nimmt"](site.shell, site.u, site.asset)
    for fact in ("1〜104", "手札10枚", "相手の46が5枚目", "最初の5枚", "4列から1列を選んで",
                 "累計失点が66以上", "同点なら勝利を分け合います", "mobius-games.co.jp", "04910-GB-AmigoRule.pdf"):
        assert fact in guide

def test_ito_original_cooperative_edition_and_life_rules():
    from scripts.rules_ito import EXAMPLE
    assert [n for n, _ in EXAMPLE] == [18, 47, 83]
    html = site.RULES_RENDERERS["ito"](site.shell, site.u, site.asset)
    for phrase in ("2019年版・クモノイト", "ライフは3", "2人では回復なし", "モモちゃん",
                   "ライフが0になれば全員の負け", "47より小さい18", "arclightgames.jp/product/ito/"):
        assert phrase in html


def test_the_mind_base_edition_no_fixed_order_shared_hit_points():
    html = site.RULES_RENDERERS["the-mind"](site.shell, site.u, site.asset)
    for phrase in ("2〜4人・20分・8歳以上", "自分の手札で一番小さい札", "合図でも伝えません",
                   "1回の誤りで失うHPは1つ", "全員が同意", "HPが0", "TheMind_GB.pdf"):
        assert phrase in html
    for count, last in ((2, 12), (3, 10), (4, 8)):
        assert f'<th scope="row">{count}人</th><td>{last}</td><td>{count}</td><td>1</td>' in html


def test_lama_base_game_loop_distinct_penalties_and_final_round():
    html = site.RULES_RENDERERS["lama"](site.shell, site.u, site.asset)
    for phrase in ("2〜6人・20分・8歳以上", "6の上は6かラマ", "ラマの上はラマか1",
                   "引いた札は同じ手番には出せません", "もう山札からは引けません",
                   "5 ＋ 10 ＝ 15失点", "誰かが40失点以上", "01907-DE-AmigoRule.pdf"):
        assert phrase in html


def test_the_game_japanese_second_edition_is_not_the_original_hand_rule():
    html = site.RULES_RENDERERS["the-game"](site.shell, site.u, site.asset)
    assert "1人なら8枚・2人なら7枚ずつ・3〜5人なら6枚ずつ" in html
    assert "2枚以上" in html and "次の手番から1枚以上" in html
    assert "43から34は差が9" in html and "＋10" in html and "−10" in html
    assert "1〜9枚" in html and "10枚以上" in html
    assert "TheGame2ed_WebRule_JPN.pdf" in html


def test_coyote_uses_japanese_edition_exact_equality_and_tied_fox():
    from scripts.rules_coyote import EXACT, FACES, challenger_loses
    assert EXACT == sum(FACES) == 11
    assert [challenger_loses(v, EXACT) for v in (10, 11, 12)] == [True, True, False]
    html = site.RULES_RENDERERS["coyote"](site.shell, site.u, site.asset)
    for text in ("1以上の整数", "直前より大きい数字", "疑ったCがライフを1", "宣言したBがライフを1",
                 "同じ最大値が複数でも、0になるのは1枚だけ", "3回の負けで脱落",
                 "www.newgamesorder.jp/games/coyote", "1e_hDDhv3XcnOraZ1tvl4CwpiYiq4a1bT"):
        assert text in html


def test_the_game_turn_switch_is_only_after_last_draw():
    html = site.RULES_RENDERERS["the-game"](site.shell, site.u, site.asset)
    example = html.split('id="tg-last-draw"', 1)[1].split('</figure>', 1)[0]
    assert example.count('class="tg-last-count"') == 3
    parts = ['>2枚以上<', '>1枚だけ引く<', '>1枚以上<']
    assert [example.index(x) for x in parts] == sorted(example.index(x) for x in parts)
    assert '残りは5枚' in example and '手札は6枚' in example
    assert '山札は空' in example and '1枚も置けなければ終了' in example
    assert '実際のカードではありません' in example


def test_ito_momo_is_a_public_reference_not_a_card_to_play():
    html = site.RULES_RENDERERS["ito"](site.shell, site.u, site.asset)
    part = html.split('id="ito-momo"', 1)[1].split("</section>", 1)[0]
    for text in ("水筒：50", "全員に見える目安", "出す順番に入れない目安",
                 "手札の数字を言いません", "scenes/cooperative/#experience-ito"):
        assert text in part
    assert part.count("<svg") == 3
    assert all(markup not in part for markup in ("<button", "<canvas", "<script"))


def test_standard_nanjamonja_names_and_awards_the_entire_public_pile():
    html = site.RULES_RENDERERS["nanjamonja"](site.shell, site.u, site.asset)
    for fact in ("1箱で2〜6人", "15分", "4歳から", "めくった人に限らず全員", "先に正解した人が3枚取る", "誰も取らず山をそのまま残します",
                 "いちばん多い人が勝ち", "実際の商品カードやキャラクターではありません",
                 "suppe.sugorokuya.jp/items/160021", "suppe.sugorokuya.jp/items/160022"):
        assert fact in html


def test_onsoku_sequence_cancel_and_advancement():
    html = site.RULES_RENDERERS["onsoku-hanten"](site.shell, site.u, site.asset)
    for fact in ("2〜6人", "約15分", "6歳から", "ちゅうもーん", "料理が完成する前",
                 "チャーハンが完成", "実際のカードや商品内容ではありません", "誰も出せなくなった",
                 "最後に残った1人が優勝", "suppe.sugorokuya.jp/items/220112", "4571345800946"):
        assert fact in html
    words = ['>チャー</b>', '>ハン</b>', '>ミソ</b>']
    assert [html.index(word) for word in words] == sorted(html.index(word) for word in words)
    queue = html.split('id="os-service"', 1)[1].split("</section>", 1)[0]
    assert not any(mark in queue for mark in ("<input", "<canvas", "<button", "<script"))


def test_quarto_classic_handoff_and_callout():
    html = site.RULES_RENDERERS["quarto"](site.shell, site.u, site.asset)
    for t in ("2人 · 約15分 · 6歳から", "4×4", "16個", "最初の人は駒を置かず", "一つでも共通",
              "高い駒が4個", "この列では揃わない", "その場で相手が揃った列", "引き分け",
              "INS-RULE_QUARTO-CLASSIC", "GC001"):
        assert t in html
    example = html.split('id="qt-handoff"', 1)[1].split("</section>", 1)[0]
    assert example.count("<svg") == 1 and 'role="img"' in example
    assert not any(control in example for control in ("<button", "<input", "<canvas", "<script"))

def test_haigyo_simultaneous_reveal_uses_unique_extremes_and_tracks_undefined_zero():
    import pytest
    from scripts.rules_haigyo import MOEBIUS, SHEET, sole_number

    assert sole_number((13, 13, 9, 4), 8) == 9
    assert sole_number((2, 2, 6, 10), -4) == 6
    assert sole_number((11, 11, 7, 7), 8) is None
    assert sole_number((10, 10, 8, 8, 2), 5) == 2
    with pytest.raises(ValueError, match="合計0"):
        sole_number((8, 7), 0)
    guide = site.RULES_RENDERERS["haigyo"](site.shell, site.u, site.asset)
    for text in ("2〜6人", "＋1〜＋10と−1〜−5", "合わせて＋5点", "最後に誰も取れない札は誰の得点にもなりません", MOEBIUS, SHEET):
        assert text in guide


def test_mysterium_park_keeps_both_investigations_within_the_same_six_turns_and_final_pair():
    page = site.RULES_RENDERERS["mysterium-park"](site.shell, site.u, site.asset)
    for fact in ("2〜6人", "10歳以上", "公式目安 約28分", "幽霊は1人", "幻視カードを7枚", "チケットトークンを3個",
                 "今回無実にする人物", "まず目撃者", "場所からまた6晩になるわけではありません。",
                 "色も目撃者の印もない3マス", "人物に結びつく絵1枚、場所に結びつく絵1枚",
                 "MYST_PARK_RULES_EN_BD.pdf"):
        assert fact in page
    assert "修理職人と裏通り" in page and "照明係と星空劇場" not in page
    from scripts.experience_links import SCENES as DISCOVERY_SCENES
    assert "mysterium-park" not in DISCOVERY_SCENES["short"][2]


def test_wavelength_signed_rule_order_and_two_player_variant():
    from scripts.experience_links import SCENES
    from scripts.rules_wavelength import JP, RULES
    page = site.RULES_RENDERERS["wavelength"](site.shell, site.u, site.asset)
    assert all(k in page for k in (JP, RULES, "先攻0点、後攻1点", "4点の部分が全部見えなければ", "確定した針より、的の中心が右か左か", "手番側が4点なら相手は0点", "得点でまだ負けているなら", "どちらかが10点に達した", "公式ルールには2〜5人に向く協力ルール"))
    assert page.index("両方が決めてから") < page.index("手番チーム</span><strong>3点") < page.index("相手チーム</span><strong>1点")
    assert all("wavelength" in SCENES[s][2] for s in ("friends", "large-group", "two-player"))
    assert all("wavelength" not in SCENES[s][2] for s in ("cooperative", "short"))

def test_qwirkle_join_scores_only_changed_lines_and_respects_edition():
    from scripts.rules_qwirkle import EXAMPLE, JP, PRODUCT, RULES
    from scripts.experience_links import SCENES
    board = {(x, y): (color, shape) for x, y, color, shape in EXAMPLE}
    row = [board[x, 0] for x in (-2, -1, 0)]
    column = [board[0, y] for y in (-2, -1, 0)]
    assert len(board) == 6
    assert {c for c, _ in row} == {"blue"} and len({s for _, s in row}) == 3
    assert {s for _, s in column} == {"arch"} and len({c for c, _ in column}) == 3
    assert len(row) + len(column) == 6
    assert board[-1, -1][0] == board[0, -1][0]
    assert board[-1, -1][1] == board[-1, 0][1]
    html = site.RULES_RENDERERS["qwirkle"](site.shell, site.u, site.asset)
    for fact in (JP, PRODUCT, RULES, "2〜4人", "30〜60分", "6歳以上", "合計108枚", "交換の手番は0点", "最後の一枚にも6点"):
        assert fact in html
    assert {key for key, (_, _, games) in SCENES.items() if "qwirkle" in games} == {"two-player", "family", "think"}

def test_nmbr9_support_failures_and_zero_based_score():
    from scripts.rules_nmbr9 import SUPPORT_CASES, SCORE_SAMPLE, JP, RULES
    from scripts.experience_links import SCENES
    for key, _, blocks, result, _ in SUPPORT_CASES:
        valid = None not in blocks and len(set(blocks)) >= 2
        assert valid == (key == "split") == (result == "置ける")
    assert sum(value * floor for value, floor in SCORE_SAMPLE) == 20
    assert {k for k,(_,_,items) in SCENES.items() if "nmbr9" in items} == {"solo","short","family","think"}
    page = site.RULES_RENDERERS["nmbr9"](site.shell, site.u, site.asset)
    for fact in ("全員が同じ数字", "20枚目を全員が置いたら終了", "テーブルに触れるのは、0階", "角だけではつながりません", "裏返しはできません", "同点なら勝利を分けます", JP, RULES):
        assert fact in page


def test_bomb_busters_deduction_and_japanese_edition():
    from scripts.rules_bomb_busters import JP, RULES, STANDS, EXAMPLE
    from scripts.experience_links import SCENES, TITLE
    assert STANDS == {2:(2,2), 3:(2,1,1), 4:(1,1,1,1), 5:(1,1,1,1,1)}
    assert EXAMPLE['caller_blue'] == EXAMPLE['match'] and EXAMPLE['miss'] != EXAMPLE['match']
    assert EXAMPLE['left_clue'] < EXAMPLE['match'] < EXAMPLE['right_clue']
    page=site.RULES_RENDERERS["bomb-busters"](site.shell,site.u,site.asset)
    assert all(x in page for x in (JP,RULES,"10歳以上","2人は各2台","自分の5は伏せたまま。","ダイヤル＋1",'id="bb-match"','data-bb-outcome="match"','data-bb-outcome="miss"'))
    assert "外れても新しい手がかりが残る" in TITLE["bomb-busters"][2]
    assert {k for k,(_,_,ids) in SCENES.items() if "bomb-busters" in ids} == {"two-player","friends","think","cooperative"}
    assert '<iframe' not in page and '<canvas' not in page


def test_mandala_local_edition_and_valid_color_split():
    from scripts.rules_mandala import EXAMPLE, JP, RULES
    from scripts.experience_links import SCENES
    mountain, own, other = [EXAMPLE[k] for k in ("mountain", "own", "other")]
    assert len(set(mountain) | set(own) | set(other)) == sum(map(len,(mountain,own,other))) == 6
    assert sum(own.values()) == 3 and sum(other.values()) == 1
    assert mountain["紫"] * EXAMPLE["river_purple"] == 8 and mountain["黄"] == 1 and EXAMPLE["next_river"] == 5
    assert {name for name,(_,_,ids) in SCENES.items() if "mandala" in ids} == {"two-player","short","think","couple"}
    html = site.RULES_RENDERERS["mandala"](site.shell,site.u,site.asset)
    assert JP in html and RULES in html and "2人専用" in html and "7歳以上" in html and "約20分" in html
    assert "最後に置かなかった人から" in html and "野が空だった人も選びます" in html and "上限の8枚" in html
    assert "最後の器" not in html and 'data-md-zone="mountain"' in html


def test_zogen_publisher_exact_and_one_species_change():
    from scripts.experience_links import SCENES, TITLE
    from scripts.rules_zogen import EXAMPLES, JP, EN
    assert EXAMPLES["center"] ^ EXAMPLES["add"] == {"ヒカリ"}
    assert EXAMPLES["center"] ^ EXAMPLES["drop"] == {"フワ"}
    assert len(EXAMPLES["center"] ^ EXAMPLES["swap"]) == 2
    assert TITLE["zogen"][3] == JP
    assert {name for name,(_,_,ids) in SCENES.items() if "zogen" in ids} == {"two-player","short","friends","family"}
    html=site.RULES_RENDERERS["zogen"](site.shell,site.u,site.asset)
    assert all(t in html for t in ("2〜6人","約20分","6歳以上","16枚","残り3枚",JP,EN))


def test_zombie_kidz_joint_gate_and_first_game_only():
    from scripts.experience_links import SCENES, TITLE
    from scripts.rules_zombie_kidz import CASES, JP, MAKER
    assert CASES == {"arrive_together": (2, True), "alone": (1, True), "different_gates": (2, False)}
    assert TITLE["zombie-kidz"][3] == JP
    assert {name for name, (_,_,ids) in SCENES.items() if "zombie-kidz" in ids} == {"two-player","short","family","cooperative"}
    html=site.RULES_RENDERERS["zombie-kidz"](site.shell,site.u,site.asset)
    for text in ("白なら出ません", "最大2体", "ゾンビが3体以上いるマスには入れません", "一人だけ先に着く", "色の目が出てゾンビを置かなければならないのに、待機列が空", "勝敗に関係なく", "封筒の中身は紹介しません", JP, MAKER):
        assert text in html


def test_challengers_equal_power_final_guard_and_player_modes():
    from scripts.experience_links import SCENES, TITLE
    from scripts.rules_challengers import MATCH_EXAMPLE, JP, RULEBOOK
    flag, attackers, new_flag = MATCH_EXAMPLE
    assert attackers[0] < flag and sum(attackers) == flag and new_flag == attackers[-1] < flag
    assert TITLE["challengers"][3] == JP
    assert {key for key, (_, _, games) in SCENES.items() if "challengers" in games} == {"solo","two-player","friends","long"}
    html=site.RULES_RENDERERS["challengers"](site.shell,site.u,site.asset)
    for text in ("同じ強さで奪えます", "前の攻撃の合計5ではなく", "同名札は同じ席", "置く必要のある別名札", "決勝なし", "11ファン以上", "ロボットも勝ったトロフィーを取ります", JP, RULEBOOK):
        assert text in html


def test_pandemic_round_chain_and_jp_errata():
    from scripts.experience_links import SCENES, TITLE
    from scripts.rules_pandemic import NETWORK, JP, RULEBOOK
    before, after, links, outbreaks = NETWORK
    n = list(before)
    for station in outbreaks:
        assert n[station] == 3
        for a, b in links:
            if station in (a,b):
                neighbor = b if a == station else a
                if n[neighbor]<3:
                    n[neighbor]+=1
    assert (tuple(n), outbreaks)==(after,(0,1))
    assert TITLE["pandemic"][3] == JP
    assert {key for key, (_, _, games) in SCENES.items() if "pandemic" in games} == {"two-player","friends","cooperative","long"}
    html=site.RULES_RENDERERS["pandemic"](site.shell,site.u,site.asset)
    assert all(x in html for x in ("3個ずつ", "プレイヤー札2枚", "感染の捨て札だけ", "Aには戻りません", "4色すべての治療薬", "発見済みの色で盤上のコマがゼロなら根絶", JP, RULEBOOK))


def test_cat_box_independent_trick_trace_and_JP_clarification():
    from scripts.experience_links import SCENES, TITLE
    from scripts.rules_cat_box import TRICK, EARLIER, PARADOX, JP, RULEBOOK
    used=set(EARLIER)
    for _, color, number in TRICK:
        assert (color,number) not in used
        used.add((color,number))
    lead=TRICK[0][1]
    winner=max(TRICK,key=lambda row:(2 if row[1]=="赤" else int(row[1]==lead),row[2]))
    assert winner==("C","青",4)
    options, colors, blocked=PARADOX
    assert set(blocked)=={(c,n) for n in options for c in colors}
    assert {k for k, (_, _, gs) in SCENES.items() if "cat-in-the-box" in gs}=={"two-player","friends","think"}
    assert TITLE["cat-in-the-box"][3]==JP
    h=site.RULES_RENDERERS["cat-in-the-box"](site.shell,site.u,site.asset)
    assert all(x in h for x in ("この回を取るのはC。", "自分のボードの青の目印を外します", "4回以下", "予想はありません", "4色の欄にも目印を戻します", JP, RULEBOOK))
