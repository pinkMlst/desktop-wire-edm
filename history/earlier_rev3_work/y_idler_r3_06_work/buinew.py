# ================= 06 Y right roller yoke + riser + bridge (608-ZZ rollers on bar_R, centre X 290) =================
XR = 290.0
M8_06 = 8.35          # : r3_06 axle bores opened from dia 8.20 (global M8) to dia 8.35 slip fit (local only)
CHEEK_Z0_06 = 21.5     # : both clevis cheeks trimmed up from Z 8.0 to Z 21.5 (1.5 mm clear above bar top Z 20.0)
BR_TOP_06 = 120.0     # : top bridge thickened 12 -> 14 mm upward (Z 106..120)
def build_06():
    """ redesign (built in pre-mirror coords; scene mirrors X -> 300 - X onto bar_L). Prints yfront, support-free:
    every added feature is an X-Z profile extruded uniformly along Y.
    - clevis cheeks Z 21.5..49 (no contact with bar_L sides); clevis inner gap unchanged (inner faces pre X 279.4 / 300.6)
    - outer riser moved outboard onto the inner clevis cheek, pre X 271.4..279.4 (post X 20.6..28.6, 8.0 thick):
      removes the S-bend shelf, opens the tank-rim slot to 27.6 mm (post X 28.6..56.2)
    - 45 deg outboard gusset from the clevis roof (Z 49) up the riser outboard face to Z 70.2, pre X 279.4..300.6
    - 45 deg haunches (3.0 mm) at both top inside corners of the inverted-U arch, Z 103..106 (above rim top 102.8)
    - 45 deg lead-in chamfers at the slot entry: riser bottom (2.5 mm) and captive-pad bottom (1.5 mm, below nut slots Z 44)
    - top bridge Z 106..120; M8 bores dia 8.35; captive-nut slots and U-table leg seat unchanged"""
    cy = CY0
    o = XR - 330.0                                            # Rev 2/3L yoke was built around bar_R centre X 330
    rl0 = TB_X1 - LEG_W                                       # 236.8
    RS0, RS1 = 271.4, 279.4                                   # new outer riser (post X 20.6..28.6)
    y0, y1 = cy - 30.0, cy + 30.0
    m = box(RS0, 347.2 + o, y0, y1, 43, 49)                    # clevis roof (no inboard shelf any more)
    m += box(312.8 + o, 319.4 + o, y0, y1, CHEEK_Z0_06, 49)    # inner clevis cheek
    m += box(340.6 + o, 347.2 + o, y0, y1, CHEEK_Z0_06, 49)    # outer clevis cheek
    m += box(RS0, RS1, y0, y1, 43, BR_TOP_06)                  # outer riser on the inner clevis cheek
    m += box(rl0, RS1, y0, y1, 106, BR_TOP_06)                 # top bridge, 14 mm thick
    m += box(rl0, TB_X1, y0, y1, 41, BR_TOP_06)                # U-table leg (unchanged footprint)
    # outboard 45 deg gusset: roof top Z 49 across the clevis up to Z 70.2 on the riser outboard face
    m += prism_xz([(RS1, 49.0), (300.6, 49.0), (RS1, 49.0 + (300.6 - RS1))], y0, y1)
    # top inside corner haunches, 3.0 mm, Z 103..106
    m += prism_xz([(RS0, 106.0), (RS0, 103.0), (RS0 - 3.0, 106.0)], y0, y1)
    m += prism_xz([(TB_X1, 106.0), (TB_X1, 103.0), (TB_X1 + 3.0, 106.0)], y0, y1)
    for dy in (-20.0, 20.0):
        m -= cyl_x(M8_06, 311 + o, 349 + o, cy + dy, 31.0)
    m = captive_leg(m, cy, TB_X1, rl0, +1.0, y0, y1)   # Rev 3.5c captive nuts (outboard = +X before the scene mirror), 5.80 mm slots unchanged
    # lead-in chamfers at the slot entry (after captive_leg so the pad is included)
    m -= prism_xz([(RS0 - 0.1, 42.9), (RS0 - 0.1, 45.5), (RS0 + 2.5, 42.9)], y0 - 1, y1 + 1)          # riser bottom, 2.5 mm
    pad_out = TB_X1 + CN_PAD                                                                          # 246.3, slot-facing pad face
    m -= prism_xz([(pad_out + 0.1, 40.9), (pad_out + 0.1, 42.5), (pad_out - 1.5, 40.9)], y0 - 1, y1 + 1)  # pad bottom, 1.5 mm
    return m

