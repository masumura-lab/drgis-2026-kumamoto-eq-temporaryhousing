# 令和8年熊本地震の建設型応急住宅団地

[災害復興GISデータアーカイブ](https://masumura-lab.jp/dr_gis/) のデータセットです。熊本県の**2026年12月4日現在**の発表と熊本市の公表資料をもとに、建設型応急住宅を整理しています。県公表分44団地・1,322戸に熊本市の3団地・50戸を加え、掲載合計は**47団地・1,372戸**です。うち完了は25団地・700戸です。整備は進行中のため、県の公表にあわせて更新します。

- 最新版のダウンロード：[Releases](../../releases/latest)
- ダッシュボード（地図・一覧）：https://masumura-lab.github.io/R08-Kumamoto-EQ-temporary-housing/
- ライセンス：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)
- 引用：このリポジトリの「Cite this repository」または Zenodo の DOI を使ってください
- 列の説明：[metadata.yml](metadata.yml)

## ファイル

| ファイル | 内容 |
| --- | --- |
| [data/sites.geojson](data/sites.geojson) | 45敷地の点（JGD2011）。複数市町分のある敷地は1点にまとめ、`estate_ids` に団地IDをセミコロン区切りで収録 |
| [data/estates.csv](data/estates.csv) | 団地一覧47行。所在地、構造、階数、戸数、着手日、入居時期、座標、出典 |
| [data/phases.csv](data/phases.csv) | 期別整備一覧59行。単一の整備区分は「一括」 |
| [data/municipality-summary.csv](data/municipality-summary.csv) | 県公表分の市町村別・小計、熊本市分、掲載合計 |

リリースには、4つをまとめた GeoPackage（`drgis-kumamoto2026-temporaryhousing.gpkg`）、WGS84 の GeoJSON、Excel でも開ける BOM 付き UTF-8 の CSV を添付します。リポジトリ内の CSV は UTF-8（BOM なし）です。日まで分かる日付は `YYYY-MM-DD`、日まで分からない入居予定は `move_in_period` に「2027年1月下旬」のように記録しています。`estate_id` で団地一覧と期別整備一覧を、`site_id` で団地一覧と敷地の点を結合できます。

## 市町村別・構造別グラフ

![市町村別・構造別の整備戸数と整備団地数](charts/municipality-by-structure.svg)

戸数は整備期ごとの構造で集計しています。熊本市分は市資料の表記に従い「プレハブ」に計上しています。市資料で材質や階数を確認できなかったため、階数は空欄です。団地数は県の市町別区分で数え、異なる構造を含む美里町の中央庁舎団地は「混在」に1団地として計上しています。中央庁舎の戸数は木造12戸、軽量鉄骨造22戸です。 [熊本市の入居者募集案内](https://www.city.kumamoto.jp/kiji00372491/index.html)

## 集計範囲と表記

- **集計範囲**　県資料の3市3町を小計とし、熊本市の3団地は市資料で補足して掲載合計に加えています。自宅敷地内への建設型応急住宅設置と賃貸型応急住宅は団地集計の対象外です。
- **完了**　完成した期の戸数を合算。完了団地数は1期以上が完成した団地を数える。入居済み戸数は集計対象外。
- **鏡わかあゆ（S01）**　同一敷地に八代市分60戸、氷川町分40戸。県の集計に従い2行で計上。 [熊本県の10月16日付報道資料](https://www.pref.kumamoto.jp/uploaded/attachment/320895.pdf#page=1)
- **博物館ネットワークセンター（S02）**　同一敷地に宇城市分42戸、氷川町分32戸。県の集計に従い2行で計上。 [熊本県の11月16日付報道資料](https://www.pref.kumamoto.jp/uploaded/attachment/322547.pdf#page=1)
- **敷地数**　同じ敷地IDを1か所として数えると、県公表分は44団地・42敷地、熊本市分を含む掲載分は47団地・45敷地です。
- **構造・階数・団地名**　県資料ではW＝木造、S＝軽量鉄骨造、MH＝ムービングハウス、1F＝1階建て、2F＝2階建てです。団地名には仮称を含みます。
- **入居開始・予定**　県または熊本市が公表した開始日・予定時期です。団地一覧の `move_in_text` の「～」は、複数期の最初と最後の入居開始日・予定時期を結んだものです。月の上旬・中旬・下旬は県資料の表現によります。
- **自宅敷地内への建設型応急住宅設置**　氷川町分（9月18日発表の初回着手分5戸）は設置場所が県の非公表のため、このデータには収録していません。 [熊本県の9月18日付報道資料](https://www.pref.kumamoto.jp/uploaded/attachment/319072.pdf)

### 熊本県公表の市町村別集計

| 市町村 | 整備団地数 | 整備戸数 | 完了団地数 | 完了戸数 |
| --- | ---: | ---: | ---: | ---: |
| 八代市 | 16 | 504 | 7 | 213 |
| 宇土市 | 3 | 90 | 2 | 62 |
| 宇城市 | 6 | 279 | 4 | 149 |
| 美里町 | 4 | 120 | 3 | 101 |
| 甲佐町 | 1 | 31 | 1 | 31 |
| 氷川町 | 14 | 298 | 5 | 94 |
| 県公表分 小計 | 44 | 1,322 | 22 | 650 |

### 熊本市分と掲載合計

| 区分 | 整備団地数 | 整備戸数 | 完了団地数 | 完了戸数 |
| --- | ---: | ---: | ---: | ---: |
| 熊本市 | 3 | 50 | 3 | 50 |
| 掲載合計 | 47 | 1,372 | 25 | 700 |

| 熊本市の団地 | 所在地 | 場所 | 整備戸数 |
| --- | --- | --- | ---: |
| 城南（塚原） | 熊本市南区城南町塚原81 | 塚原グラウンド | 20 |
| 城南（舞原） | 熊本市南区城南町舞原251 | 舞原第2団地隣接地 | 20 |
| 富合（平原） | 熊本市南区富合町平原67-1 | 富合屋外運動場 | 10 |

3団地の着手は2026年8月10日、入居開始は9月19日です。市は9月16日を建物工事完了検査日として公表し、10月13日の会見で50戸の整備完了を確認しています。完成日の欄は、完了検査日との区別のため空欄です。 [市の建設位置図](https://www.city.kumamoto.jp/kiji00372491/3_72491_515011_up_qo230a5x.pdf)・[8月10日市長会見](https://www.city.kumamoto.jp/sicho/kiji00372414/index.html)・[工事完了検査と入居開始の報道資料](https://www.city.kumamoto.jp/kiji00372764/3_72764_517462_up_q5y7cokz.pdf)・[10月13日市長会見](https://www.city.kumamoto.jp/sicho/kiji00373297/index.html)

## 出典と所在地の補足

- 熊本県住宅課の進捗ページ。所在地欄の各報道資料へのリンクを掲載。 [熊本県住宅課の進捗公表ページ](https://www.pref.kumamoto.jp/soshiki/117/275490.html)
- 熊本県 12月4日付報道資料。1ページに市町村別集計、2ページに全団地・全期の進捗。 [熊本県の12月4日付報道資料](https://www.pref.kumamoto.jp/uploaded/attachment/323491.pdf#page=1)
- 所在地は団地一覧に記載した県の個別報道資料と熊本市の建設位置図を参照。番地の区切りは半角ハイフンで統一。
- 小川駅西の「川尻」と小川北新田の地番は宇城市の広報でも確認。入居時期は12月4日付県資料に準拠。 [宇城市の広報](https://www.city.uki.kumamoto.jp/resource.php?e=43914400e7cfdee59b3668d3d14bee3de7780833155906af2991dccdf6c92200ffc42bf2acb3a9d26c1d4e0fb7999c2b#page=1)
- 下宮の地番は氷川町の募集案内でも確認。入居時期は12月4日付県資料に準拠。 [氷川町の募集案内](https://www.town.hikawa.kumamoto.jp/bousai/kiji0036904/index.html)

## 座標の読み方と出典

- 緯度・経度は JGD2011（EPSG:6668）の十進度です。地番一致は住所データ上の地点、施設代表点は公表資料と地図で照合した施設の目安です。町字代表点は敷地を特定できない場合の目安です。同じ敷地IDには同じ座標を使用しています。 [地理院地図の説明](https://maps.gsi.go.jp/help/howtouse.html)
- 地番座標は、デジタル庁の[アドレス・ベース・レジストリ](https://www.digital.go.jp/policies/base_registry_address)をもとに株式会社Geoloniaが作成した[Geolonia 住所データ v2](https://github.com/geolonia/japanese-addresses-v2)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)）を公表住所と突合し、小数第6位に丸めています。小字を補って地番が一意に一致した場合は明記しています。熊本市の城南（塚原）と城南（舞原）は地理院地図の地番一致地点、富合（平原）はGeoloniaとの地番一致地点を採用しています。
- 町字座標は[地理院地図](https://maps.gsi.go.jp/)（国土地理院）の住所検索結果を加工しています。公開CSVとGeoJSONでは、がめさん公園内・やまびこ公園内・乙女に町字代表点を使用しています。 [住所・座標の確認方法](https://maps.gsi.go.jp/help/intro/kinolist/2-jusho.html)・[国土地理院コンテンツ利用規約](https://www.gsi.go.jp/kikakuchousei/kikakuchousei40182.html)
- 学校敷地の代表点は [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)、工場敷地の代表点は [GeoNames](https://www.geonames.org/11191737/) に由来し、いずれもMapcartaを参照しています。各地点の出典は `coord_source_url` を参照してください。

## 作成について

公表資料の照合、表データの整理、座標の照合、GeoJSON・グラフ・READMEの作成にChatGPTを使用しました。
