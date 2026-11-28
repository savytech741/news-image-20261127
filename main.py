#!/usr/bin/env python3
"""news-image-20261127: write one image summing up 27 November 2026's world news.

Deterministic and offline: copies the image shipped in assets/entry.png to
/output/entry.png. No network, no randomness, no timestamps in the output,
so two runs write byte-identical files.

The image is a newspaper front page, "THE WORLD IN ONE DAY — Friday,
27 November 2026", drawn at build time by build_poster.py from news
verified for that day (Associated Press, Reuters, Kyiv Post, UN FAO/WFP):
  - EU summit ends with no deal on the 2028-2034 budget or Ukraine's
    EUR45bn loan (24 states backed it; decision deferred to December)
  - Houthi strike on Saudi Aramco's Jazan refinery kills one worker;
    US Navy disables a ship defying the Iran blockade; Brent near $98
  - Russia launches 155 drones at Ukraine overnight; 110 downed, one
    killed in Zaporizhzhia
  - Thanksgiving storm cuts power to 800,000+ on the US East Coast
  - UN: hunger to worsen in 16 hotspots; famine risk in Sudan and
    South Sudan; Borno State, Nigeria, among the highest-concern areas
  - Also: New Zealand parliament deadlocked 65-65; Gaza strikes kill
    five; Spain votes Sunday; Duterte's ICC trial opens Monday
"""

import hashlib
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "assets" / "entry.png"
DEST = Path("/output") / "entry.png"


def sha256_of(path: Path) -> str:
    """Return the hex SHA-256 digest of a file's bytes."""
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_copy(source: Path, dest: Path) -> str:
    """Check the written copy matches the shipped asset byte-for-byte.

    Returns the matching SHA-256 hex digest; raises SystemExit if the
    written file differs from the asset.
    """
    expected = sha256_of(source)
    actual = sha256_of(dest)
    if actual != expected:
        raise SystemExit(
            f"self-check failed: {dest} hash {actual} != asset hash {expected}"
        )
    return actual


def main() -> None:
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    digest = verify_copy(SOURCE, DEST)
    print(f"wrote {DEST} ({DEST.stat().st_size} bytes) sha256={digest}")


if __name__ == "__main__":
    main()
