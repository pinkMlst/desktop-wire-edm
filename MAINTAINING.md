# Maintaining this repository

The repository is a living work in progress. New revisions should drop in without rewriting the layout.

## Layout

| Path | What belongs there |
| --- | --- |
| `cad/scripts/` | Current parametric source scripts |
| `cad/stl/` | Current print-ready part STLs |
| `cad/stl/coupons/` | Fit coupons |
| `cad/prototype_thin_abs/` | Thin prototype enclosure, kept for reference |
| `cad/viewer/` | Current viewer scene and offline HTML viewer |
| `cad/MANIFEST.md` | Detailed engineering record of every revision |
| `history/` | Superseded revisions, organized by revision or snapshot |
| `history/removed_y_idler_r3_06/` | Archived Y idler parts removed in Rev 3.8z7 |
| `history/removed_r3_16_resistor_clip/` | Archived resistor clip removed in Rev 3.8z8 |
| `docs/` | Build, wiring, calibration, design notes, tests, lessons |
| `docs/drawings/` | Current drawings |
| `docs/drawings/archive/` | Earlier drawings and study views |
| `docs/images/` | Current code-made renders |
| `firmware/` | Pico MicroPython and GRBL settings |
| `bom/` | BOM.csv and BOM.md |

## Update flow

1. Before changing a current file, copy the previous version into `history/snapshots/before_<revision>_<short_reason>_<yyyymmdd>/`.
2. Edit the current files in `cad/`, `firmware/`, `docs/`, or `bom/`.
3. If a part is retired, move it to `history/` with a short README that says why it was removed and what hardware went with it.
4. Update `cad/MANIFEST.md` with the revision, the reason, and checksums.
5. Add a dated entry at the top of `CHANGELOG.md`.
6. If the change affects the README status, known issues, BOM, or renders, update those in the same commit.
7. Regenerate renders with `cad/scripts/render_repo_views.py` when the current scene changes.
8. Commit with a message that names the revision and the reason.

## Current revision labels

- Assembly scene: Rev 3.8z9 (Y idler r3_06 and resistor clip r3_16 removed).
- Upper nozzle holder r3_08c: Rev 3.8w4 (single straight cheek front, F4 slot Y 170.40 to 175.00).
- Lower arm r3_09: Rev 3.8w.
- Unified enclosure: Rev 3.8z9 (58.2 mm outer depth).
