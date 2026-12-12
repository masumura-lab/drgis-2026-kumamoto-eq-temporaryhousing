#!/usr/bin/env python3
"""団地一覧（data/housing-sites.csv）から、敷地の位置（data/housing-sites.geojson）を作り直す。

地図エディタ（drgis-editor）などで CSV を直したときに、PR 上の Actions（drgis-workflows）が実行する。
手元では `python scripts/derive.py` で実行できる（`--check` は一致の確認だけ）。

- 1つの敷地（site_id）に1点。位置・名称・所在地などは敷地内の最初の団地の値を使う
- estate_ids：敷地内の団地のID（セミコロン区切り）
- status：敷地内の団地の status が全て同じならその値、異なれば「一部完成」
- completion_date：敷地内の全団地が全期完成なら最後の完成日、それ以外は空欄
- 市町村別集計（municipality-summary.csv）は県公表値との照合を含むため、ここでは作り直さない
"""
from __future__ import annotations

import csv
import json
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "housing-sites.csv"
GEOJSON_PATH = ROOT / "data" / "housing-sites.geojson"

# ---- データセットごとの設定 ----
LAYER_NAME = "sites"
PROPS = ["site_id", "name", "facility", "location_municipality", "address", "estate_ids",
         "event", "disaster_name", "prefecture", "status", "completion_date", "provision_end",
         "coord_precision", "coord_note", "as_of", "coord_source_url", "map_url"]
ALIASES: dict[str, str] = {}      # GeoJSON の列名 → CSV の列名（名前が違う場合）
COMPACT = False                   # True: 区切りの空白なし（1行1地物は同じ）
# ------------------------------
DONE = "全期完成"
PARTIAL = "一部完成"


def num(s: str):
    v = float(s)
    return int(v) if v.is_integer() and "." not in s else v


def build(rows: list[dict]) -> str:
    sites: OrderedDict[str, list[dict]] = OrderedDict()
    for r in rows:
        sites.setdefault(r["site_id"], []).append(r)
    features = []
    for site_id, rs in sites.items():
        first = rs[0]
        statuses = {r["status"] for r in rs}
        props = {}
        for p in PROPS:
            if p == "estate_ids":
                v = ";".join(r["estate_id"] for r in rs)
            elif p == "status":
                v = first["status"] if len(statuses) == 1 else PARTIAL
            elif p == "completion_date":
                dates = [r["completion_date"] for r in rs]
                v = max(dates) if statuses == {DONE} and all(dates) else ""
            else:
                v = first.get(ALIASES.get(p, p), "")
            props[p] = v if v != "" else None
        coords = [num(first["lon"]), num(first["lat"])]
        features.append({"type": "Feature", "properties": props,
                         "geometry": {"type": "Point", "coordinates": coords}})
    sep = (",", ":") if COMPACT else (", ", ": ")
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=sep)
    crs = {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::6668"}}
    if COMPACT:
        head = '{"type":"FeatureCollection","name":' + dump(LAYER_NAME) + ',\n"crs":' + dump(crs) + ',\n"features":[\n'
        tail = "\n]}\n"
    else:
        head = '{\n"type": "FeatureCollection",\n"name": ' + dump(LAYER_NAME) + ',\n"crs": ' + dump(crs) + ',\n"features": [\n'
        tail = "\n]\n}\n"
    return head + ",\n".join(dump(f) for f in features) + tail


def main() -> int:
    check = "--check" in sys.argv
    with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    out = build(rows)
    current = GEOJSON_PATH.read_text(encoding="utf-8") if GEOJSON_PATH.exists() else None
    if current == out:
        print(f"{GEOJSON_PATH.relative_to(ROOT)} は最新です")
        return 0
    if check:
        print(f"::error::{GEOJSON_PATH.relative_to(ROOT)} が {CSV_PATH.relative_to(ROOT)} と一致しません。`python scripts/derive.py` を実行してください")
        return 1
    GEOJSON_PATH.write_text(out, encoding="utf-8")
    print(f"wrote {GEOJSON_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
