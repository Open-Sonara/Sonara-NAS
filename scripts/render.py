"""Write docker-compose.yml with the variables from an env file filled in, for platforms that don't read .env files
(TrueNAS SCALE's "Install via YAML").

    python scripts/render.py truenas/.env > truenas/sonara.yaml

Supports the forms the compose file uses: ``${VAR}``, ``${VAR:-default}``, ``${VAR-default}`` (an empty VAR in the env file
stays empty: that turns a registry off) and ``${VAR:?message}`` (an error when VAR is empty). Only the standard library is needed.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERN = re.compile(r"\$\{([A-Z0-9_]+)(?:(:-|:\?|-)([^}]*))?\}")


def read_env(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        values[key.strip()] = value
    return values


def render(template: str, env: dict[str, str]) -> str:
    missing: list[str] = []

    def replace(m: re.Match[str]) -> str:
        name, op, arg = m[1], m[2], m[3] or ""
        value = env.get(name, "")
        if value:
            return value
        if op == "-":
            return "" if name in env else arg
        if op == ":?":
            missing.append(f"{name}: {arg}")
            return ""
        return arg if op == ":-" else ""

    out = PATTERN.sub(replace, template)
    if missing:
        raise SystemExit("missing values:\n  " + "\n  ".join(missing))
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    env = read_env(Path(argv[1]))
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # a Windows console may not know the file's characters
    sys.stdout.write(render((ROOT / "docker-compose.yml").read_text(encoding="utf-8"), env))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
