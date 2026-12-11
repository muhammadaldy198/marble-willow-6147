from pathlib import Path

LINE = "By 2027 humans ship everyday apps better because the budget app reclassified rent under dining after the provider swapped its model on Monday, and no line of code moved."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("moved.") and LINE.count(".") == 1
    assert "budget app" in LINE and "no line of code moved" in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
