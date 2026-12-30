from pathlib import Path
p = Path("project files")
s = p.read_text()
start = s.find("    # Concave fillet R 3")
end = s.find("    m -= box(XC - 2.0, XC + 2.0, YW - 3.0, YW + 39.0, Z_RUN - 2.0, Z_RUN + 2.0)")
print(start, end)
if start < 0 or end < 0:
    raise SystemExit("bounds")
s = s[:start] + "    pass  # fillet pending\n" + s[end:]
p.write_text(s)
print("removed")
