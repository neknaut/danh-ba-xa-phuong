[![VietAdminData · Vietnam administrative database](site/social.png)](https://neknaut.github.io/vietnam-administrative-database/)

# VietAdminData · Vietnam administrative database

[![validate](https://github.com/neknaut/vietnam-administrative-database/actions/workflows/validate.yml/badge.svg)](https://github.com/neknaut/vietnam-administrative-database/actions/workflows/validate.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)
[![Boundaries: ODbL](https://img.shields.io/badge/boundaries-ODbL%201.0-lightgrey.svg)](boundaries/LICENSE)
[![Release](https://img.shields.io/github/v/release/neknaut/vietnam-administrative-database?sort=date)](https://github.com/neknaut/vietnam-administrative-database/releases/latest)

[![Provinces](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fneknaut.github.io%2Fvietnam-administrative-database%2Fapi%2Fv1%2Fhealth.json&query=%24.provinces&label=Provinces&color=087f78)](https://neknaut.github.io/vietnam-administrative-database/#chatluong) [![Communes](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fneknaut.github.io%2Fvietnam-administrative-database%2Fapi%2Fv1%2Fhealth.json&query=%24.communes&label=Communes&color=087f78)](https://neknaut.github.io/vietnam-administrative-database/#chatluong) [![Offices](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fneknaut.github.io%2Fvietnam-administrative-database%2Fapi%2Fv1%2Fhealth.json&query=%24.offices&label=Offices&color=087f78)](https://neknaut.github.io/vietnam-administrative-database/#chatluong)

[Tiếng Việt](README.md) · [Live demo](https://neknaut.github.io/vietnam-administrative-database/) · [Try the API](https://neknaut.github.io/vietnam-administrative-database/#api) · [Downloads](https://neknaut.github.io/vietnam-administrative-database/#downloads) · [Coverage](https://neknaut.github.io/vietnam-administrative-database/#chatluong) · [Map](https://neknaut.github.io/vietnam-administrative-database/#bando)

Look up a Vietnamese address, populate a province and commune dropdown, or find a local government office. Use the free, keyless JSON API or import a nationwide extract.

## Quick start

Look up postal code `11120` in a browser console. The response includes Phường Ba Đình, Hà Nội, commune code `00004`. Keep codes as strings.

```js
const base = "https://neknaut.github.io/vietnam-administrative-database/api/v1/";
const response = await fetch(base + "postal/11120.json");
if (!response.ok) throw new Error(response.status);
console.table((await response.json()).communes);
```

[View response](https://neknaut.github.io/vietnam-administrative-database/api/v1/postal/11120.json) · [OpenAPI 3.1](https://neknaut.github.io/vietnam-administrative-database/api/v1/openapi.json) · [Import guide](docs/downloads.md)

## Nationwide downloads

Seven extracts cover the same nine tables. PostGIS is a separate ODbL download. For a fixed version, use a tagged release. New formats will be attached starting with the next release.

[Excel](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-excel.zip) | [SQLite](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-sqlite.zip) | [PostgreSQL](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-postgresql.zip) | [MySQL / MariaDB](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-mysql.zip) | [SQL Server](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-sqlserver.zip) | [MongoDB](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-mongodb.zip) | [Parquet](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-parquet.zip) | [PostGIS](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-postgis.zip)

[![Download center](docs/downloads.png)](https://neknaut.github.io/vietnam-administrative-database/#downloads)

<details><summary>Watch the website tour</summary>

![VietAdminData demo](docs/tour.gif)

</details>

> Community data. Village names marked `compiled_list` await verification. Historical statistics refer to July 2025. Check the source before visiting an office.

Run `python scripts/serve.py` with Python 3.12 and open [localhost](http://127.0.0.1:8080/). See [API and self-hosting](docs/open-api.md).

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
| [Villages](data/units/villages.csv) · [Audit by province](data/villages/audit.csv) | 47,983 names, including 31,273 provisional records from compiled lists across 31 provinces and cities. [Review notes in Vietnamese](docs/doi-chieu-thon-2026-12-24.md) |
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

As of 24 December 2026. Per province: [COVERAGE.md](COVERAGE.md). An empty cell means **no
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

## Roadmap and contributors

Priorities include verifying provisional village names, tracing commune changes and improving office coverage. [See contributors](https://github.com/neknaut/vietnam-administrative-database/graphs/contributors) or [report missing data](https://github.com/neknaut/vietnam-administrative-database/issues/new/choose).

## Contributing

Open an issue or a pull request; see [CONTRIBUTING.en.md](CONTRIBUTING.en.md).

## License and citation

Code: [MIT](LICENSE). Data (`data/`, `dist/`): [CC BY 4.0](LICENSE-DATA.md). Boundaries
(`boundaries/`): © OpenStreetMap contributors, [ODbL 1.0](boundaries/LICENSE). Cite with
[CITATION.cff](CITATION.cff) and the release tag, e.g. `v2026.12.23`.
