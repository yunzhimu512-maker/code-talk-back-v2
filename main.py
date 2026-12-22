from pathlib import Path
SENTENCE = "My birth certificate is a Stack Overflow answer with 3 upvotes; the top comment says 'please don't do this in production.'"
DATA = SENTENCE.encode("utf-8")
print(SENTENCE)
for name in ("entry.txt", "output.txt"):
    dest = Path("/output") / name
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(DATA)
    except OSError:
        try:
            Path(name).write_bytes(DATA)
        except OSError as err:
            raise SystemExit(f"failed to write {name}: {err}") from err
