"""Night Shift Operator: retro-futuristic mission patch.

Writes the mission patch illustration (patch.png, shipped in this
repository) to entry.png in the output directory.
"""

import os
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "patch.png"
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("patch.png is not a PNG file")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
