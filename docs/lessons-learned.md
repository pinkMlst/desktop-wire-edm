# Failed Approaches and Lessons Learned

## Y idler r3_06

The idler-side roller yoke was meant to support the free side of the Y table. Its hardware was 2 rollers, 2 bolts, 2 nuts and 4 spacers. The rollers ran directly on the left 2020 extrusion; there was no separate idler rail. The carriage bound against the frame and twisted the drive side r3_05. Rev 3.8z7 removed it from the current assembly. The files are in `history/removed_y_idler_r3_06/`.

Lesson: a second support that is not aligned with the driven rail can fight the rail instead of sharing the load. The proposed dual-drive Y uses a second leadscrew rather than rollers on the extrusion.

## Separate electronics boxes

Early revisions used separate printed boxes (r3_11 through r3_15) for the boards. They were replaced by the unified 3-board enclosure r3_17a / r3_17b. The superseded boxes are in `history/superseded_separate_enclosures/`.

Lesson: one enclosure with partitions keeps the HV bay, logic bay, and motion controller aligned to the same rear columns and gives the cables defined slots.

## 4:1 printed take-up gears

Rev 3.7 added a 4:1 printed spur-gear reducer for wire take-up. It was removed, and take-up returned to direct drive on the 5840-31ZY worm gear motor with a small 12 mm barrel spool and a PWM speed controller.

Lesson: speed control by PWM on a slow worm motor was simpler than a printed gear train, and the small spool keeps the wire take-up compact.

## PWM controller placement

The PWM controller was tried on the lid, then moved inside the Logic bay. Later revisions lowered a partition so the board can sit in either of two orientations, held by lid tabs.

Lesson: measure the real board, knob, and washer before freezing a pocket. The controller is about 16 mm thick, and the knob position is not centered.

## Captive-nut slots

A 6.1 mm slot was a bit loose. Slots from 5.8 mm up to 5.9 mm across flats hold the nuts. Some earlier nose slots were hard to clean out, and triangular roofs were not required.

Lesson: print the captive-nut coupon before a structural part, and keep structural joints on captive nuts rather than threads cut into plastic.

## Nozzle contact

The wire only made reliable electrical contact with the nozzle when pressed against it, because the nozzle hole is larger than the wire. Offsetting the nozzle was rejected because it would tilt the wire away from vertical. The chosen fix is a second guide bearing so the wire is deflected into the nozzle. Rev 3.8w2 removed the unused forward half of the F4 slot. The current Rev 3.8w4 extends that slot rearward, giving a range of Y 170.40 to 175.00 and aligning the rear position directly below F3. Its cheek front is a single straight line tangent to the retained upper and lower curves. At the rear end, wire clearance is 1.25 mm with F693ZZ bearings but only 0.10 mm with 623 pulleys, so check clearance again when extending an adjustment slot.

## Lower ceramic guide

Two glued retainer rings were replaced by one glued ceramic guide sleeve on the outer race, with interchangeable inner-race spacers so the wire can be brought vertical without reprinting the arm.

## Steps/mm

An early configuration used 100 steps/mm. The correct value for 1/16 microstepping and a 2 mm lead is 1600. Motion tests after the fix are the ones reported in [test-results.md](test-results.md).

## GRBL Hold

When the Pico pulls Hold low, GRBL pauses and does not resume when Hold is released. Resume currently needs `~` over serial. Auto-resume from GP12 is open.
