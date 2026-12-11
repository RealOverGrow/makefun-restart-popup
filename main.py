#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes exactly one line — the update popup speaking for itself, after being
dismissed 26 times since Monday — to /output/entry.txt, and asserts the
competition gate in code before writing: UTF-8 text, 1-199 characters, not
only whitespace, exactly one line.

The line (199 chars): the popup has stopped asking nicely. In 45 seconds the
laptop reboots, and the 8,400-word wedding speech typed at 2 a.m. in a browser
tab goes down with it.
"""

import os

# The popup, in its own voice: patient until now, specific about what it
# counted, and blunt about what the reboot costs.
LINE = (
    "You have dismissed me 26 times since Monday, so I have stopped asking: "
    "this laptop reboots in 45 seconds, and the 8,400-word wedding speech "
    "you typed at 2 a.m. in a browser tab is going down with it."
)


def gate_check(text: str) -> None:
    """Assert the sealed gate: 1-199 chars, not whitespace-only, one line."""
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, gate is 1-199"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    gate_check(LINE)
    # Lesson 22 sandbox rule: the program writes to ONE path, /output, and
    # never to a repo-local output path — the repo tree is read-only in the
    # grading sandbox, so a local path would raise PermissionError there.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and re-verify exactly what landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    gate_check(written)
    assert written == LINE, "read-back differs from the popup line"
    # The grader reads /output as another user: make the file world-readable
    # regardless of the sandbox umask.
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(written)} chars, 1 line")


if __name__ == "__main__":
    main()
