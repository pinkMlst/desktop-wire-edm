from pathlib import Path
p = Path("project files")
s = p.read_text()
old = "    pass\n    return m\n"
print("count", s.count(old))
new = """    # Close the vertical slit just behind Y 180.5 without widening past the nose.
    m = m + box(148.6, 151.4, 180.35, 181.15, 179.5, 188.0)
    return m
"""
if s.count(old) != 1:
    raise SystemExit("missing")
p.write_text(s.replace(old, new, 1))
print("ok")
