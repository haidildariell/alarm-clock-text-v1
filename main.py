"""The 5 A.M. Alarm Clock Text-Off entry for make.fun."""

import os
from pathlib import Path

LINE = "5:00 A.M. I rehearsed this beep since 4:47, you slept through dress rehearsal, so congratulations: opening night is in your face."


def validate(line):
    """Check the one-line contest constraints before writing anything."""
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    assert "\r" not in line
    assert line == line.strip()
    assert line.endswith(".")
    return line


def write_best_effort(path, text):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError:
        pass


def main():
    line = validate(LINE)
    text = line + "\n"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_best_effort(Path(output_dir) / "entry.txt", text)
    write_best_effort(Path("entry.txt"), text)
    print(line)


if __name__ == "__main__":
    main()
