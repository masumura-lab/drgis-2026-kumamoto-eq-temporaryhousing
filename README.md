# 令和8年熊本地震の建設型応急住宅団地

[災害復興GISデータアーカイブ](https://masumura-lab.jp/dr_gis/) のデータセットです。熊本県の**2026年12月28日現在**の発表と熊本市の公表資料をもとに、建設型応急住宅を整理しています。県公表分45団地・1,333戸に熊本市の3団地・50戸を加え、掲載合計は**48団地・1,383戸**です。うち完了は35団地・978戸です。整備は進行中のため、県の公表にあわせて更新します。

- 最新版のダウンロード：[Releases](../../releases/latest)
- ダッシュボード（地図・一覧）：https://masumura-lab.jp/dr_gis/dashboards/2026kumamoto/（GitHub Pages 版：https://masumura-lab.github.io/drgis-2026-kumamoto-eq-temporaryhousing/）
- ライセンス：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)
- DOI：[10.5281/zenodo.25074421](https://doi.org/10.5281/zenodo.25074421)（すべての版に共通）
- 引用：このリポジトリの「Cite this repository」または上の DOI を使ってください
- 列の説明：[metadata.yml](metadata.yml)

## ファイル

| ファイル | 内容 |
| --- | --- |
| [data/housing-sites.geojson](data/housing-sites.geojson) | 敷地の位置。46敷地のポイント（JGD2011）。属性は位置に関する列と施工状況（status）に絞り、戸数・構造・期別の進捗は `estate_ids` で団地一覧と結合して得る。複数市町分のある敷地は1つのポイントにまとめ、`estate_ids` に団地IDをセミコロン区切りで収録 |
| [data/housing-sites.csv](data/housing-sites.csv) | 団地一覧48行。所在地、構造、階数、戸数、着手日、入居時期、座標、出典 |
| [data/construction-phases.csv](data/construction-phases.csv) | 期別整備一覧60行。単一の整備区分は「一括」 |
| [data/municipality-summary.csv](data/municipality-summary.csv) | 県公表分の市町村別・小計、熊本市分、掲載合計 |

リリースには、4つをまとめた GeoPackage（`drgis-2026-kumamoto-eq-temporaryhousing.gpkg`）、WGS84 の GeoJSON、Excel でも開ける BOM 付き UTF-8 の CSV を添付します。リポジトリ内の CSV は UTF-8（BOM なし）です。日まで分かる日付は `YYYY-MM-DD`、日まで分からない入居予定は `move_in_period` に「2027年1月下旬」のように記録しています。`estate_id` で団地一覧と期別整備一覧を、`site_id` で団地一覧と敷地の位置を結合できます。

どの表にも、ほかの災害の仮設住宅データと結合できるよう、アーカイブ共通の列 `event`（災害コード）・`disaster_name`（災害名）・`prefecture`（都道府県）を入れています。`completion_date` は全期完成した団地の最後の期の完成日、`provision_end`（供与終了時期）は未公表のため空欄です。

## 市町村別・構造別グラフ

![市町村別・構造別の整備戸数と整備団地数](charts/municipality-by-structure.svg)

戸数は整備期ごとの構造で集計しています。熊本市分は市資料の表記に従い「プレハブ」に計上しています。市資料で材質や階数を確認できなかったため、階数は空欄です。団地数は県の市町別区分で数え、異なる構造を含む美里町の中央庁舎団地は「混在」に1団地として計上しています。中央庁舎の戸数は木造12戸、軽量鉄骨造22戸です。 [熊本市の入居者募集案内](https://www.city.kumamoto.jp/kiji00372491/index.html)

## 集計範囲と表記

- **集計範囲**　県資料の3市3町を小計とし、熊本市の3団地は市資料で補足して掲載合計に加えています。自宅敷地内への建設型応急住宅設置と賃貸型応急住宅は団地集計の対象外です。
- **完了**　完成した期の戸数を合算。完了団地数は1期以上が完成した団地を数える。入居済み戸数は集計対象外。
- **鏡わかあゆ（S01）**　同一敷地に八代市分60戸、氷川町分40戸。県の集計に従い2行で計上。 [熊本県の10月16日付報道資料](https://www.pref.kumamoto.jp/uploaded/attachment/320895.pdf#page=1)
- **豊福（S02）**　県の12月21日付までの資料では「（仮称）博物館ネットワークセンター」。同一敷地に宇城市分42戸、氷川町分32戸。県の集計に従い2行で計上。戸数配分は両市町の協議により変更され、宇城市分は第1期のみ（42戸）、氷川町分は第1期4戸と第2期28戸。 [熊本県の11月16日付報道資料](https://www.pref.kumamoto.jp/uploaded/attachment/322547.pdf#page=1)、[12月25日付報道資料（12月28日差し替え）](https://www.pref.kumamoto.jp/uploaded/attachment/325061.pdf#page=1)
- **敷地数**　同じ敷地IDを1か所として数えると、県公表分は45団地・43敷地、熊本市分を含む掲載分は48団地・46敷地です。
- **構造・階数・団地名**　県資料ではW＝木造、S＝軽量鉄骨造、MH＝ムービングハウス、1F＝1階建て、2F＝2階建てです。団地名には仮称を含みます。
- **入居開始・予定**　県または熊本市が公表した開始日・予定時期です。団地一覧の `move_in_text` の「～」は、複数期の最初と最後の入居開始日・予定時期を結んだものです。月の上旬・中旬・下旬は県資料の表現によります。
- **自宅敷地内への建設型応急住宅設置**　設置場所が非公表のため、このデータには収録していません。県は11月27日の第8回復旧・復興本部会議資料で、6自治体・計190戸（完成16戸、年内完成予定54戸、2027年完成予定120戸）を2027年2月までを目途に随時設置するとしています。自治体名と市町村別の戸数は公表されていません。県の制度の対象は災害救助法が適用された20市町村で、救助実施市の熊本市は市が別に受け付けています [県の制度案内](https://www.pref.kumamoto.jp/soshiki/27/278285.html)。 [第8回復旧・復興本部会議資料](https://www.pref.kumamoto.jp/uploaded/life/285654_922183_misc.pdf#page=4)
  - 市町村別に判明している状況（12月11日確認）：氷川町は9月18日に初回分5戸の設置工事に着手しました [熊本県の9月18日付報道資料](https://www.pref.kumamoto.jp/uploaded/attachment/319072.pdf)。宇土市は設置済みで、12月9日の報道では氷川町と宇土市の計24戸が設置済みとされています [RKK熊本放送の報道](https://newsdig.tbs.co.jp/articles/rkk/3146231)。八代市は3回の募集（9月1日〜25日、10月16日〜30日、11月5日〜13日）で計143件の申し込みを受け、うち140件（359人）を県へ申請中です。12月11日時点で24件（75人）が着工済み、入居は0世帯です [八代市の12月11日の会議資料](https://www.city.yatsushiro.lg.jp/kiji00327291/3_27291_163370_up_24x8sp30.pdf)。宇城市は申請を受け付けていますが、設置の実績は確認できていません。熊本市は市独自に申し込みを受け付けており、県の190戸に含まれるかは明示されていません。

### 熊本県公表の市町村別集計

| 市町村 | 整備団地数 | 整備戸数 | 完了団地数 | 完了戸数 |
| --- | ---: | ---: | ---: | ---: |
| 八代市 | 16 | 504 | 9 | 292 |
| 宇土市 | 4 | 101 | 3 | 90 |
| 宇城市 | 6 | 279 | 5 | 233 |
| 美里町 | 4 | 120 | 4 | 120 |
| 甲佐町 | 1 | 31 | 1 | 31 |
| 氷川町 | 14 | 298 | 10 | 162 |
| 県公表分 小計 | 45 | 1,333 | 32 | 928 |

### 熊本市分と掲載合計

| 区分 | 整備団地数 | 整備戸数 | 完了団地数 | 完了戸数 |
| --- | ---: | ---: | ---: | ---: |
| 熊本市 | 3 | 50 | 3 | 50 |
| 掲載合計 | 48 | 1,383 | 35 | 978 |

| 熊本市の団地 | 所在地 | 場所 | 整備戸数 |
| --- | --- | --- | ---: |
| 城南（塚原） | 熊本市南区城南町塚原81 | 塚原グラウンド | 20 |
| 城南（舞原） | 熊本市南区城南町舞原251 | 舞原第2団地隣接地 | 20 |
| 富合（平原） | 熊本市南区富合町平原67-1 | 富合屋外運動場 | 10 |

3団地の着手は2026年8月10日、入居開始は9月19日です。市は9月16日を建物工事完了検査日として公表し、10月13日の会見で50戸の整備完了を確認しています。完成日の欄は、完了検査日との区別のため空欄です。 [市の建設位置図](https://www.city.kumamoto.jp/kiji00372491/3_72491_515011_up_qo230a5x.pdf)・[8月10日市長会見](https://www.city.kumamoto.jp/sicho/kiji00372414/index.html)・[工事完了検査と入居開始の報道資料](https://www.city.kumamoto.jp/kiji00372764/3_72764_517462_up_q5y7cokz.pdf)・[10月13日市長会見](https://www.city.kumamoto.jp/sicho/kiji00373297/index.html)

## 出典と所在地の補足

- 熊本県住宅課の進捗ページ。所在地欄の各報道資料へのリンクを掲載。 [熊本県住宅課の進捗公表ページ](https://www.pref.kumamoto.jp/soshiki/117/275490.html)
- 熊本県 12月28日付報道資料。1ページに市町村別集計、2ページに全団地・全期の進捗。 [熊本県の12月28日付報道資料](https://www.pref.kumamoto.jp/uploaded/attachment/325052.pdf#page=1)
- 所在地は団地一覧に記載した県の個別報道資料と熊本市の建設位置図を参照。番地の区切りは半角ハイフンで統一。
- 小川駅西の「川尻」と小川北新田の地番は宇城市の広報でも確認。入居時期は12月28日付県資料に準拠。 [宇城市の広報](https://www.city.uki.kumamoto.jp/resource.php?e=43914400e7cfdee59b3668d3d14bee3de7780833155906af2991dccdf6c92200ffc42bf2acb3a9d26c1d4e0fb7999c2b#page=1)
- 下宮の地番は氷川町の募集案内でも確認。入居時期は12月28日付県資料に準拠。 [氷川町の募集案内](https://www.town.hikawa.kumamoto.jp/bousai/kiji0036904/index.html)

## 座標の読み方と出典

- 緯度・経度は JGD2011（EPSG:6668）の十進度です。地番一致は住所データ上の地点です。街区代表点・町字代表点は敷地を特定できない場合の目安です。同じ敷地IDには同じ座標を使用しています。 [地理院地図の説明](https://maps.gsi.go.jp/help/howtouse.html)
- 地番座標は、デジタル庁の[アドレス・ベース・レジストリ](https://www.digital.go.jp/policies/base_registry_address)をもとに株式会社Geoloniaが作成した[Geolonia 住所データ v2](https://github.com/geolonia/japanese-addresses-v2)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)）を公表住所と突合し、小数第6位に丸めています。小字を補って地番が一意に一致した場合は明記しています。熊本市の城南（塚原）と城南（舞原）、八代市の鏡わかあゆは地理院地図の地番一致地点、富合（平原）はGeoloniaとの地番一致地点を採用しています。
- 町字代表点は、[地理院地図](https://maps.gsi.go.jp/)（国土地理院）の住所検索結果、またはGeolonia 住所データ v2 の町字の代表点を加工したものです。毘舎丸・植柳上・海士江・古城町・がめさん公園内・やまびこ公園内・西宮町・南段原・乙女・新村の10団地で使用しています。 [住所・座標の確認方法](https://maps.gsi.go.jp/help/intro/kinolist/2-jusho.html)・[国土地理院コンテンツ利用規約](https://www.gsi.go.jp/kikakuchousei/kikakuchousei40182.html)
- 街区代表点は、地理院地図の住所検索で街区（「〇番」）まで一致した地点で、三楽町（D16）で使用しています。各地点の出典は `coord_source_url` を参照してください。

## 作成について

公表資料の照合、表データの整理、座標の照合、GeoJSON・グラフ・ダッシュボード・READMEの初版作成にChatGPT（OpenAI）を使用しました。災害復興GISデータアーカイブの形式への移行（列名・データ構造の整理、metadata.yml などの作成、ダッシュボードの改修、READMEの改訂）と、2026年12月以降の定期更新にはClaude（Anthropic）を使用しています。いずれも作成者が内容を確認しています。

<!-- drgis:metadata:start -->
<!-- この範囲は metadata.yml から自動生成されます。直接編集せず、metadata.yml を直して `drgis.py meta` を実行してください。 -->

## データの概要

令和8年熊本地震で整備された建設型応急住宅（いわゆる仮設住宅）の団地について、熊本県と熊本市の公表資料をもとに、所在地・構造・戸数・着手日・入居時期・進捗を整理したデータです。

県公表分45団地・1,333戸に熊本市の3団地・50戸を加え、48団地・1,383戸（うち完了35団地・978戸）を収録しています（2026年12月28日時点）。

団地の位置（46敷地のポイント）、団地一覧、期別の整備一覧、市町村別集計の4つで構成します。整備は進行中のため、県の公表にあわせて更新します。

| 項目 | 内容 |
|---|---|
| 対象災害 | 熊本地震（2026年） |
| 対象地域 | 八代市、宇土市、宇城市、美里町、甲佐町、氷川町、熊本市 |
| 対象時期 | 2026- |
| 座標系（正本・GeoPackage） | EPSG:6668（GeoJSON は EPSG:4326） |
| 版 | 1.3.0 |
| 作成者 | 益邑明伸（工学院大学） |
| ライセンス | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja) |
| DOI | [10.5281/zenodo.25074421](https://doi.org/10.5281/zenodo.25074421) |

### ファイル

| ファイル | 内容 | ジオメトリ |
|---|---|---|
| `drgis-2026-kumamoto-eq-temporaryhousing.gpkg` のレイヤー `housing_sites_points` / `drgis-2026-kumamoto-eq-temporaryhousing_housing_sites_points.geojson` | 敷地の位置 | Point |
| `drgis-2026-kumamoto-eq-temporaryhousing.gpkg` のテーブル `housing_sites` / `drgis-2026-kumamoto-eq-temporaryhousing_housing_sites.csv` | 団地一覧 | 表（CSV） |
| `drgis-2026-kumamoto-eq-temporaryhousing.gpkg` のテーブル `construction_phases` / `drgis-2026-kumamoto-eq-temporaryhousing_construction_phases.csv` | 期別整備一覧 | 表（CSV） |
| `drgis-2026-kumamoto-eq-temporaryhousing.gpkg` のテーブル `municipality_summary` / `drgis-2026-kumamoto-eq-temporaryhousing_municipality_summary.csv` | 市町村別集計 | 表（CSV） |

## 元のデータ（出典資料）

- 熊本県土木部建築住宅局住宅課「令和8年熊本地震に係る建設型応急住宅の進捗状況」（報道資料、2026年12月28日付ほか各回） https://www.pref.kumamoto.jp/soshiki/117/275490.html
- 熊本県 2026年12月28日付報道資料（市町村別集計・団地別の期別進捗） https://www.pref.kumamoto.jp/uploaded/attachment/325052.pdf
- 熊本市「応急仮設住宅（建設型）の入居者募集」および建設位置図 https://www.city.kumamoto.jp/kiji00372491/index.html
- 熊本市 工事完了検査と入居開始の報道資料 https://www.city.kumamoto.jp/kiji00372764/index.html
- 熊本県「第8回 令和8年熊本地震復旧・復興本部会議資料」（2026年11月27日、自宅敷地内への建設型応急住宅の整備見込み） https://www.pref.kumamoto.jp/uploaded/life/285654_922183_misc.pdf
- 熊本県「【令和8年熊本地震】自宅敷地内への建設型応急住宅について」（制度の案内・対象市町村） https://www.pref.kumamoto.jp/soshiki/27/278285.html
- 熊本県 2026年9月18日付報道資料（氷川町の自宅敷地内への建設型応急住宅の着手） https://www.pref.kumamoto.jp/uploaded/attachment/319072.pdf
- 八代市 災害対策本部会議資料（2026年12月11日、自宅敷地内への建設型応急住宅の募集・着工状況） https://www.city.yatsushiro.lg.jp/kiji00327291/3_27291_163370_up_24x8sp30.pdf
- RKK熊本放送（TBS NEWS DIG）「自宅敷地内での『庭先仮設』相談300件超 設置は24戸だけ」（2026年12月9日） https://newsdig.tbs.co.jp/articles/rkk/3146231
- 株式会社Geolonia「Geolonia 住所データ v2」（デジタル庁 アドレス・ベース・レジストリをもとに作成、CC BY 4.0） https://github.com/geolonia/japanese-addresses-v2
- 国土地理院「地理院地図」住所検索 https://maps.gsi.go.jp/

## データ作成方法

熊本県の報道資料（市町村別集計と団地別の期別進捗）と、各団地の所在地を示す県の個別報道資料、熊本市の公表資料を照合して表に整理した。

団地の所在地は、Geolonia 住所データ v2 の地番、または地理院地図の住所検索と突合して地番まで一致した地点（地番一致）を採用し、地番まで一致しない場合は地理院地図の住所検索による街区または町字の代表点を用いた。OpenStreetMap など ODbL のデータは使っていない。

県資料の市町村別の整備・完了の団地数・戸数と、期別明細から計算した値が一致することを確認している。

公表資料の照合、表の整理、座標の照合の初版作成には ChatGPT（OpenAI）を、アーカイブ形式への移行と定期更新には Claude（Anthropic）を使用し、作成者が確認した。

### 精度・利用上の注意

座標は敷地の代表点であり、敷地の範囲や住戸の位置を示すものではない。coord_precision が「町字代表点」の10か所は敷地を特定できていないため、ポイントが民有地などに落ちる場合がある。

入居開始・予定は県・市の公表値で、日まで分からないものは「2027年1月下旬」のような表現のまま move_in_period に記録した。

熊本市分の完成日は、建物工事完了検査日と区別するため空欄とした。

自宅敷地内への建設型応急住宅（いわゆる庭先仮設）は、設置場所が非公表のため収録していない。県は2026年11月27日の第8回令和8年熊本地震復旧・復興本部会議資料で、6自治体・計190戸（完成16戸、年内完成予定54戸、2027年完成予定120戸）を2027年2月までを目途に随時設置するとしている。自治体名と市町村別の戸数は公表されていない。県の制度の対象は災害救助法が適用された20市町村で、救助実施市の熊本市は市が別に受け付けている。

市町村別に判明している状況（2026年12月11日確認）：氷川町は2026年9月18日に初回分5戸の設置工事に着手（県報道資料）。宇土市は設置済み（2026年12月9日のRKK熊本放送の報道で、氷川町と宇土市の計24戸が設置済み）。八代市は3回の募集（2026年9月1日〜25日、10月16日〜30日、11月5日〜13日）で計143件の申し込みを受け、うち140件（359人）を県へ申請中。2026年12月11日時点で24件（75人）が着工済み、入居は0世帯（市の災害対策本部会議資料）。宇城市は申請を受け付けているが、設置の実績は確認できていない。熊本市は市独自に申し込みを受け付けており、県の190戸に含まれるかは明示されていない。

賃貸型応急住宅（みなし仮設）は対象外。

## 属性の定義

### 表「団地一覧」（`housing_sites`）の列

1行が1団地。同じ敷地に複数市町分がある場合は県の集計に従い市町ごとに別の行とする

行を一意に識別する列：`estate_id`

| 列名 | 型 | 説明 |
|---|---|---|
| `estate_id` | 文字列 | 団地ID（この一覧での照合用） |
| `event` | 文字列 | 災害コード（アーカイブ共通。2026-kumamoto-eq） |
| `disaster_name` | 文字列 | 災害名 |
| `prefecture` | 文字列 | 都道府県 |
| `municipality` | 文字列 | 集計上の市町村 |
| `name` | 文字列 | 団地名（仮称を含む） |
| `scope` | 文字列 | 集計区分（県集計対象 / 熊本市資料） |
| `site_id` | 文字列 | 敷地ID。housing-sites.geojson（敷地の位置）と結合できる |
| `location_municipality` | 文字列 | 所在地の市町村 |
| `address` | 文字列 | 所在地 |
| `facility` | 文字列 | 敷地となった施設（熊本市分のみ） |
| `units` | 整数 | 整備戸数（単位：戸） |
| `units_completed` | 整数 | 完了戸数（完成した期の戸数の合計）（単位：戸） |
| `n_phases` | 整数 | 整備期の数 |
| `structure` | 文字列 | 構造（複数はセミコロン区切り） |
| `floors` | 文字列 | 階数（複数はセミコロン区切り。熊本市分は空欄） |
| `start_date` | 日付 | 初回着手日 |
| `move_in_text` | 文字列 | 入居開始・予定（表示用。複数期は最初と最後を「～」で結ぶ。日付は phases を参照） |
| `completion_date` | 日付 | 完成日（全期完成した団地の最後の期の完成日。未完成・熊本市分は空欄） |
| `provision_end` | 文字列 | 供与終了時期（未公表のため現在は空欄） |
| `status` | 文字列 | 施工状況（全期完成 / 一部完成 / 整備中。工程は phases を参照） |
| `status_note` | 文字列 | 施工状況の補足 |
| `lat` | 数値 | 緯度（JGD2011、十進度） |
| `lon` | 数値 | 経度（JGD2011、十進度） |
| `coord_precision` | 文字列 | 座標の精度（地番一致 / 街区代表点 / 町字代表点） |
| `coord_note` | 文字列 | 座標についての補足 |
| `as_of` | 日付 | 集計基準日 |
| `progress_source_url` | URL | 進捗の出典 |
| `address_source_url` | URL | 所在地の出典 |
| `address_source_url_2` | URL | 所在地の補足資料 |
| `coord_source_url` | URL | 座標の出典 |
| `map_url` | URL | 地理院地図で位置を表示するURL |

### 表「期別整備一覧」（`construction_phases`）の列

1行が1団地の1整備期。単一の整備区分は「一括」

行を一意に識別する列：`estate_id`、`phase`

| 列名 | 型 | 説明 |
|---|---|---|
| `estate_id` | 文字列 | 団地ID |
| `event` | 文字列 | 災害コード（アーカイブ共通。2026-kumamoto-eq） |
| `disaster_name` | 文字列 | 災害名 |
| `prefecture` | 文字列 | 都道府県 |
| `municipality` | 文字列 | 集計上の市町村 |
| `name` | 文字列 | 団地名 |
| `phase` | 文字列 | 整備期（一括 / 第1期 / 第2期 …） |
| `units` | 整数 | 整備戸数（単位：戸） |
| `units_completed` | 整数 | 完了戸数（単位：戸） |
| `structure` | 文字列 | 構造 |
| `floors` | 文字列 | 階数（複数はセミコロン区切り） |
| `start_date` | 日付 | 着手日 |
| `move_in_date` | 日付 | 入居開始日・予定日（日まで公表されている場合） |
| `move_in_period` | 文字列 | 入居予定時期（日まで公表されていない場合。例：2027年1月下旬） |
| `move_in_type` | 文字列 | 入居欄の区分（入居開始 / 予定 / 基準日以前の記載日） |
| `completion_date` | 日付 | 完成日（熊本市分は空欄） |
| `provision_end` | 文字列 | 供与終了時期（未公表のため現在は空欄） |
| `stage` | 文字列 | 施工状況（完成 / 本体工事 / 内装工事 / 外構工事 / 基礎工事 / 整地工事 / 地盤改良工事） |
| `stage_note` | 文字列 | 施工状況の補足 |
| `as_of` | 日付 | 集計基準日 |
| `progress_source_url` | URL | 進捗の出典 |

### 表「市町村別集計」（`municipality_summary`）の列

行を一意に識別する列：`municipality`

| 列名 | 型 | 説明 |
|---|---|---|
| `municipality` | 文字列 | 市町村または集計行の名前 |
| `row_type` | 文字列 | 行の種類（municipality / subtotal_pref / city_source / total） |
| `estates` | 整数 | 整備団地数 |
| `units` | 整数 | 整備戸数（単位：戸） |
| `estates_completed` | 整数 | 完了団地数（1期以上が完成した団地） |
| `units_completed` | 整数 | 完了戸数（単位：戸） |
| `as_of` | 日付 | 集計基準日 |
| `check_note` | 文字列 | 県公表値との照合結果 |

### 敷地の位置（`housing_sites_points`）の属性

| 列名 | 型 | 説明 |
|---|---|---|
| `site_id` | 文字列 | 敷地ID。同じ敷地に複数市町分の団地がある場合は S で始まる（S01、S02） |
| `name` | 文字列 | 敷地名（団地名。仮称を含む） |
| `facility` | 文字列 | 敷地となった施設（熊本市分のみ） |
| `location_municipality` | 文字列 | 所在地の市町村 |
| `address` | 文字列 | 所在地（公表資料による。番地の区切りは半角ハイフン） |
| `estate_ids` | 文字列 | この敷地にある団地のID（複数はセミコロン区切り）。housing-sites.csv（団地一覧）の estate_id と結合すると、戸数・構造・進捗が得られる |
| `event` | 文字列 | 災害コード（アーカイブ共通。2026-kumamoto-eq） |
| `disaster_name` | 文字列 | 災害名 |
| `prefecture` | 文字列 | 都道府県 |
| `status` | 文字列 | 施工状況（敷地内の団地の status をまとめたもの。全団地が同じならその値、異なる場合は 一部完成） |
| `completion_date` | 日付 | 完成日（敷地内の全団地が全期完成した場合の最後の完成日。未完成・熊本市分は空欄） |
| `provision_end` | 文字列 | 供与終了時期（未公表のため現在は空欄） |
| `coord_precision` | 文字列 | 座標の精度（地番一致 / 街区代表点 / 町字代表点） |
| `coord_note` | 文字列 | 座標についての補足 |
| `as_of` | 日付 | 集計基準日 |
| `coord_source_url` | URL | 座標の出典 |
| `map_url` | URL | 地理院地図で位置を表示するURL |

## 関連情報

- 地図：[令和8年熊本地震の建設型応急住宅団地（ダッシュボード）](https://masumura-lab.jp/dr_gis/dashboards/2026kumamoto/)
- 文献：NHKニュース「熊本 地震で全壊した住宅の敷地にトレーラーハウスの仮設住宅」（2026年12月15日、関連する報道） https://news.web.nhk/newsweb/na/nd-20261215de92091

## 引用

出典として「災害復興GISデータアーカイブ」と記載してください。論文等では CITATION.cff（GitHub の「Cite this repository」）または DOI を使ってください。

<!-- drgis:metadata:end -->
