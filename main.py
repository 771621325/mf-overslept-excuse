"""The funniest excuse you overslept with, 120 characters at most.

Five alarms forming a union and negotiating snooze rights turns a
personal failure into collective bargaining — the sleeper never stood
a chance against organized labour.
"""

import os

LINE = (
    "I set five alarms; they formed a union, negotiated snooze "
    "rights, and collectively decided I needed rest."
)


def write_entry(text: str) -> str:
    """Write the entry text where the grader reads it."""
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 120, len(LINE)
    print(write_entry(LINE))
    print(LINE)
