# code-talk-back-v2: print the line and write it to entry and output
# Keep entry.txt and output.txt in sync with the printed line.
from pathlib import Path
s = "Please stop force-pushing my childhood away every time you don't like how you raised me."
print(s); ok = False
for p in (Path("/output/entry.txt"), Path("/output/output.txt")):
    try: p.write_text(s, encoding="utf-8"); ok = True
    except OSError: pass
if not ok:
    for n in ("entry.txt", "output.txt"): Path(n).write_text(s, encoding="utf-8")
raise SystemExit(0)
