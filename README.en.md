# Vietnam administrative database

[Tiếng Việt](README.md) · [Browse the map and directory](https://neknaut.github.io/vietnam-administrative-database/) · [Releases](https://github.com/neknaut/vietnam-administrative-database/releases/latest)

[API explorer](https://neknaut.github.io/vietnam-administrative-database/#api) · [Quality dashboard](https://neknaut.github.io/vietnam-administrative-database/#chatluong) · [Map](https://neknaut.github.io/vietnam-administrative-database/#bando) · [API reference in Vietnamese](docs/open-api.md)

Run `python scripts/serve.py` with Python 3.12 and open [localhost](http://127.0.0.1:8080/). GET static files under `api/v1/` without a key. Try `health.json`, `coverage.json`, `quality.json`, `versions.json`, `changelog.json`, `postal/11120.json`, `search/01.json` or `export/01.xlsx`. Commune history starts on 1 July 2025. OSM-derived neighbors are approximate and licensed under ODbL 1.0.

Explore 34 provinces and cities, 3,321 communes, wards and special zones, and 4,347 government office records under Vietnam’s two-tier system. Use the static JSON API or download CSV and GeoJSON files.

> Community project, **not an official publication**. Data may be incomplete or out of date:
> call ahead or check the National Public Service Portal before visiting an office.

## Get the data

- **Fixed version:** download the `.zip` from [Releases](https://github.com/neknaut/vietnam-administrative-database/releases/latest)
  (with `SHA256SUMS.txt`).
- **Latest:** read files from `main`, e.g.
  `https://raw.githubusercontent.com/neknaut/vietnam-administrative-database/main/data/units/communes.csv`.

| File | Contents |
|---|---|
| [`data/units/provinces.csv`](data/units/provinces.csv) | 34 provinces and cities |
| [`data/units/communes.csv`](data/units/communes.csv) | 3,321 communes, wards and special zones, with postal codes |
| [`dist/offices.csv`](dist/offices.csv), [`dist/offices.json`](dist/offices.json) | Government offices, sourced per column |
| [Villages](data/units/villages.csv) · [Audit by province](data/villages/audit.csv) | 47,966 names, including 47,139 provisional records from compiled lists |
| [Province mapping](data/address_mapping/provinces-2025-07-01.csv) | 63 former names to 34 codes. Province level only |
| [Population and area](data/demographics/provinces-2025-07-01.csv) | 23 merged units on 1 July 2025 under [Resolution 202/2025/QH15](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/6/202qh.signed.pdf) |
| [`boundaries/`](boundaries/README.md) | GeoJSON boundaries (OpenStreetMap, ODbL) |
| [`datapackage.json`](datapackage.json) | Resource paths and schemas ([Frictionless Data](https://datapackage.org/)) |

## Export one dataset

From the repository root, use Python 3.12. Run the export command without arguments to list the available groups.

```bash
python scripts/build.py
python scripts/export_domain.py
python scripts/export_domain.py villages
python scripts/export_domain.py postal --out ./exports
```

The first export writes `exports/villages.zip`. Each archive contains its own `datapackage.json` and license. Keep codes as strings to preserve leading zeros.

| Group | What it contains |
|---|---|
| `units`, `offices`, `postal`, `villages` | Administrative units, offices, postal codes and village lists |
| `historical`, `address_mapping`, `demographics` | Changes after the merger, province mapping and dated statistics |
| `geography` | OpenStreetMap boundaries under ODbL |
| `shared` | Source register |

[Data layout](data/README.md) · [Domain code](scripts/domains/) · [Generated files](dist/) · [Viewer](site/)

Health, education, judicial, public service and transport datasets are planned. They have no standalone exports yet.

## API for province → commune → office dropdowns

A static JSON API published with the viewer on GitHub Pages: plain `GET`, no key, CORS enabled.
Base: `https://neknaut.github.io/vietnam-administrative-database/api/v1`. Full description in
[`openapi.json`](https://neknaut.github.io/vietnam-administrative-database/api/v1/openapi.json) (also `openapi.yaml`).

| Path (after base) | Returns |
|---|---|
| `/meta.json` | Version, update date, record counts |
| `/provinces.json`, `/provinces/{code}.json` | 34 provinces; one province |
| `/provinces/{code}/communes.json`, `/provinces/{code}/offices.json` | Communes of a province; provincial offices |
| `/communes.json`, `/communes/{code}.json`, `/communes/{code}/offices.json` | All communes; one commune; its offices |
| `/communes/{code}/villages.json`, `/provinces/{code}/villages.json`, `/villages.json`, `/village-types.json` | Villages and residential groups (thôn, tổ dân phố, ấp, khóm, bản...): type, name, the old units they were formed from, source. Also embedded as `villages.items` in `/communes/{code}.json` |
| `/offices.json`, `/offices/{id}.json` | All offices; one office |
| `/office-types.json`, `/office-types/{type}/offices.json` | Office types; all offices of one type |
| `/historical/provinces-2025-07-01.json` | Province mapping and statistics at the merger date |
| `/sources.json`, `/changes.json`, `/search-index.json` | Sources; boundary changes since 2025-07-01; client-side search index |
| `/export/...`, `/geo/...` | Bulk downloads (JSON, CSV); boundaries (OpenStreetMap, ODbL) |

Static files take no query parameters; filter on the client.

Build locally: `python scripts/build.py && python scripts/build_api.py` (writes `dist/api/v1`).

## Coverage

As of 23 December 2026. Per province: [COVERAGE.md](COVERAGE.md). An empty cell means **no
source yet**; nothing is guessed.

| Part | Status |
|---|---|
| Provinces, communes: codes, names, types, ASCII names | ✅ 34 provinces; 3,321 communes |
| Boundary changes after 1 July 2025 | 🟡 4 resolutions in 2026; more may be missing |
| Postal codes | 🟡 3,319 of 3,321 communes (Decision 2334/QĐ-BKHCN) |
| Island units (`is_island`) | ✅ 21 units |
| Boundaries, area | 🟡 34/34 provinces, 3,318/3,321 communes from OpenStreetMap; area computed from shapes, not official |
| Commune offices | 🟡 Public service centers 1,349 communes; police 1,013; People's Committees 1,707 (only addresses with a house number, street, hamlet or block) |
| Province offices | 🟡 Provincial tax 31/34; local tax units (Thuế cơ sở) 162/350; public service centers in 19 provinces; provincial police 24; provincial People's Committee 30 |

Only addresses written in the post-1 July 2025 divisions are loaded.

## Try it

```bash
python scripts/lookup.py "Ba Đình"         # offices of a commune or ward
python scripts/lookup.py "Hà Nội" --tinh   # province-level offices
```

`province_code` (2 digits) and `unit_code` (5 digits) are the official codes and join every file,
including the GeoJSON. Columns are described in [`datapackage.json`](datapackage.json) and
[`schema/office.schema.json`](schema/office.schema.json).

## Sources

Sources include public documents, government pages, official social accounts, press reprints and direct confirmations. Village records marked `compiled_list` await independent verification. Commune list:
Annex I to Official Letter 1027/CTK-CSCL (General Statistics Office); province codes: Decision
19/2025/QĐ-TTg. All others: [`data/sources.csv`](data/sources.csv).

## Contributing

Open an issue or a pull request; see [CONTRIBUTING.en.md](CONTRIBUTING.en.md).

## License and citation

Code: [MIT](LICENSE). Data (`data/`, `dist/`): [CC BY 4.0](LICENSE-DATA.md). Boundaries
(`boundaries/`): © OpenStreetMap contributors, [ODbL 1.0](boundaries/LICENSE). Cite with
[CITATION.cff](CITATION.cff) and the release tag, e.g. `v2026.12.23`.
