# Vietnam public offices directory (two-tier administrative map)

[Tiếng Việt](README.md)

Since 1 July 2025 Vietnam has **34 provinces/centrally-run cities** and about **3,321
communes, wards and special zones**, with the district level abolished. Addresses, phone
numbers and opening hours of each unit's People's Committee (UBND), public administrative
service center, police and commune health station are scattered across provincial notices,
PDFs and images. This project collects them, **from government documents and pages only**,
into one open dataset keyed by official codes, with a source for every value.

> **Status:** structure, validation tools and a transcription of 85 of 126 Hanoi ward/commune
> People's Committee addresses. The official province and commune code lists are not loaded
> yet (see [data/reference](data/reference/README.md)). Coverage: [COVERAGE.md](COVERAGE.md).

Office types: `ubnd`, `hcc` (public administrative service center), `diem_tiep_nhan`
(secondary intake point), `cong_an` (police), `tram_y_te` (commune health station, commune
level only), `khac` (other public administrative body). Levels: `tinh` (province), `xa` (commune).

Addresses follow the two-tier format `<street>, <commune/ward>, <province>`; the validator
rejects addresses that still name a district ("quận", "huyện", "thị xã", "thị trấn").

Several rows may share one `office_id`, each from a different source; `scripts/build.py`
merges them and records source and check date per field in `provenance`. Conflicting
sources are an error unless one row is marked `stale_suspected`. Empty means "no source
yet", never "none". Nothing is guessed.

```bash
python scripts/build.py
python scripts/lookup.py "Ba Đình"
python -m unittest discover -s tests
```

License: code [MIT](LICENSE), data [CC BY 4.0](LICENSE-DATA.md). Source content consists of
government administrative documents, excluded from copyright under Article 15 of Vietnam's
Law on Intellectual Property. Not affiliated with any government body.
