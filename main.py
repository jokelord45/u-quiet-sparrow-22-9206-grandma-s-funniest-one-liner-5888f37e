"""Grandma's Funniest One-Liner (make.fun entry).

Writes one line (gate: 1-120 UTF-8 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

# Grandma's voice: sweet setup, gentle matchmaking mischief, signed off
# with a kiss. The weather app becomes her unwitting wingman.
ENTRY = (
    "Sweetie, you're my phone wallpaper, so every time I check the "
    "weather I tell the rain you're single. Love, Grandma x"
)
MAX_CHARS = 120


def validate(entry: str) -> None:
    """Check the gate and the brief before anything is written."""
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry, "entry must be exactly one line"
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars > {MAX_CHARS}"
    assert "Grandma" in entry, "must sound like a grandma's text"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back: the grader must see exactly the validated text, mode 0644.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY
    assert os.stat(path).st_mode & 0o777 == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
