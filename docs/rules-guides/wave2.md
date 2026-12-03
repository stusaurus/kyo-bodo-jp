# 遊び方詳細：第2弾（公開前の検証記録）

対象は独立した「遊び方詳細」だけ。作品紹介では既存の1分ルール直後に詳説リンクを追加する。商品画像、本文、購入導線、診断、公開済み第1弾の詳説は維持。試遊、公式カード・タイル画像の複製、購入リンクの追加は行わない。

| 作品 | 初見で理解してほしい一手 | 一次資料 |
| --- | --- | --- |
| SCOUT | 場の左端の5を取り、元の手札の順番を変えず4と6の間へ。スカウト＆ショーなら、3枚の連番で残り場札2枚に勝つ。2人用は別の手順として説明。 | [オインクゲームズ公式（日本語）](https://oinkgames.com/ja/games/analog/scout/)、[同社発行の説明書 v1.1（英語・第三者所蔵）](https://www.spellenlab.be/media/files/1d561cfec1ecc15102c0ce63d653de7cf40f34cc.pdf) |
| ラブレター | 同じ手札で、兵士ですぐ相手を当てるか、道化で先に確かめるか。日本語第2版の基本16枚のみ。 | [アークライトの日本語第2版](https://arclightgames.jp/product/246loveletter/)、[アークライトの遊び方動画](https://www.youtube.com/watch?v=nBbh4jXE_UU) |
| ナインタイル | 同じ表でも裏が違う2枚を区別し、左上と中央を入れ替えて7／9→9／9にする。 | [オインクゲームズの通常版](https://oinkgames.com/ja/games/analog/nine-tiles/)、[作品解説](https://note.com/oinkgames/n/n2745a263dd47)、[通常版公式動画](https://www.youtube.com/watch?v=NgQOYDlHL8k) |

ナインタイルは通常版の勝敗条件（表向き4枚、裏向き2枚）まで公式の通常版説明書で直接照合できていない。掲載候補は実装済みだが、この一次確認までは**公開保留**。別作品『ナインタイル エクストリーム』の文書だけで通常版の全項目を確定させない。

## 再現手順

- `PYTHONPATH=<pytest環境> python -m pytest -q`、`python scripts/build_site.py`、`python scripts/generate_seo_files.py`、`python scripts/validate_site.py`。
- `ENGINE=chromium node scripts/check_rules_guides.cjs` と `ENGINE=webkit node scripts/check_rules_guides.cjs`。320／390／1440pxで作品紹介→詳説→44pxの実例リンク→作品紹介、横はみ出し、JSエラー、H1、canonical、詳説内に購入リンクや試遊操作がないことを確認。
- `node scripts/measure_rules_guides.cjs <main/site> <candidate/site> scout love-letter nine-tiles`。390px・各3回のコールドナビゲーション、1.6 Mbps／120 ms、GA送信は遮断。新規URLのため旧版との同ページ比較はしない。ローカル計測であり、端末や本番回線の実測ではない。
- 公開中の楽天データを同一の一時入力に使用し、両ビルドで同一の非送信用GA設定を指定して比較。新しい詳説リンクを除いた対象商品ページと既存の100商品保護、共通CSS・analytics.js・楽天キャッシュの完全一致を確認。

## 検証結果

- 静的検証は128 URL、pytestは301件と12サブテストが合格。ブラウザの実動確認は、既存3作品を含む6作品・2エンジン・3幅の計36条件が合格。
- 390pxのローカル計測中央値：SCOUTは初回描画636ms／72,889バイト、ラブレターは628ms／72,363バイト、ナインタイルは612ms／76,622バイト（バイト数は展開後の対象レスポンス合計）。
- 楽天データを含む比較で対象3作品の購入リンク各5本を維持。差分は新規詳説3ページ、既存商品ページ3つの詳説リンク、サイトマップだけだった。

この文書・台帳の対象は実装とローカル品質検証。作品別の採点承認、リモートCI、一般公開は別工程。
