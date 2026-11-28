"""Copy docker-compose.yml from Open-Sonara/Sonara, or check that this repository's copy is current.

    python scripts/sync_compose.py            # update docker-compose.yml from main
    python scripts/sync_compose.py --check    # fail when it differs
    python scripts/sync_compose.py --ref v1.0.0

Every platform folder uses this one compose file with its own .env.example, so there is only one copy to keep
current. Only the standard library is needed.
"""

from __future__ import annotations

import argparse
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://raw.githubusercontent.com/Open-Sonara/Sonara/{ref}/docker-compose.yml"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--ref", default="main", help="branch, tag or commit of Open-Sonara/Sonara")
    parser.add_argument("--check", action="store_true", help="fail when the copy differs")
    args = parser.parse_args()
    url = URL.format(ref=args.ref)
    with urllib.request.urlopen(url, timeout=30) as response:  # noqa: S310 - a fixed https address
        upstream = response.read()
    target = ROOT / "docker-compose.yml"
    current = target.read_bytes() if target.exists() else b""
    if args.check:
        if current.replace(b"\r\n", b"\n") != upstream.replace(b"\r\n", b"\n"):
            print(f"docker-compose.yml differs from {url}; run scripts/sync_compose.py", file=sys.stderr)
            return 1
        print("docker-compose.yml is current")
        return 0
    target.write_bytes(upstream)
    print("unchanged" if current == upstream else f"updated docker-compose.yml from {url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
