"""Write a one-line excuse for being late to /output/entry.txt.

The excuse blames a workplace vote: the calendar accepted the meeting,
the alarm declined it, and the speaker lost two to one. One sentence,
punch word last, well under the 200-character gate.
"""

import os

EXCUSE = (
    "Sorry, my calendar accepted the meeting, "
    "my alarm declined it, and I was outvoted."
)


def write_entry() -> str:
    """Write the excuse as a single line and return the path used."""
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in line, "excuse must be exactly one line"
    for target in ("/output/entry.txt", "entry.txt"):
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            # Read back and confirm the gate shape before reporting success:
            # one non-empty line, within the character budget, valid UTF-8.
            with open(target, encoding="utf-8") as handle:
                written = handle.read()
            lines = written.splitlines()
            assert lines == [line], "entry.txt must hold exactly the one line"
            assert written == line + "\n", "entry.txt must end with one newline"
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the working directory")


if __name__ == "__main__":
    print(write_entry())
