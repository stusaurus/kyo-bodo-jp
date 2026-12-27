"""Fact-first gift buying guide rendered from the existing verified catalog.

No popularity ranking, price forecast, personal play-test claim or offer cloning.
The guide links to the existing purchase-safe game detail pages.
"""
import json

GIFT_GROUPS = (
    {
        "age": 6,
        "title": "6歳からのプレゼント候補",
        "intro": "絵や形を見て遊ぶ短時間の作品と、全員で出口をふさぐ協力ゲーム。読める文字の量や大人のサポートも考えて選びます。",
        "ids": ("dobble", "nine-tiles", "bandido"),
    },
    {
        "age": 8,
        "title": "8歳からのプレゼント候補",
        "intro": "みんなで協力する作品と、地形タイルを考えて置く作品。最初は一緒にルールを確認できる人がいると選びやすくなります。",
        "ids": ("zombie-kidz", "kingdomino", "the-game"),
    },
    {
        "age": 10,
        "title": "10歳からのプレゼント候補",
        "intro": "配置をじっくり考える作品、2人専用の対戦作品、役割を分ける協力作品。遊ぶ人数が固定かどうかを特に確かめます。",
        "ids": ("harmonies", "splendor-duel", "the-crew-deep-sea"),
    },
)


def gift_groups(by_id, supports_players):
    """Fail before publication if a cited title's published facts change."""
    ids_seen = set()
    result = []
    for group in GIFT_GROUPS:
        games = []
        for gid in group["ids"]:
            if gid in ids_seen:
                raise ValueError("Repeated gift choice " + gid)
            ids_seen.add(gid)
            game = by_id[gid]
            if game["age"] > group["age"] or not supports_players(game, 2):
                raise ValueError("Ineligible gift choice " + gid)
            if game["play_time_min"] > game["play_time_max"]:
                raise ValueError("Invalid game duration for " + gid)
            games.append(game)
        result.append((group, tuple(games)))
    if len(ids_seen) != 9:
        raise ValueError("Gift guide must have nine distinct published games")
    return tuple(result)


PRESCHOOL_CHOICES = (
    ("houseki-ippai", 4, "めくって探す", "https://arclightgames.jp/product/576houseki/"),
    ("nanjamonja", 4, "名前を覚えて呼ぶ", "https://sugorokuya.jp/p/nanjamonja/"),
    ("animal-upon-animal", 4, "木の動物を積む", "https://www.hyakuchomori.co.jp/toy/p/4010168049229.html"),
    ("rhino-hero", 5, "カードのビルを積む", "https://www.edion.com/detail.html?p_cd=00061003965"),
)


def preschool_gift_section(by_id, supports_players, e, u, player_label, format_play_time):
    rows = []
    for gid, age, style, source in PRESCHOOL_CHOICES:
        g = by_id[gid]
        if g["age"] != age or not all(supports_players(g, n) for n in (2, 4)) or g["play_time_max"] > 20:
            raise ValueError("Preschool gift facts changed: " + gid)
        rows.append(
            f'<tr><th scope="row"><a href="{u("games/" + gid + "/")}" data-track="game_detail_click" '
            f'data-game-id="{e(gid)}" data-source="gift_preschool">{e(g["title"])}</a></th>'
            f'<td>{age}歳〜</td><td>{e(player_label(g))}</td><td>{format_play_time(g)}</td>'
            f'<td>{e(style)}</td><td><a href="{e(source)}" rel="noopener">仕様の参照先</a></td></tr>'
        )
    return (
        '<section class="section" id="gift-preschool" aria-labelledby="gift-preschool-title">'
        '<h2 id="gift-preschool-title">4歳・5歳のクリスマスプレゼント：親子2人でも家族4人でも遊べる候補</h2>'
        '<p>初めてのボードゲームなら、文字をたくさん読む必要がなく、短い時間で遊べるものから検討しましょう。'
        '下の4作品は掲載版の対象年齢が4歳または5歳で、2人・4人の両方に対応し、所要時間の上限が20分以内です。'
        '5歳の候補は4歳向けと区別しています。対象年齢は遊びやすさの保証ではありません。</p>'
        '<p class="small">表は横にスクロールできます。商品詳細で遊び方と購入先を確認できます。</p>'
        '<div class="scene-table-scroll" role="region" tabindex="0" aria-label="4歳・5歳向け4作品比較表">'
        '<table class="scene-data-table"><caption>年齢・人数・所要時間で比較（人気順ではありません）</caption>'
        '<thead><tr><th scope="col">作品</th><th scope="col">対象年齢</th><th scope="col">人数</th>'
        '<th scope="col">時間</th><th scope="col">主な遊び方</th><th scope="col">仕様</th></tr></thead>'
        '<tbody>' + "".join(rows) + '</tbody></table></div>'
        '<p>贈る前に、箱の注意表示・小さな部品・必要な机の広さを確認し、大人が最初の説明を手伝いましょう。'
        'プレゼント用の到着予定日と送料は販売店で確認してください。</p></section>'
    )


def gift_recipient_finder(by_id, selections, supports_players, e, u, player_label, format_play_time):
    """Only the 13 examples already introduced here; no inferred prices or ages."""
    games = [by_id[gid] for gid, _, _, _ in PRESCHOOL_CHOICES] + [
        g for _, group in selections for g in group
    ]
    rows = []
    for g in games:
        supported = " ".join(str(n) for n in range(2, 7) if supports_players(g, n))
        gid = g["game_id"]
        rows.append(
            f'<li data-gift-match="{e(gid)}" data-gift-age="{g["age"]}" data-gift-players="{supported}" data-gift-minutes="{g["play_time_max"]}">'
            f'<a href="{u("games/" + gid + "/")}" data-track="game_detail_click" '
            f'data-game-id="{e(gid)}" data-source="gift_recipient_finder">'
            f'<strong>{e(g["title"])}</strong><span>{g["age"]}歳〜 ／ {e(player_label(g))} ／ {format_play_time(g)}</span></a></li>'
        )
    age_options = '<option value="any">指定なし</option>' + "".join(
        f'<option value="{n}">{n}歳</option>' for n in range(4, 13))
    player_options = '<option value="any">指定なし</option>' + "".join(
        f'<option value="{n}">{n}人</option>' for n in range(2, 7))
    time_options = '<option value="any">指定なし</option>' + "".join(
        f'<option value="{n}">{n}分以内</option>' for n in (10, 15, 20, 30, 45, 60))
    return (
        '<section class="section gift-recipient" id="gift-recipient" aria-labelledby="gift-recipient-title">'
        '<h2 id="gift-recipient-title">年齢・人数・遊べる時間で選ぶ</h2>'
        '<p>クリスマスや誕生日に贈る相手が、家族や友達と何人で遊ぶかを想像してみましょう。'
        'このガイドで紹介する13作品から、対象年齢・人数・所要時間の条件に合う候補を絞れます。</p>'
        '<form id="gift-recipient-form" aria-label="プレゼント候補の絞り込み" hidden>'
        '<label for="gift-recipient-age">一緒に遊ぶ最年少の年齢<select id="gift-recipient-age">'+age_options+'</select></label>'
        '<label for="gift-recipient-players">実際に遊ぶ人数（大人も含む）<select id="gift-recipient-players">'+player_options+'</select></label>'
        '<label for="gift-recipient-minutes">1回の遊べる時間<select id="gift-recipient-minutes">'+time_options+'</select></label>'
        '<button type="button" id="gift-recipient-reset">指定を解除</button></form>'
        '<p role="status" aria-live="polite" aria-atomic="true">候補 <strong id="gift-recipient-count">13作品</strong> ／ 掲載順</p>'
        '<ul id="gift-recipient-results">'+''.join(rows)+'</ul>'
        '<p id="gift-recipient-empty" hidden>この13作品には条件に合う候補がありません。時間や人数の条件を広げるか、下の全作品比較へ進んでください。</p>'
        '<p class="small">対象年齢は掲載版の目安です。年齢は保存・送信しません。時間は掲載所要時間の上限で判定し、説明や準備には別途余裕を見てください。価格・在庫・配送日は販売店で確認してください。</p>'
        '<noscript><p class="small">JavaScriptが無効なため、13作品すべてを表示しています。</p></noscript>'
        f'<p><a href="{u("scenes/children/")}#children-age-compare">6〜12歳：全掲載候補を年齢・人数・時間で比較</a> ／ '
        f'<a href="{u("scenes/family/")}#family-four-player">4〜12歳：家族4人の候補を比較</a></p></section>'
        """<script>(function(){
          'use strict';
          const root=document.getElementById('gift-recipient');
          if(!root)return;
          const form=root.querySelector('form'),age=root.querySelector('#gift-recipient-age'),
            players=root.querySelector('#gift-recipient-players'),minutes=root.querySelector('#gift-recipient-minutes'),count=root.querySelector('#gift-recipient-count'),
            empty=root.querySelector('#gift-recipient-empty'),reset=root.querySelector('#gift-recipient-reset'),
            rows=Array.from(root.querySelectorAll('[data-gift-match]'));
          function render(){
            let n=0;
            rows.forEach(row=>{
              row.hidden=!( (age.value==='any'||Number(row.dataset.giftAge)<=Number(age.value)) &&
                (players.value==='any'||row.dataset.giftPlayers.split(' ').includes(players.value)) &&
                (minutes.value==='any'||Number(row.dataset.giftMinutes)<=Number(minutes.value)) );
              if(!row.hidden)n++;
            });
            count.textContent=n+'作品';empty.hidden=n!==0;
          }
          form.addEventListener('submit',event=>event.preventDefault());
          age.addEventListener('change',render);players.addEventListener('change',render);minutes.addEventListener('change',render);
          reset.addEventListener('click',()=>{age.value='any';players.value='any';minutes.value='any';render();age.focus();});
          render();form.hidden=false;
        })();</script>"""
    )


def render_gift_guide(by_id, supports_players, card, shell, e, u, canon, player_label, format_play_time, first_picks=""):
    selections = gift_groups(by_id, supports_players)
    sections = []
    for group, games in selections:
        age = group["age"]
        game_cards = "".join(card(g, "gift_guide") for g in games)
        # All nine entries are ordinary internal game-detail/purchase paths.
        # Include a compact factual table so gifts can be compared before clicking.
        table_rows = "".join(
            "<tr><th scope=\"row\"><a data-gift-detail=\"" + e(g["game_id"]) +
            "\" href=\"" + u("games/" + g["game_id"] + "/") + "\" data-track=\"game_detail_click\" data-game-id=\"" + e(g["game_id"]) + "\" data-source=\"gift_guide\">" + e(g["title"]) +
            "</a></th><td>" + e(player_label(g)) +
            "</td><td>" + format_play_time(g) +
            "</td><td>" + str(g["age"]) + "歳〜</td><td>" +
            e(g["how_to_play"][1]) + "</td></tr>"
            for g in games
        )
        sections.append(
            f'<section class="section gift-age" id="age-{age}" aria-labelledby="gift-age-{age}">'
            f'<div class="eyebrow">FROM AGE {age}</div>'
            f'<h2 id="gift-age-{age}">{e(group["title"])}</h2>'
            f'<p>{e(group["intro"])}</p>'
            f'<p class="small">{age}歳の人に贈る場合、以下はすべて掲載版の対象年齢下限が{age}歳以下の作品です。'
            '年齢だけでは遊びやすさを保証できません。</p>'
            '<div class="grid popular-grid gift-cards">' + game_cards + '</div>'
            '<p class="small gift-table-help">表は横にスクロールして、対象年齢・遊び方の一手まで確認できます。</p>'
            '<div class="scene-table-scroll gift-table-scroll" role="region" tabindex="0" '
            f'aria-label="{age}歳以上で検討する3作品の比較表。横にスクロールできます">'
            '<table class="scene-data-table gift-table"><caption>掲載データに基づく3作品の比較。人気順・価格順ではありません。</caption>'
            '<thead><tr><th scope="col">作品</th><th scope="col">人数</th><th scope="col">時間</th>'
            '<th scope="col">対象年齢</th><th scope="col">遊び方の一手</th></tr></thead><tbody>'
            + table_rows + '</tbody></table></div></section>'
        )
    navigation = "".join(
        f'<a href="#age-{group["age"]}">{group["age"]}歳からの候補を見る →</a>'
        for group, _ in selections
    )
    content = (
        '<section class="page-hero gift-hero">'
        f'<div class="breadcrumb"><a href="{u()}">ホーム</a> / '
        f'<a href="{u("scenes/children/")}">小学生と遊ぶ</a> / プレゼント選び</div>'
        '<div class="eyebrow">A GIFT TO PLAY TOGETHER</div>'
        '<h1>ボードゲームのプレゼントを年齢・人数で選ぶ</h1>'
        '<p>幼児・小学生へのクリスマスや誕生日の贈り物を探している方へ。'
        '「誰と遊ぶ？」「何分遊べる？」を先に確認し、贈ったあと実際に使える1本を探しましょう。</p>'
        '<p class="small">4歳・5歳向けの4作品に加え、きょうボドの掲載作品から、対象年齢が6・8・10歳以下で、'
        '2人以上の遊び方が登録されている例を各3本紹介します。'
        '人気ランキング・実際に遊んだ体験談・売れ筋順位ではありません。</p>'
        '<nav class="gift-jumps" aria-label="対象年齢から贈り物を探す">'
        + '<a href="#gift-preschool">4歳・5歳の候補を見る →</a>' + navigation + '</nav>'
        f'<p><a class="text-link" href="{u("scenes/children/")}#children-age-compare">6〜12歳・人数・時間・協力型から全掲載候補を比較する →</a></p>'
        '</section>'
        + first_picks
        + gift_recipient_finder(by_id, selections, supports_players, e, u, player_label, format_play_time) +
        '<section class="section gift-checklist" aria-labelledby="gift-checklist-title">'
        '<div class="eyebrow">BEFORE YOU GIFT</div>'
        '<h2 id="gift-checklist-title">プレゼントを買う前に、3つだけ確認</h2>'
        '<ol class="gift-checklist-grid">'
        '<li><strong>対象年齢</strong><span>箱に書かれた対象年齢と贈る子の年齢を確認。'
        '小学生でも低学年・高学年で適した内容は変わります。</span></li>'
        '<li><strong>遊ぶ人数</strong><span>2人専用、2〜4人、1人でも遊べる作品は違います。'
        '家族や友達など、遊ぶ機会がある人数を確認してください。</span></li>'
        '<li><strong>遊ぶ時間と販売版</strong><span>説明・準備も含めた時間の余裕を確認。'
        '購入先では商品名、版、対象年齢、価格、送料、到着日と在庫を確かめてください。</span></li>'
        '</ol></section>'
        + preschool_gift_section(by_id, supports_players, e, u, player_label, format_play_time)
        + "".join(sections) +
        '<section class="section gift-after" aria-labelledby="gift-after-title">'
        '<div class="eyebrow">ONE MORE CHECK</div>'
        '<h2 id="gift-after-title">7歳・9歳・11歳なら、条件を細かく指定</h2>'
        '<p>上の作品は比較例です。年齢が7歳・9歳・11歳などの場合や、'
        '一緒に遊ぶ人数が決まっている場合は、既存の小学生向け絞り込みで'
        '<strong>1歳刻みの年齢・2〜6人・時間・難しさ・協力型</strong>から全掲載候補を見直せます。</p>'
        f'<p><a class="btn primary" href="{u("scenes/children/")}#children-age-compare">小学生向けの年齢・人数で探す →</a></p>'
        '<p>4〜5歳のきょうだいも一緒に4人で遊ぶ場合は、'
        f'<a class="text-link" href="{u("scenes/family/")}#family-four-player">4〜12歳・家族4人・30分以内の比較</a>も利用できます。</p>'
        '<h3>1人で遊ぶ機会が多い場合</h3>'
        '<p>1人用ルールのある作品を選び、実際に買う版でソロプレイの仕様を確認してください。</p>'
        f'<p><a class="text-link" href="{u("scenes/solo/")}">1人対応の作品を比較する →</a></p>'
        '<p class="small">掲載の人数・時間・対象年齢は登録している版の参考情報です。'
        '年齢・人数だけで好みや遊びやすさを保証しません。'
        '価格・送料・在庫・到着予定日や版は変動するため、販売店で最終確認してください。'
        '作品詳細からの購入先リンクにはアフィリエイト広告が含まれる場合があります。</p>'
        '</section>'
    )
    schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "年齢・人数で比べるボードゲームのプレゼント候補",
        "itemListElement": [
            {"@type": "ListItem", "position": i+1,
             "url": canon("games/" + g["game_id"] + "/"), "name": g["title"]}
            for i, g in enumerate(g for _, games in selections for g in games)
        ],
    }, ensure_ascii=False)
    return shell(
        "ボードゲームのプレゼント｜4歳・5歳・小学生向けに年齢と人数で選ぶ",
        "クリスマス・誕生日のボードゲームプレゼントを4歳・5歳・6歳・8歳・10歳から比較。掲載作品の人数・遊び方・時間・対象年齢を見比べ、購入版・送料・在庫の確認点も紹介。",
        content, "guides/gift-board-games/",
        '<script type="application/ld+json">' + schema + '</script>'
    )
