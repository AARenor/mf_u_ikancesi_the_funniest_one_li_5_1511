import os
import sys
from pathlib import Path


TEXT = "I'm away until Monday. My sourdough starter has taken over my desk, answered two emails, and asked not to be fed before noon."


def output_dir() -> Path:
    return Path(os.getenv("MAKEFUN_OUTPUT_DIR", os.getenv("OUTPUT_DIR", "/output")))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
