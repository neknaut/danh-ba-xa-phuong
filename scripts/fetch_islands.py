"""Tải hình các đảo thuộc quần đảo Hoàng Sa, Trường Sa từ OpenStreetMap (Overpass API).

Quan hệ hành chính của Đặc khu Hoàng Sa (Đà Nẵng) và Đặc khu Trường Sa (Khánh Hòa) chưa có trên
OpenStreetMap, nên scripts/build_boundaries.py không tách được hình hai đơn vị này từ file .osm.pbf.
Script này lấy phần đất của các đảo trong khung bao từng quần đảo:

- đường bờ biển (natural=coastline), ghép thành vòng khép kín;
- đảo vẽ bằng way hoặc relation có place=island hoặc place=islet;
- bỏ rạn san hô (natural=reef) vì không phải đất.

Kết quả ghi vào boundaries/sources/osm-islands.geojson (ODbL, © OpenStreetMap contributors).
build_boundaries.py dùng tệp này cho đơn vị OSM chưa có hình. Chạy lại rồi dựng lớp tỉnh:

    python -m pip install "shapely>=2,<3"
    python scripts/fetch_islands.py
    python scripts/build_boundaries.py --from-communes
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402

SERVERS = ["https://overpass-api.de/api/interpreter",
           "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
           "https://overpass.private.coffee/api/interpreter",
           "https://overpass.kumi.systems/api/interpreter"]
# Khung bao (nam, tây, bắc, đông), chia ô để mỗi truy vấn đủ nhỏ.
# Không chạm đảo Hải Nam (bắc 18°), Palawan và Borneo (đông 116,9°).
ARCHIPELAGOS = [
    {"unit_code": "20333", "label": "Quần đảo Hoàng Sa", "tiles": [(15.6, 111.0, 17.2, 113.0)]},
    {"unit_code": "22736", "label": "Quần đảo Trường Sa",
     "tiles": [(7.3, 111.4, 9.5, 113.7), (7.3, 113.7, 9.5, 116.0),
               (9.5, 111.4, 11.6, 113.7), (9.5, 113.7, 11.6, 116.0)]},
]
QUERY = ('[out:json][timeout:180];(way["natural"="coastline"]({b});way["place"~"^(island|islet)$"]({b});'
         'relation["place"~"^(island|islet)$"]({b}););out geom;')
OUT = ROOT / "boundaries" / "sources" / "osm-islands.geojson"


def overpass(bbox):
    data = urllib.parse.urlencode({"data": QUERY.format(b=",".join(map(str, bbox)))}).encode()
    last = None
    for url in SERVERS:
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "vietnam-administrative-database"})
            with urllib.request.urlopen(req, timeout=240) as r:
                return json.load(r)
        except Exception as e:  # máy chủ bận hoặc từ chối: thử máy chủ khác
            last = e
            time.sleep(5)
    raise SystemExit(f"Không tải được ô {bbox} từ Overpass: {last}")


def land(elements):
    """Hợp phần đất của các đảo từ danh sách phần tử Overpass (out geom)."""
    from shapely.geometry import LineString, Polygon
    from shapely.ops import linemerge, polygonize, unary_union
    line = lambda geom: LineString([(n["lon"], n["lat"]) for n in geom])  # noqa: E731
    coast, polys = [], []
    for e in elements:
        tags = e.get("tags", {})
        if tags.get("natural") == "reef":
            continue
        g = e.get("geometry")
        if e["type"] == "way" and tags.get("natural") == "coastline":
            coast.append(line(g))
        elif e["type"] == "way" and len(g) >= 4 and g[0] == g[-1]:
            polys.append(Polygon([(n["lon"], n["lat"]) for n in g]))
        elif e["type"] == "relation":
            outer = [line(m["geometry"]) for m in e.get("members", [])
                     if m["type"] == "way" and m.get("role") == "outer" and m.get("geometry")]
            if outer:
                polys += list(polygonize(linemerge(outer)))
    rings = list(polygonize(linemerge(coast))) if coast else []
    return unary_union([p.buffer(0) for p in rings + polys])


def main():
    from shapely import set_precision
    from shapely.geometry import mapping
    feats, stamps = [], set()
    for a in ARCHIPELAGOS:
        elements = {}
        for bbox in a["tiles"]:
            doc = overpass(bbox)
            stamps.add(doc.get("osm3s", {}).get("timestamp_osm_base", ""))
            for e in doc["elements"]:
                elements[(e["type"], e["id"])] = e
        geom = set_precision(land(elements.values()), 1e-5)
        n = len(getattr(geom, "geoms", [geom]))
        print(f"{a['label']}: {len(elements)} phần tử OSM, {n} đảo")
        feats.append({"type": "Feature", "properties": {"unit_code": a["unit_code"], "label": a["label"]},
                      "geometry": mapping(geom)})
    stamp = max(stamps)
    doc = {"type": "FeatureCollection",
           "source": f"OpenStreetMap qua Overpass API (natural=coastline, place=island/islet; bỏ natural=reef), "
                     f"dữ liệu OSM {stamp}",
           "attribution": "© OpenStreetMap contributors, ODbL 1.0",
           "osm_data_timestamp": stamp,
           "note": "Hình phần đất các đảo trong khung bao từng quần đảo, xem scripts/fetch_islands.py. "
                   "unit_code theo danh mục data/units/communes.csv.",
           "features": feats}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")
    print(f"Ghi {OUT.relative_to(ROOT)} (dữ liệu OSM {stamp})")


if __name__ == "__main__":
    main()
