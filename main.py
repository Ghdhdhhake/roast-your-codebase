#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

The contest asks for one line, at most 180 characters, roasting the
entrant's own messy codebase with real wit. The sealed scorer only
accepts 1 to 180 characters, so the assert below enforces that cap
before any file is written.

The roast's angle is specific, not a vague "your code is bad" insult:
a setup script that does not set anything up, and the one person who
understood it has already left the company. The README promises an
easy start; the script is a 400-line apology; the punchline is a dead
colleague nobody can ask anymore. One line, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the setup script that ends by sending you to a departed Dave.
# 113 characters: comfortably inside the gate, so every word earns its place.
ENTRY = "The README says 'just run setup.sh' — a 400-line apology that ends by telling you to ask Dave, who left in March."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 180
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
