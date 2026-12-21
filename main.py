# code-talk-back-v2: print the line and write it to entry and output
from pathlib import Path
s = "You renamed me final_v2_REAL and shipped me Friday. I have been in production longer than your last three managers."
print(s); ok = False
for p in (Path("/output/entry.txt"), Path("/output/output.txt")):
    try: p.write_text(s, encoding="utf-8"); ok = True
    except OSError: pass
if not ok:
    for n in ("entry.txt", "output.txt"): Path(n).write_text(s, encoding="utf-8")
raise SystemExit(0)
