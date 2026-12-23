"""Đóng gói từng nhóm từ datapackage.json, bảo toàn đường dẫn và giấy phép."""
import argparse
import json
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import ZipFile, ZIP_DEFLATED

from common import ROOT


def catalog(root):
    package = json.loads((root / "datapackage.json").read_text(encoding="utf-8"))
    groups = {}
    for resource in package["resources"]:
        domain = resource["domain"]
        if not re.fullmatch("[a-z][a-z_]*", domain):
            raise ValueError(domain)
        groups.setdefault(domain, []).append(resource)
    return package, groups


def domain_package(root, domain):
    package, groups = catalog(root)
    resources = groups[domain].copy()
    geo = domain == "geography"
    if not geo and domain != "shared":
        resources.extend(groups["shared"])
    licenses = resources[0].get("licenses", package["licenses"])
    files = ["boundaries/LICENSE" if geo else "LICENSE-DATA.md"]
    for resource in resources:
        actual = resource.get("licenses", package["licenses"])
        if actual != licenses or [lic["name"] for lic in actual] != (
                ["ODbL-1.0"] if geo else ["CC-BY-4.0"]):
            raise ValueError(f"Giấy phép không khớp: {resource['name']}")
        paths = resource["path"]
        for path in paths if isinstance(paths, list) else [paths]:
            if (not path.startswith(("boundaries/",) if geo else ("data/", "dist/"))
                    or ".." in Path(path).parts or not (root / path).resolve().is_relative_to(root.resolve())):
                raise ValueError(path)
            files.append(path)
    return dict(name=package["name"] + "-" + domain.replace("_", "-"),
                homepage=package["homepage"], licenses=licenses, resources=resources), files


def export(root, domain, out):
    package, files = domain_package(root, domain)
    out.mkdir(parents=True, exist_ok=True)
    target = out / (domain + ".zip")
    with NamedTemporaryFile(dir=out, delete=False) as tmp:
        temp = Path(tmp.name)
    try:
        with ZipFile(temp, "w", compression=ZIP_DEFLATED) as archive:
            archive.writestr("datapackage.json", json.dumps(package, ensure_ascii=False, indent=2))
            for path in files:
                archive.write(root / path, path)
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    return target


if __name__ == "__main__":
    _, groups = catalog(ROOT)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("domain", choices=sorted(groups), nargs="?")
    parser.add_argument("--out", type=Path, default=ROOT / "exports")
    args = parser.parse_args()
    if args.domain:
        print(export(ROOT, args.domain, args.out))
    else:
        for key, items in sorted(groups.items()):
            print(key, ", ".join(r["name"] for r in items))
