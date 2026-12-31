# Roadmap and TODO

Open work on the desktop wire EDM. Each open item has a GitHub issue.

## Open

- [ ] [Limit switches and printed mounts](https://github.com/pinkMlst/desktop-wire-edm/issues/3). The enclosure Y-stepper cable slot is already widened for limit-switch leads. See [#3](https://github.com/pinkMlst/desktop-wire-edm/issues/3).
- [ ] [Reflash GRBL for XY-only homing](https://github.com/pinkMlst/desktop-wire-edm/issues/4), so homing does not expect a Z axis.
- [ ] [Pico touch-off on the Probe / SCL pin](https://github.com/pinkMlst/desktop-wire-edm/issues/5), for setting work coordinates from wire contact.
- [ ] [Auto-resume a GRBL Hold from Pico GP12](https://github.com/pinkMlst/desktop-wire-edm/issues/6), so motion continues after a short clears without sending `~` by hand.
- [ ] Set `$130` and `$131` to the measured travel (about 145 mm X and 98 mm Y) instead of the current 150 and 110. [#7](https://github.com/pinkMlst/desktop-wire-edm/issues/7).
- [ ] Stiffen the r3_05 drop leg, the drive-side Y riser that now carries the U-table alone. [#8](https://github.com/pinkMlst/desktop-wire-edm/issues/8).
- [ ] Y idler side. Without r3_06 the table is a one-sided cantilever and is somewhat flimsy. Proposed fix: a second Y stepper and leadscrew on the idler side (dual-drive Y). [#1](https://github.com/pinkMlst/desktop-wire-edm/issues/1).
- [ ] Workpiece holding. Tied to the Y idler issue. Current parts are the r3_07 U-table and the r3_07c small-part holder. [#2](https://github.com/pinkMlst/desktop-wire-edm/issues/2).

## Done recently

- [x] Motion calibration: steps/mm set to 1600 on both axes.
- [x] Unified 3-board enclosure through Rev 3.8z6.
- [x] Y idler r3_06 removed from the current scene in Rev 3.8z7 and archived.
- [x] r3_08c Rev 3.8w4 accepted: F4 slot extended to Y 170.40 to 175.00 and cheek front simplified to one straight tangent line. Printing in Hyper PLA together with r3_09 Rev 3.8w.
- [x] r3_08c shortened F4 slot chosen, Rev 3.8w2 (superseded by Rev 3.8w4).
