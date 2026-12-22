# code-talk-back-v2: print the line and write it to entry and output
# Files get the exact UTF-8 bytes of the printed line; no OS newline translation.
from pathlib import Path
s = "Please stop force-pushing my childhood away every time you don't like how you raised me."
print(s)
for name in ("entry.txt", "output.txt"):
    ok = False
    for p in (Path("/output") / name, Path(name)):
        try: p.write_bytes(s.encode("utf-8")); ok = True; break
        except OSError: pass
    if not ok: raise SystemExit(f"failed to write {name}")
raise SystemExit(0)
