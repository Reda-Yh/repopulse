"""CLI entrypoint for RepoPulse — Live GitHub Star & README Conversion Auditor."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from repopulse.core import analyze_target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="repopulse", description="RepoPulse — Live GitHub Star & README Conversion Auditor")
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd_name in ("scan", "analyze"):
        cmd = sub.add_parser(cmd_name, help=f"{cmd_name.title()} a target path")
        cmd.add_argument("path", nargs="?", default=".", help="Path to inspect")
    args = parser.parse_args(argv)

    report = analyze_target(Path(args.path))
    print(json.dumps(report.to_dict(), indent=2))
    return 0
