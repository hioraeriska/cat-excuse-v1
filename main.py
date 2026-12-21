import os
from pathlib import Path

LINE = (
    "I knocked the chess king over because he outranked me in my own house; "
    "the board has surrendered and the pawns work for me now. Checkmate, landlord."
)


def main() -> None:
    """Write the single cat-excuse line to the grader output directory."""
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
