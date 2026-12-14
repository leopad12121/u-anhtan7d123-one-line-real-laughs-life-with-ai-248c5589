"""One Line, Real Laughs: Life With AI Assistants — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'My AI assistant remembers everything I said in March and nothing about the meeting starting now.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
