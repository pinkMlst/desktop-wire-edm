from pathlib import Path
p = Path("project files")
s = p.read_text()
start = s.find("    # Concave fillet R 3 under the pulley ear")
end = s.find("    m -= box(XC - 2.0, XC + 2.0, YW - 3.0, YW + 39.0, Z_RUN - 2.0, Z_RUN + 2.0)")
print("block", start, end)
block = s[start:end]
s = s[:start] + s[end:]
# insert before final return of build_08c
marker = "    m = m + front_bridge + rear_bridge\n"
print("marker", s.count(marker))
# place after neck
neck = "    neck = box(149.1, 150.9, 179.7, 181.3, 97.5, 166.2)\n    m = m + neck\n"
print("neck", s.count(neck))
if s.count(neck) != 1:
    raise SystemExit("neck missing")
s = s.replace(neck, neck + block, 1)
p.write_text(s)
print("moved", len(block))
