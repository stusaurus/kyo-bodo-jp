"""Optional 2-player shortlist using published specs and explicitly labeled editorial difficulty, never rankings."""
from html import escape


def format_play_time(game):
    """Show one duration as one value, without misleading 15〜15分 ranges."""
    lower = int(game["play_time_min"])
    upper = int(game["play_time_max"])
    return f"{lower}分" if lower == upper else f"{lower}〜{upper}分"


def render_two_player_quick_filter(games, url, asset_url, player_label, supports_players):
    eligible = [g for g in games if supports_players(g, 2)]
    if not eligible:
        return ""
    # Place one factual two-person-format example among the initially visible
    # three, without changing which of the entire catalog can be filtered.
    # The selection is first in catalog order, never a popularity ranking.
    first_two = next((g for g in eligible
                      if g["players_min"] == g["players_max"] == 2), None)
    if first_two is not None:
        eligible = [first_two] + [g for g in eligible if g is not first_two]
    rows = []
    for i, g in enumerate(eligible):
        time = int(g["play_time_max"])
        age = int(g["age"])
        if time <= 0 or age < 0:
            continue
        title = escape(str(g["title"]), quote=True)
        gid = escape(str(g["game_id"]), quote=True)
        label = escape(str(player_label(g)), quote=True)
        format_label = ("掲載人数が2人だけ · "
                        if g["players_min"] == g["players_max"] == 2 else "")
        beginner = int(g["difficulty"]) <= 2 and int(g["beginner"]) >= 4
        rows.append(
            f'<li data-two-game data-time-max="{time}" data-min-age="{age}"'
            f' data-cooperative="{1 if g["cooperative"] else 0}"'
            f' data-beginner="{1 if beginner else 0}"'
            f'{" hidden" if i >= 3 else ""}>'
            f'<a data-track="game_detail_click" data-source="two_player_quick"'
            f' data-game-id="{gid}" href="{escape(url("games/" + g["game_id"] + "/"), quote=True)}">'
            f'<strong>{title}</strong><span>{label} · {format_label}'
            f'{format_play_time(g)} · 対象{age}歳〜 · '
            f'{"協力" if g["cooperative"] else "非協力"}'
            f'{" · 初心者向け（編集評価）" if beginner else ""}</span></a></li>'
        )
    if not rows:
        return ""
    choices = (
        ("minutes", "遊べる時間", (("0", "指定なし"), ("15", "15分以内"), ("20", "20分以内"), ("30", "30分以内"), ("60", "60分以内"))),
        ("style", "遊び方", (("any", "どちらでも"), ("versus", "対戦するゲーム"), ("cooperative", "協力するゲーム"))),
        ("experience", "ルールの難しさ", (("any", "指定なし"), ("beginner", "初心者向け"))),
        ("age", "一番小さい人の年齢", (("0", "指定なし"),) + tuple((str(age), f"{age}歳") for age in sorted(set(range(4, 15)) | {int(g["age"]) for g in eligible if int(g["age"]) > 0}))),
    )
    filters = []
    for name, legend, options in choices:
        opts = "".join(
            f'<label class="two-quick-option"><input type="radio" name="{name}"'
            f' value="{value}"{" checked" if i == 0 else ""}><span>{escape(label)}</span></label>'
            for i, (value, label) in enumerate(options)
        )
        filters.append(f'<fieldset><legend>{legend}</legend><div class="two-quick-options">{opts}</div></fieldset>')
    return (
        '<section id="two-player-quick-filter" class="two-player-quick" data-two-player-quick-filter'
        ' aria-labelledby="two-player-quick-title">'
        '<div class="eyebrow">CHOOSE BY YOUR CONDITIONS</div>'
        '<h2 id="two-player-quick-title">2人で遊ぶ、条件から3本を見つける</h2>'
        '<p>掲載カタログの2人対応' + str(len(rows)) + '本から、時間・遊び方・年齢・ルールの難しさで絞ります。'
        '人数・所要時間上限・対象年齢は掲載仕様で判定。初心者向けは当サイトの編集評価（難しさ5段階中2以下、初心者向け評価4以上）です。実遊レビューやメーカー公認の難易度ではありません。'
        '人気・優劣・購入可能性の順位ではありません。</p>'
        '<form aria-label="2人用ゲームの簡単な絞り込み">' + "".join(filters) + '</form>'
        '<p class="two-quick-count" data-two-quick-count role="status" aria-live="polite">'
        '条件を選ぶと候補が絞られます。下の一覧からも全候補を確認できます。</p>'
        '<p class="two-quick-empty" data-two-quick-empty hidden>'
        '条件を広げるか、掲載されている全候補をご覧ください。</p>'
        '<ul class="two-quick-results" id="two-quick-results">' + "".join(rows) + '</ul>'
        '<button type="button" class="btn" data-two-quick-more aria-controls="two-quick-results" hidden>一致する候補をすべて見る</button>'
        '<p><a class="text-link" href="#two-player-format-title">2人専用の候補を先に見る →</a> ' +
        '<a class="text-link" href="#two-player-choices">遊び方の詳しい比較を見る →</a></p>'
        '</section>'
        '<script defer src="' + escape(asset_url("two-player-quick-filter.js"), quote=True) + '"></script>'
    )
