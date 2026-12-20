#!/usr/bin/env python3
"""Write one deadpan line from an alarm clock after the fifth snooze."""

from pathlib import Path

ENTRY = "Fifth snooze, so I reported you to your toothbrush, mirror, and shoes by the door — the shoes just left for work without you."


def main() -> None:
    assert 1 <= len(ENTRY) <= 139
    assert "\n" not in ENTRY and "\r" not in ENTRY
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
