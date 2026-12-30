# Roadmap and TODO

Open work on the desktop wire EDM. Each open item has a GitHub issue.

## Open

- [ ] Limit switches and printed mounts. The enclosure Y-stepper cable slot is already widened for limit-switch leads. See the limit-switch issue.
- [ ] Reflash GRBL for XY-only homing, so homing does not expect a Z axis.
- [ ] Pico touch-off on the Probe / SCL pin, for setting work coordinates from wire contact.
- [ ] Auto-resume a GRBL Hold from Pico GP12, so motion continues after a short clears without sending `~` by hand.
- [ ] Set `$130` and `$131` to the measured travel (about 145 mm X and 98 mm Y) instead of the current 150 and 110.
- [ ] Stiffen the r3_05 drop leg, the drive-side Y riser that now carries the U-table alone.
- [ ] Y idler side. Without r3_06 the table is a one-sided cantilever and is somewhat flimsy. Proposed fix: a second Y stepper and leadscrew on the idler side (dual-drive Y). See issue #1.
- [ ] Workpiece holding. Tied to the Y idler issue. Current parts are the r3_07 U-table and the r3_07c small-part holder.

## Done recently

- [x] Motion calibration: steps/mm set to 1600 on both axes.
- [x] Unified 3-board enclosure through Rev 3.8z6.
- [x] Y idler r3_06 removed from the current scene in Rev 3.8z7 and archived.
- [x] r3_08c shortened F4 slot chosen, Rev 3.8w2.
