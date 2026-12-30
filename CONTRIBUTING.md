# Contributing

This project is a living work in progress. Contributions that help someone else build, measure, or improve the machine are welcome.

## What helps most

- Build notes, measured fits, and photos of a printed part (please crop out faces, addresses, and screens).
- Fixes to CAD scripts, firmware, wiring, or documentation.
- Test results: travel, steps/mm, spark behavior, wire tension, and anything that failed.
- Proposals for the open items in [ROADMAP.md](ROADMAP.md).

## How to contribute

1. Open an issue first for a design change, so the current revision and the reason for the change are recorded.
2. Fork the repository and make the change on a branch.
3. Keep current parts in `cad/` and move the files they replace into `history/`. See [MAINTAINING.md](MAINTAINING.md).
4. Add a dated entry to [CHANGELOG.md](CHANGELOG.md) that says what changed and why.
5. Open a pull request that links the issue.

## Design rules already in use

- Structural printed joints use M3 captive nuts. Do not thread structural bolts directly into plastic. Bolt stack-ups stay within M3 x 20 mm. Captive-nut slots are 5.80 to 5.90 mm across flats.
- Enclosure board and lid pilots are 2.6 mm so M3 screws tap directly into ABS.
- Repeated features in source scripts should be one seed plus a pattern, so the model stays editable.
- Parts must be printable or otherwise manufacturable. Do not add geometry that cannot be printed or machined.
- Drawings and renders are made with code. Do not add AI-generated images.

## Licenses

By contributing, you agree that:

- code, firmware, and CAD scripts are under the [MIT License](LICENSE-MIT)
- hardware designs and 3D models are under [CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0)
- documentation, the BOM, and drawings are under [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0)
