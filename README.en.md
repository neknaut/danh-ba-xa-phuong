# vietnam-administrative-database

**Vietnam administrative database** · *Cơ sở dữ liệu hành chính Việt Nam*

Administrative units and government offices under Vietnam's two-tier system (from 1 July 2025), with a cited source for every value.

[![validate](https://github.com/neknaut/vietnam-administrative-database/actions/workflows/validate.yml/badge.svg)](https://github.com/neknaut/vietnam-administrative-database/actions/workflows/validate.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)
[![Boundaries: ODbL](https://img.shields.io/badge/boundaries-ODbL%201.0-lightgrey.svg)](boundaries/LICENSE)
[![Release](https://img.shields.io/github/v/release/neknaut/vietnam-administrative-database?sort=date)](https://github.com/neknaut/vietnam-administrative-database/releases/latest)

[Tiếng Việt](README.md) · [Contributing](CONTRIBUTING.en.md) · [Coverage](COVERAGE.md) · [Change log](docs/lich-su-thay-doi.md)

> **Disclaimer:** community-maintained, **not an official government publication**. Data may be
> incomplete or outdated; the original government documents always prevail.

## Quick start

No install needed. Pick one:

| How | When |
|---|---|
| Download the latest [release](https://github.com/neknaut/vietnam-administrative-database/releases/latest): a data `.zip`, a boundaries `.zip` and `SHA256SUMS.txt` | You want a fixed version to use or cite |
| Read files directly, e.g. `https://raw.githubusercontent.com/neknaut/vietnam-administrative-database/main/data/units/communes.csv` | You always want the latest data on `main` |
| `git clone https://github.com/neknaut/vietnam-administrative-database.git` | You want to run the lookup or validation scripts, or contribute |

Main files: [`data/units/provinces.csv`](data/units/provinces.csv) (34 provinces),
[`data/units/communes.csv`](data/units/communes.csv) (3,321 communes, with postal codes),
[`dist/offices.json`](dist/offices.json) / [`.csv`](dist/offices.csv) (government offices with
per-field sources), [`boundaries/`](boundaries/README.md) (GeoJSON, OpenStreetMap, ODbL), and
[`datapackage.json`](datapackage.json) ([Frictionless Data Package](https://datapackage.org/)).
Scripts need Python 3.9+ and no third-party packages (except `build_boundaries.py`).

Since 1 July 2025 Vietnam has no district level: 34 provinces/centrally-run cities and 3,321
communes, wards and special zones. This project collects, **from government documents and
pages only**, the units and their public offices (People's Committee, public administrative
service center, police, commune health station), keyed by official codes, with a source for
every value.

| Part | Status |
|---|---|
| 34 provinces/cities: code, name, type, English name | Complete (26 provinces, 8 cities) |
| 3,321 communes/wards/special zones | Complete (2,599 communes, 709 wards, 13 special zones) |
| Change log after 1 July 2025 with resolution numbers | 4 resolutions from 2026 |
| Postal codes | Done for 3,319 of 3,321 communes, from the list attached to Decision 2334/QĐ-BKHCN (24 Aug 2025) on the Ministry of Science and Technology portal. Two rows in the source are faulty (Tam Dương Bắc has a 6-digit code; one Hải Phòng row shows #VALUE! instead of the name Nghi Dương) |
| Boundaries, area, GeoJSON | 34/34 provinces, 3,318/3,321 communes from OpenStreetMap (ODbL, data of 22 Dec 2026), see [boundaries/](boundaries/README.md); area is computed from OSM geometry, not official. Missing: Hoang Sa and Truong Sa special zones, Hung Long commune (Ho Chi Minh City); Khanh Hoa's province outline is the union of its communes because its OSM relation is broken. Official per-commune area is left to 34 Government resolutions not yet found as of 23 Dec 2026 |
| Browse site (province → commune → offices) | Ready in `site/`, deploys to GitHub Pages once enabled |
| Island units (`is_island`) | 21 (13 special zones, 8 communes), per Ministry of Home Affairs letter 10996/BNV-CQĐP |
| Offices | Partial; every province has at least one office. Commune level: police 1,042/3,321 (Hanoi, Ho Chi Minh City, Thanh Hoa, Khanh Hoa, Bac Ninh, Tay Ninh, Dak Lak, Dong Nai, Lang Son, Ca Mau), People's Committees 356, public service centers 1,442 (Hanoi, Hai Phong, Da Nang, Can Tho, Nghe An, Ca Mau, Lang Son, Tay Ninh, Lam Dong, Quang Ngai, Quang Ninh, Dong Nai, Lai Chau, Son La, Phu Tho, Tuyen Quang 51). Province level: provincial tax offices 30/34 (missing Lai Chau, Lang Son, Ninh Binh, Lam Dong); local tax units (Thuế cơ sở) 179/350 in 20 provinces; People's Committees 2; public service centers 19 sites in 16 provinces; provincial police 2. Only addresses written in the post-1 July 2025 divisions are loaded |

English names are generated ASCII transliterations plus unit type, not official names.
An empty value means "no source yet", never "none". Nothing is guessed.

Layout: `data/units/` (base list of 1 July 2025, `changes.csv`, generated current
`provinces.csv` and `communes.csv`), `data/offices/<province>.csv` (one file per province),
`data/sources.csv` (source registry), `dist/` (merged outputs with per-field provenance),
`schema/`, `scripts/` (Python 3.9+, stdlib only), `tests/`, `site/` (static browse site that reads
`dist/site-data.json`; `.github/workflows/pages.yml` publishes it once Settings → Pages → Source is set
to GitHub Actions). The site is read-only; corrections go through issues and pull requests.

## Usage

```python
import csv, json
communes = list(csv.DictReader(open("data/units/communes.csv", encoding="utf-8")))
offices = json.load(open("dist/offices.json", encoding="utf-8"))
```

```bash
python scripts/lookup.py "Ba Đình"
```

```python
import geopandas as gpd
communes = gpd.read_file("boundaries/communes/01-ha-noi.geojson")  # unit_code joins communes.csv
```

GeoJSON boundaries (OpenStreetMap, ODbL) are in [boundaries/](boundaries/README.md): `provinces.geojson`, one commune file per province in `communes/`, area and bounding box in `index.csv`; rebuild with `scripts/build_boundaries.py`; office coordinates, where known, are in `latitude`/`longitude`.

## Sources and updates

Every source is registered once in `data/sources.csv` (issuer, document number, date, URL,
access date, cross-checks) and every row points to it via `source_id`. The base unit list is
the National Statistics Office appendix to Official Letter 1027/CTK-CSCL (25 June 2025) and
Decision 19/2025/QĐ-TTg; later boundary changes are recorded in `data/units/changes.csv` with
their resolution numbers and applied by `scripts/apply_changes.py`.

## Contributing

Open an issue (wrong info, missing office, new source) or send a pull request; see
[CONTRIBUTING.en.md](CONTRIBUTING.en.md). CI checks structure, sources and two-tier addresses.
Please follow the [code of conduct](CODE_OF_CONDUCT.md); report security issues privately, see
[SECURITY.md](SECURITY.md).

## License

License: code [MIT](LICENSE), data [CC BY 4.0](LICENSE-DATA.md), boundaries in `boundaries/` © OpenStreetMap contributors under [ODbL 1.0](boundaries/LICENSE). Source content consists of
government administrative documents, excluded from copyright under Article 15 of Vietnam's
Law on Intellectual Property. Not affiliated with any government body.

## Citation

See [CITATION.cff](CITATION.cff), or click **Cite this repository** on GitHub for APA or
BibTeX. Include the release tag (e.g. `v2026.12.23`) so others get the same data. When using
boundaries, also credit "© OpenStreetMap contributors".
