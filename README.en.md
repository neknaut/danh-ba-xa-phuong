# vietnam-administrative-database

**Vietnam administrative database** · [Tiếng Việt](README.md)

Administrative units and government offices under Vietnam's two-tier system (from 1 July 2025).
Every value cites its source document.

**Browse online:** <https://neknaut.github.io/vietnam-administrative-database/>

Vietnam's 34 provinces and 3,321 communes and wards after the 2025 merger, with official codes,
postal codes, GeoJSON boundaries and addresses of People's Committees, public service centers,
commune police and tax offices.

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
| [`boundaries/`](boundaries/README.md) | GeoJSON boundaries (OpenStreetMap, ODbL) |
| [`datapackage.json`](datapackage.json) | Every file and column ([Frictionless Data](https://datapackage.org/)) |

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
| Postal codes | ✅ 3,319 of 3,321 communes (Decision 2334/QĐ-BKHCN) |
| Island units (`is_island`) | ✅ 21 units |
| Boundaries, area | 🟡 34/34 provinces, 3,318/3,321 communes from OpenStreetMap; area computed from shapes, not official |
| Commune offices | 🟡 Public service centers 1,349 communes; police 1,013; People's Committees 1,707 (only addresses with a house number, street, hamlet or block) |
| Province offices | 🟡 Provincial tax 31/34; local tax units (Thuế cơ sở) 162/350; public service centers in 19 provinces; provincial police 24; provincial People's Committee 29 |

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

Only government documents and pages, official social media accounts, press reprints that cite the
document number, or direct confirmation. Nothing is copied from third-party datasets. Commune list:
Annex I to Official Letter 1027/CTK-CSCL (General Statistics Office); province codes: Decision
19/2025/QĐ-TTg. All others: [`data/sources.csv`](data/sources.csv).

## Contributing

Open an issue or a pull request; see [CONTRIBUTING.en.md](CONTRIBUTING.en.md).

## License and citation

Code: [MIT](LICENSE). Data (`data/`, `dist/`): [CC BY 4.0](LICENSE-DATA.md). Boundaries
(`boundaries/`): © OpenStreetMap contributors, [ODbL 1.0](boundaries/LICENSE). Cite with
[CITATION.cff](CITATION.cff) and the release tag, e.g. `v2026.12.23`.
