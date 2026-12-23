"""Build separate release archives, each with a self-contained resource list."""
import json
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED


def package(tag, geo):
    pkg = json.loads(Path("datapackage.json").read_text(encoding="utf-8"))
    items = [r for r in pkg["resources"] if (r["domain"] == "geography") == geo]
    pkg["resources"] = items
    if geo:
        pkg.update(name="vietnam-boundaries-osm", title="Ranh giới OSM",
                   description="© OpenStreetMap contributors", licenses=items[0]["licenses"])
    name = "vietnam-boundaries-osm" if geo else "vietnam-administrative-data"
    dest = Path("release") / f"{name}-{tag}.zip"
    dest.parent.mkdir(exist_ok=True)
    folders = ["boundaries"] if geo else ["data", "dist"]
    with ZipFile(dest, "w", ZIP_DEFLATED) as archive:
        archive.writestr("datapackage.json", json.dumps(pkg, ensure_ascii=False, indent=2))
        for folder in folders:
            for path in sorted(Path(folder).rglob("*")):
                if path.is_file() and not path.is_relative_to("dist/api"):
                    archive.write(path)
        if not geo:
            for path in ["LICENSE-DATA.md", "CITATION.cff", "README.md", "README.en.md"]:
                archive.write(path)
    with ZipFile(dest) as archive:
        if archive.testzip():
            raise ValueError(dest)
        for r in items:
            for path in r["path"] if isinstance(r["path"], list) else [r["path"]]:
                archive.getinfo(path)


if __name__ == "__main__":
    for is_geo in (False, True):
        package(sys.argv[1], is_geo)
