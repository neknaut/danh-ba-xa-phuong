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

Look up postal code `11120` in a browser console. The response includes Phường Ba Đình, Hà Nội, commune code `00004`. Keep codes as strings to preserve leading zeros.

```js
const base = "https://neknaut.github.io/vietnam-administrative-database/api/v1/";
const response = await fetch(base + "postal/11120.json");
if (!response.ok) throw new Error(response.status);
console.table((await response.json()).communes);
```

<details><summary>Watch the website tour</summary>

![VietAdminData demo](docs/tour.gif)

</details>

> Community data. Village names marked `compiled_list` await verification. Historical statistics refer to July 2025. Check the source before visiting an office.

## API

A static JSON API on GitHub Pages: plain `GET`, no key, CORS enabled, rebuilt whenever `main` changes.
Base: `https://neknaut.github.io/vietnam-administrative-database/api/v1`. Browse every endpoint, its parameters and response fields, and try it live in the
[API reference](https://neknaut.github.io/vietnam-administrative-database/#api), or use [`openapi.json`](https://neknaut.github.io/vietnam-administrative-database/api/v1/openapi.json) (OpenAPI 3.1).

Province → commune → office dropdowns:

```js
const API = "https://neknaut.github.io/vietnam-administrative-database/api/v1";
const provinces = await (await fetch(`${API}/provinces.json`)).json();
const communes = await (await fetch(`${API}/provinces/42/communes.json`)).json();
const offices = await (await fetch(`${API}/communes/${communes[0].code}/offices.json`)).json();
```

Static files take no query parameters (`q`, `page`...): load a list or `search-index.json` and filter on the client. Every record has `links` to related resources. Limits and self-hosting (Vietnamese): [docs/open-api.md](docs/open-api.md).

## Downloads

Seven extracts share the same nine tables; PostGIS is a separate ODbL download. These links are built from `main` ([import guide](docs/downloads.md)).

[Excel](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-excel.zip) | [SQLite](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-sqlite.zip) | [PostgreSQL](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-postgresql.zip) | [MySQL / MariaDB](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-mysql.zip) | [SQL Server](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-sqlserver.zip) | [MongoDB](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-mongodb.zip) | [Parquet](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-parquet.zip) | [PostGIS](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-postgis.zip)

[![Download center](docs/downloads.png)](https://neknaut.github.io/vietnam-administrative-database/#downloads)

- **Fixed version:** [Releases](https://github.com/neknaut/vietnam-administrative-database/releases/latest), with `SHA256SUMS.txt`. The eight extracts above are attached from the release after `v2026.12.23`.
- **Latest:** read files from `main`, e.g. `https://raw.githubusercontent.com/neknaut/vietnam-administrative-database/main/data/units/communes.csv`.

| File | Contents |
|---|---|
| [`data/units/provinces.csv`](data/units/provinces.csv) | 34 provinces and cities |
| [`data/units/communes.csv`](data/units/communes.csv) | 3,321 communes, wards and special zones, with postal codes |
| [`dist/offices.csv`](dist/offices.csv), [`dist/offices.json`](dist/offices.json) | Government offices, sourced per column |
| [`data/units/villages.csv`](data/units/villages.csv) | Villages and residential groups; [audit by province](data/villages/audit.csv) |
| [`data/units/postal-codes.csv`](data/units/postal-codes.csv) | Postal codes, joined on `unit_code` |
| [`data/address_mapping/`](data/address_mapping/), [`data/demographics/`](data/demographics/) | 63 former province names to 34 codes; population and area of 23 merged units under [Resolution 202/2025/QH15](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/6/202qh.signed.pdf) |
| [`boundaries/`](boundaries/README.md) | GeoJSON boundaries (OpenStreetMap, ODbL) |
| [`datapackage.json`](datapackage.json) | Resource paths and schemas ([Frictionless Data](https://datapackage.org/)) |

`province_code` (2 digits) and `unit_code` (5 digits) are the official codes and join every file, including the GeoJSON. Office columns: [`schema/office.schema.json`](schema/office.schema.json).

Export one group (`units`, `offices`, `postal`, `villages`, `historical`, `address_mapping`, `demographics`, `geography`); each archive has its own `datapackage.json` and license ([data layout](data/README.md)):

```bash
python scripts/build.py
python scripts/export_domain.py villages --out ./exports
```

## Coverage

As of 26 December 2026. Per province: [COVERAGE.md](COVERAGE.md). An empty cell means **no
source yet**; nothing is guessed.

| Part | Status |
|---|---|
| Provinces, communes: codes, names, types, ASCII names | ✅ 34 provinces; 3,321 communes |
| Boundary changes after 1 July 2025 | 🟡 4 resolutions in 2026; more may be missing |
| Postal codes | 🟡 3,319 of 3,321 communes (Decision 2334/QĐ-BKHCN) |
| Island units (`is_island`) | ✅ 21 units |
| Boundaries, area | 🟡 34/34 provinces, 3,320/3,321 communes (including the Hoàng Sa and Trường Sa archipelagos) from OpenStreetMap; province shapes merged from commune shapes; area computed from shapes, not official |
| Commune offices | 🟡 Public service centers 2,191 communes; police 1,963; People's Committees 2,280, of 3,321 (only addresses with a house number, street, hamlet or block) |
| Province offices | 🟡 Provincial tax 31/34; local tax units (Thuế cơ sở) 210/350; public service centers in 30 provinces; provincial police 27; provincial People's Committee 31 |

Only addresses written in the post-1 July 2025 divisions are loaded.

## Sources

Sources include public documents, government pages, official social accounts, press reprints and direct confirmations. Village records marked `compiled_list` await independent verification. Commune list:
Annex I to Official Letter 1027/CTK-CSCL (General Statistics Office); province codes: Decision
19/2025/QĐ-TTg. All others: [`data/sources.csv`](data/sources.csv).

## Run locally

Python 3.12 (Node.js 22 for the viewer tests).

```bash
python scripts/serve.py                     # viewer at http://127.0.0.1:8080/
python scripts/lookup.py "Ba Đình"          # offices of a commune or ward
python scripts/lookup.py "Hà Nội" --tinh    # province-level offices
python -m unittest discover -s tests        # tests
```

## Contributing

Current priorities: verifying provisional village names, tracing commune changes and improving office coverage.
Open an issue or a pull request; see [CONTRIBUTING.en.md](CONTRIBUTING.en.md),
[Code of Conduct](CODE_OF_CONDUCT.md) and [SECURITY.md](SECURITY.md).
[Contributors](https://github.com/neknaut/vietnam-administrative-database/graphs/contributors).

## License and citation

Code: [MIT](LICENSE). Data (`data/`, `dist/`): [CC BY 4.0](LICENSE-DATA.md). Boundaries
(`boundaries/`): © OpenStreetMap contributors, [ODbL 1.0](boundaries/LICENSE). Cite with
[CITATION.cff](CITATION.cff) and the release tag, e.g. `v2026.12.23`.
