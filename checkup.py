import argparse
import json
import sys


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate key")
        obj[key] = value
    return obj


def invalid(token):
    raise ValueError("nonstandard constant")


def check(lines, required=()):
    count = 0
    for count, raw in enumerate(lines, 1):
        try:
            row = json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                             parse_constant=invalid)
            if not isinstance(row, dict):
                raise ValueError("expected an object")
            missing = sorted(set(required) - row.keys())
            if missing:
                raise ValueError("missing " + ", ".join(missing))
        except UnicodeDecodeError:
            yield count, "invalid UTF-8"
        except (ValueError, RecursionError) as error:
            yield count, str(error)
    if not count:
        yield 0, "empty input"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate JSON Lines objects")
    parser.add_argument("file", type=argparse.FileType("rb"))
    parser.add_argument("--require", action="append", default=[])
    args = parser.parse_args()
    failures = 0
    for number, message in check(args.file, args.require):
        failures += 1
        print(f"line {number}: {message}", file=sys.stderr)
    print(f"{failures} errors", file=sys.stderr)
    sys.exit(int(bool(failures)))
