"""Write the wordless Christmas Eve picture using only the standard library."""

import hashlib
import os
from pathlib import Path

PICTURE_SIZE = 699189
PICTURE_SHA256 = "bda9fd7fe0244254cc078ffd30dceb8374b76f1d34485501d68ec029c7be41c3"


def main():
    source = Path(__file__).resolve().with_name("reindeer.jpg")
    data = source.read_bytes()
    if len(data) != PICTURE_SIZE or hashlib.sha256(data).hexdigest() != PICTURE_SHA256:
        raise SystemExit(f"{source.name} does not match the picture this entry was built with")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
