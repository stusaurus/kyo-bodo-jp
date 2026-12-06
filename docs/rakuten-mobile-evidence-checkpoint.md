# 楽天：版違いとスマホ未確認を分ける
遊び方詳細の公開検査では、出版社の資料と掲載版の一致、実機での購入先の識別を別々に判断する。Saboteur の既存広告は PC 先の正規商品ページに SKU `treasure-village:saboteur1` と店舗内部 ID `10000232` を確認できるが、別のレガシースマホ先は検証環境で HTTP 503。2026-12-06、計測を通さず PC 先へ直接 iPhone User-Agent でアクセスし、HTTP 200・同一 SKU・JAN 4580215110030 を確認した。広告側の別スマホ先の実到達は未確認であり、503 だけで利用者全員のリンク切れとは判断しない。現行広告は触らず公開保留。
- [楽天市場商品検索API](https://webservice.rakuten.co.jp/documentation/ichiba-item-search) は `itemCode` の指定と `carrier=0`（PC）・`carrier=2`（スマートフォン）を区別。公式が返す `affiliateUrl` を使い、確認に必要なときだけ同一店舗SKUを各1回取得する。出力は身元の判定とステータスだけ。広告URL・秘密値は表示・保存・追跡しない。
- [楽天アフィリエイトガイドライン](https://affiliate.rakuten.co.jp/guideline/rule/) に従い、既存生成リンクのパラメータを付け替えない。URL先の認証情報や予期しないホストは判定対象外。実装は文書と検査ツールだけで、制作・静的公開・クリック計測・価格更新の仕組みには連結しない。
- 既存の環境変数 `RAKUTEN_APPLICATION_ID` / `RAKUTEN_ACCESS_KEY` / `RAKUTEN_AFFILIATE_ID` を使える承認済みの環境で `python scripts/probe_rakuten_mobile.py --item-code treasure-village:saboteur1 --title-evidence お邪魔者`。ない場合は未検証のまま止まる。二つのAPI結果が一致しても、出版社版とスマホ実結果、サイト内リンクを別途確認する。
- モックは、版違い・別店舗・トラッキング付きURLの伏字・503・二重配送先を検証する。それ自体を実購入導線や得点に使わない。
