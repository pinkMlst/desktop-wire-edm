# Removed r3_16 resistor clip

Archived Dec 30, 2026, Rev 3.8z8.

The r3_16 resistor hold-down clip was removed from the wire EDM assembly, together with its M3x8 screw and M3 sliding T-nut at (45, 330).

The 50 W RX24 resistor remains in its existing position at the rear-left corner of the rear base bar. Its mounting ears do not line up with the top slot of that bar, so it needs a new hold-down. See [issue #9](https://github.com/pinkMlst/desktop-wire-edm/issues/9).

Removing the clip eliminates the previous 286.65 mm3 overlap between the r3_18 outside corner bracket and the clip's rear hook.

Contents:

- r3_16_resistor_clip_x1.stl: original MD5 39fba1f89b66221aa8da35e6defae6cd
- _clip34.py: helper script for the clip
- retired_build_r3_16.py.txt: former build_16() definition
- retired_clip_fasteners.py.txt: former fastener definitions

The CAD sources from just before this change are in [history/snapshots/before_rev38z8_resistor_clip_20261230/](../snapshots/before_rev38z8_resistor_clip_20261230/).
