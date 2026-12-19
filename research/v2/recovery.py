"""Synthetic crash boundaries. Durable local cursor and external sink are separate."""
import sqlite3
import tempfile
from pathlib import Path

def execute(root, mode, boundary):
    state = root / "cursor"
    sink = root / "sink.db"
    for attempt in range(2):
        if state.exists():
            break
        if mode == "early":
            state.write_text("done")
        if attempt == 0 and boundary == "before":
            continue
        db = sqlite3.connect(sink)
        with db:
            db.execute("CREATE TABLE IF NOT EXISTS effects (key TEXT UNIQUE)")
            db.execute("INSERT OR IGNORE INTO effects VALUES (?)",
                       ("task:1" if mode == "dedup" else f"attempt:{attempt}",))
        db.close()
        if attempt == 0 and boundary == "after":
            continue
        state.write_text("done")
    # Separate observer checks committed rows, independent of the cursor.
    if not sink.exists():
        return 0
    db = sqlite3.connect(sink)
    count = db.execute("SELECT COUNT(*) FROM effects").fetchone()[0]
    db.close()
    return count

if __name__ == "__main__":
    for mode, expected in [("early", [1, 0, 1]), ("late", [1, 1, 2]), ("dedup", [1, 1, 1])]:
        counts = []
        for boundary in ("normal", "before", "after"):
            with tempfile.TemporaryDirectory() as tmp:
                counts.append(execute(Path(tmp), mode, boundary))
        print(mode, counts)
        assert counts == expected
