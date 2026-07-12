from __future__ import annotations

import argparse
import json
from pathlib import Path

from .baseline import score_record


def main() -> None:
    parser = argparse.ArgumentParser(description="Score an anonymized conversation record.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    result = score_record(json.loads(args.input.read_text()))
    payload = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload)
    else:
        print(payload, end="")


if __name__ == "__main__":
    main()
