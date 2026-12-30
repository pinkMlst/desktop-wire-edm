
p = "project files"
s = open(p).read()
old_roll = 'add(f"rollR{i}", tube_x(22, 8, 291.93, 299.00, cy+dy, 31.0), "hw", COL["hw"], "y", "608ZZ roller 7.07 wide on bar_L, shifted outboard by the uneven spacers", G)'
new_roll = 'add(f"rollR{i}", tube_x(22, 8, 286.465, 293.535, cy+dy, 31.0), "hw", COL["hw"], "y", "608ZZ roller 7.07 wide on bar_L, centered over the T-slot (final X 6.465..13.535, centre X 10.0)", G)'
old_i = '        # : uneven inner-race spacers r3_06c thick 12.53 (inboard) + r3_06b thin 1.60 (outboard, nut side), bearing 7.07 wide at final X 1.00..8.07\n        add(f"rspcI{i}", tube_x(11.6, 8.4, 279.40, 291.93, cy+dy, 31.0), "hw", "#f4a261", "y", "r3_06c thick spacer 12.53 mm (inboard, inner race only)", G)\n        add(f"rspcO{i}", tube_x(11.6, 8.4, 299.00, 300.60, cy+dy, 31.0), "hw", "#f4a261", "y", "r3_06b thin spacer 1.60 mm (outboard, nut side, inner race only)", G)'
new_i = '        # : centered inner-race spacers r3_06d 7.05 + 7.05 (was  uneven r3_06c 12.53 inboard + r3_06b 1.60 outboard).\n        # Stack 7.05 + 7.07 + 7.05 = 21.17 in the 21.20 clevis gap (0.03 running clearance, 0.015 each side); bearing final X 6.465..13.535.\n        add(f"rspcI{i}", tube_x(11.6, 8.4, 279.415, 286.465, cy+dy, 31.0), "hw", "#f4a261", "y", "r3_06d centered spacer 7.05 mm (inboard, inner race only)", G)\n        add(f"rspcO{i}", tube_x(11.6, 8.4, 293.535, 300.585, cy+dy, 31.0), "hw", "#f4a261", "y", "r3_06d centered spacer 7.05 mm (outboard, inner race only)", G)'
assert s.count(old_roll) == 1 and s.count(old_i) == 1
s = s.replace(old_roll, new_roll).replace(old_i, new_i)
open(p, "w").write(s)
print("scene patched")
