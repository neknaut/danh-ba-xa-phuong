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


def neighbors(paths, key, codes):
    """Approximate adjacency from identical nonzero boundary segments, excluding point contacts."""
    edges, seen = {}, set()
    result = {code: set() for code in codes}
    for path in paths:
        for feature in json.loads(path.read_text(encoding="utf-8"))["features"]:
            code = feature["properties"][key]
            seen.add(code)
            geom = feature["geometry"]
            polygons = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
            for poly in polygons:
                for ring in poly:
                    for a, b in zip(ring, ring[1:]):
                        if a == b:
                            continue
                        edge = (tuple(a), tuple(b)) if a < b else (tuple(b), tuple(a))
                        other = edges.setdefault(edge, code)
                        if other != code:
                            result[code].add(other)
                            result[other].add(code)
    for code, matches in result.items():
        yield dict(code=code, has_geometry=code in seen, neighbors=sorted(matches),
                   method="shared_segment", attribution="© OpenStreetMap contributors, ODbL 1.0")
