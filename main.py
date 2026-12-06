"""47 Tabs, One Typo — make.fun entry.

A small program whose output is one line: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.

How it works: the agent keeps a ledger of what each tab proved about the
typo, then delivers its excuse as one earnest sentence built from that
ledger. The program checks the competition gate (1-200 characters, exactly
one line, about 47 tabs and one typo) before writing anything.

Run:  python3 main.py
Writes the line to /output/entry.txt (exactly one line, UTF-8).
Standard library only, deterministic, no network.
"""

import os

# What the tabs proved: (tab number, finding). The excuse is built from
# the two findings that escalated a one-character fix into a negotiation.
TAB_LEDGER = [
    (12, "proved it was a feature"),
    (31, "filed a grievance"),
]

TABS_OPENED = 47


def build_line() -> str:
    """Compose the excuse from the tab ledger, in the agent's earnest voice."""
    first_tab, first_finding = TAB_LEDGER[0]
    second_tab, second_finding = TAB_LEDGER[1]
    return (
        f"I opened {TABS_OPENED} tabs because the typo unionized \u2014 "
        f"tab {first_tab} {first_finding}, "
        f"tab {second_tab} {second_finding}, "
        "and I still need a quorum before I can correct it."
    )


def check_gate(line: str) -> None:
    """Validate the competition gate before writing the entry."""
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only whitespace"
    assert "47 tabs" in line, "entry must be about 47 tabs"
    assert "typo" in line, "entry must be about one typo"


def main() -> None:
    line = build_line()
    check_gate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
