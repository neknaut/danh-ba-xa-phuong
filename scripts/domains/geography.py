"""Xuất GeoJSON theo tỉnh, giữ thông tin ghi công và giấy phép."""
import json


def export_boundaries(geo_dir, root, write):
    if (geo_dir / "provinces.geojson").exists():
        g = json.loads((geo_dir / "provinces.geojson").read_text(encoding="utf-8"))
        write(root / "geo" / "provinces.geojson", g)
        head = {k: v for k, v in g.items() if k != "features"}
        for f in g["features"]:
            write(root / "geo" / "provinces" / f"{f['properties']['province_code']}.geojson", head | {"features": [f]})
        for f in sorted((geo_dir / "communes").glob("*.geojson")):
            write(root / "geo" / "provinces" / f.name[:2] / "communes.geojson",
                  json.loads(f.read_text(encoding="utf-8")))
