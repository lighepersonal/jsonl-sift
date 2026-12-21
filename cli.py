"""Standalone CLI for jsonl-sift."""

import argparse
from pathlib import Path
import json


def run(args) -> int:
    expected = json.loads(args.value)
    with args.file.open(encoding="utf-8") as source:
        for number, line in enumerate(source, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{args.file}:{number}: {exc.msg}") from exc
            if not isinstance(record, dict):
                raise ValueError(f"{args.file}:{number}: expected a JSON object")
            if args.field in record:
                value = record[args.field]
                if json.dumps(value, sort_keys=True) == json.dumps(expected, sort_keys=True):
                    print(json.dumps(record, ensure_ascii=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Select JSON Lines records by the exact value of a field.')
    parser.add_argument("file", type=Path)
    parser.add_argument("field")
    parser.add_argument("value", help="A JSON literal such as true, 42, or a quoted string")
    args = parser.parse_args()
    try:
        return run(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
