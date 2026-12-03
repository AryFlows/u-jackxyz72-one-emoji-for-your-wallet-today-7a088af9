import os
from pathlib import Path

# U+1FAA4 MOUSE TRAP: the wallet took the bait. Built from the codepoint so
# the single emoji survives any source-encoding round-trip byte for byte.
ENTRY = chr(0x1FAA4)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
