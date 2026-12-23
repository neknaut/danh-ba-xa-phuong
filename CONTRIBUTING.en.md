# Contributing

[Tiếng Việt](CONTRIBUTING.md) (full guide)

Three ways to help: open an issue (wrong info, missing office, new source); edit a CSV on
GitHub and open a pull request; or work locally with the tools.

## Rules

1. Copy only; never guess. Leave a cell empty if the source doesn't give it.
2. Government sources only: documents, `.gov.vn` pages, official social pages of the office,
   news reprints that cite the original document number, or your own direct confirmation.
   Never copy third-party datasets or aggregator sites.
3. Every row cites a source: register it once in `data/sources.csv`, reference it with `source_id`,
   and set `checked_date`.
4. Two-tier addresses only: no district (quận, huyện, thị xã, thị trấn).
5. No personal data: office lines, hotlines and duty numbers only.
6. Keep pull requests small: one province and one source when possible.

## Files you may edit

`data/sources.csv`, `data/offices/<code>-<name>.csv`, `data/units/changes.csv`, `data/raw/`.
Do not edit generated files: `data/units/provinces.csv`, `data/units/communes.csv`, `dist/`,
`COVERAGE.md`, `docs/lich-su-thay-doi.md`, nor the base list in `data/units/base/`.

## Local workflow

```bash
git clone https://github.com/<you>/vietnam-administrative-database
cd vietnam-administrative-database && git checkout -b my-change
python scripts/new_province.py 40 hcc tram_y_te   # template for Nghệ An
# fill it in, move it to data/offices/, then:
python scripts/validate.py
python -m unittest discover -s tests
python scripts/build.py
git add data/ dist/ COVERAGE.md && git commit -m "..." && git push origin my-change
```

To add data from a second source to an existing office, add another row with the same
`office_id` and only the new columns filled; `build.py` merges rows and keeps per-field sources.

CI runs the unit tests, `validate.py`, `apply_changes.py` (generated lists must match
base + changes), `build.py` and the JSON Schema check on every pull request.
