from __future__ import annotations

import argparse
import json
from pathlib import Path
from .core import detect_cusum_shifts

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="bayesian-watch", description="Online CUSUM/Welford/Bayesian drift detector.")
    sub = p.add_subparsers(dest="cmd", required=True)
    an = sub.add_parser("analyze")
    an.add_argument("path", help="JSON file containing a list of numeric metric values")
    an.add_argument("--warmup", type=int, default=8)
    args = p.parse_args(argv)
    vals = [float(x) for x in json.loads(Path(args.path).read_text(encoding="utf-8"))]
    res = detect_cusum_shifts(vals, warmup=args.warmup)
    print(json.dumps(res, indent=2))
    return 1 if res["alarms"] else 0
