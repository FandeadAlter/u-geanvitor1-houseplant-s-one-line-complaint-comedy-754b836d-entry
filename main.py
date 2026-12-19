#!/usr/bin/env python3
"""The text a houseplant sends after a week without water.

The line is assembled from three named beats so the joke's construction
is visible: the neglect, the witnessed betrayal, and the twist.
"""

import os

# Beat 1 — opening: the neglect, stated flatly, with the exact duration.
OPENING = "Seven days dry, and three nights I watched, six inches away,"

# Beat 2 — escalation: the owner found water, repeatedly, for something else.
ESCALATION = "as you boiled water for 2 a.m. instant noodles"

# Beat 3 — consequence/twist: both parties live in a pot; only one is hydrated.
TWIST = "only one of us in a pot gets hydrated."


def build_line() -> str:
    """Join the beats into the single text message."""
    return f"{OPENING} {ESCALATION} — {TWIST}"


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
