from pathlib import Path
p = Path("project files")
s = p.read_text()
key = "    m = m + front_bridge + rear_bridge\n    return m\n"
print("count", s.count(key))
add = """    m = m + front_bridge + rear_bridge
    # Keep the lower stem joined through the nose tip without a zero-width pinch.
    # Neck stays below Z 166 so it does not enter the F3 pulley (pulley Z 170..180).
    neck = box(149.1, 150.9, 179.7, 181.3, 97.5, 166.2)
    m = m + neck
    return m
"""
if s.count(key) != 1:
    raise SystemExit("key missing")
p.write_text(s.replace(key, add, 1))
print("ok")
