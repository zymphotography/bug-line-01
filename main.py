"""Emit the entry: a bug report where the reporter caused the bug."""

from pathlib import Path

LINE = (
    "Bug: smoke alarm won't stop beeping since I took its battery out "
    "to stop the beeping. It's in the trash now, "
    "beeping at the raccoons."
)


def emit() -> None:
    target = Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE, flush=True)


if __name__ == "__main__":
    emit()
