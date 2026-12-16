import os
from pathlib import Path

ENTRY = "3:02 a.m.: production is down. It hit snooze; we didn't. Your data is safe, rollback underway, next update at 3:20."

# The gate takes UTF-8 text of 1 to 140 characters, one line, not only
# white space. Fail loudly here rather than ship an invalid entry.
assert ENTRY.strip(), "entry must not be blank"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, limit is 140"

def main():
    # Grader runs with no env override and expects /output/entry.txt;
    # MAKEFUN_OUTPUT_DIR lets a local run write somewhere writable.
    # An empty override counts as unset, not as the current directory.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
