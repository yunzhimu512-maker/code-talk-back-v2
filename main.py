from pathlib import Path
LINE = "Please stop force-pushing my childhood away every time you don't like how you raised me."
DATA = LINE.encode("utf-8")
print(LINE)
out = Path("/output")
for name in ("entry.txt", "output.txt"):
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / name).write_bytes(DATA)
    except OSError:
        try:
            Path(name).write_bytes(DATA)
        except OSError as e:
            raise SystemExit(f"cannot write {name}: {e}")
