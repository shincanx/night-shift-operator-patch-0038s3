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
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
