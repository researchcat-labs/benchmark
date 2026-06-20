# ResearchCat Figure-Generation Benchmark

A benchmark for evaluating **figure-generation agents**. Each item gives an agent an input (a beginner-tone natural-language prompt, plus a dataset for statistical figures) and is scored against a ground-truth reference figure.

## Contents

**40 items across 3 categories:**

| Category | Count | Agent input | Ground truth |
|---|---|---|---|
| `statistical/` | 16 | prompt **+ figure-specific dataset** | original paper figure (or faithful reproduction) |
| `scientific/` | 11 | prompt | reference figure image |
| `flow/` | 13 | prompt | reference figure image |

## Layout

```
catalog.csv            # human-edited source of truth (40 rows, all metadata)
manifest.jsonl         # generated machine-readable index (one JSON object per item)
build_manifest.py      # regenerates manifest.jsonl from catalog.csv + on-disk assets
researchcat_figure_dataset.xlsx   # human-facing workbook (3 sheets)
statistical/ scientific/ flow/    # per-item folders
tests/                 # manifest validation
```

Each item folder is `<id>-<slug>/` (e.g. `statistical/stat-01-perovskite/`) containing:
- `reference.png` — the ground-truth figure
- `data/` — figure-specific dataset (statistical only; minimal columns/rows needed to draw the figure)
- `paper.pdf` — source paper, where available

## catalog.csv columns

`id, category, field, paper_title, paper_doi, source_type, figure_ref, figure_desc, prompt, dataset_dir, dataset_format, dataset_link, reproduction_note, reference_figure, prompt_status, figure_status, figure_provenance`

## Figure provenance (statistical)

- **paper_original (11):** figure cropped from the source paper PDF / official figure file.
- **reproduced_from_data (5):** the figure exists in the source paper but the original was inaccessible (paywall / figure-less PDF), so it was faithfully redrawn from the same underlying data. `figure_provenance` records this per item.

## Usage

```bash
python3 build_manifest.py        # rebuild manifest.jsonl from catalog.csv
python3 tests/test_build_manifest.py
```

`manifest.jsonl` resolves each item's prompt, dataset, and reference figure with `has_dataset` / `has_reference` flags for direct loading.
