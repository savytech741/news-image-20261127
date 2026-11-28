#!/usr/bin/env python3
"""news-image-20261127 -- world-news front page for 27 November 2026.

Copies the pre-rendered poster (assets/entry.png) to /output/entry.png
and verifies it with a SHA-256 self-check. Deterministic, stdlib-only,
no network access.
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "assets", "entry.png")
DESTINATION = "/output/entry.png"

# SHA-256 of assets/entry.png, recorded at build time.
EXPECTED_SHA256 = "cc455e494a335aeed5a8ec9e0f7c6b689cf1128aeec8dce4ad7442cd0b8ecf0b"


def sha256_of(path):
    """Return the hex SHA-256 digest of the file at ``path``."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    """Copy the poster to /output/entry.png, verifying its hash."""
    if not os.path.isfile(SOURCE):
        print("error: source poster not found: %s" % SOURCE, file=sys.stderr)
        return 1

    source_hash = sha256_of(SOURCE)
    if source_hash != EXPECTED_SHA256:
        print("error: source poster hash mismatch", file=sys.stderr)
        print("  expected: %s" % EXPECTED_SHA256, file=sys.stderr)
        print("  actual:   %s" % source_hash, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)

    written_hash = sha256_of(DESTINATION)
    if written_hash != EXPECTED_SHA256:
        print("error: written poster hash mismatch", file=sys.stderr)
        return 1

    size = os.path.getsize(DESTINATION)
    print("wrote %s (%d bytes, sha256 %s)"
          % (DESTINATION, size, written_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
