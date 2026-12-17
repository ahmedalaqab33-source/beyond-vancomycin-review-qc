"""Audit one prespecified independent-comparisons set. No estimation."""
import csv
import sys
from pathlib import Path

FIELDS = "pool study population intervention comparator endpoint window".split()


def audit(stream):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("Unexpected columns or order")
    seen, errors, arms, pools = set(), [], {}, {}
    for line, cells in enumerate(reader, 2):
        row = tuple(s.strip().casefold() for s in cells)
        if len(row) != len(FIELDS) or not all(row):
            raise ValueError(f"Invalid field count or blank value at record {line}")
        pool, study, population, intervention, comparator, endpoint, window = row
        if row in seen:
            errors.append((line, "duplicate comparison"))
            continue
        seen.add(row)
        if pools.setdefault(pool, (endpoint, window)) != (endpoint, window):
            errors.append((line, "inconsistent endpoint or window"))
        if intervention == comparator:
            errors.append((line, "identical arms"))
        for arm in sorted({intervention, comparator}):
            key = (pool, study, population, arm)
            prior = arms.setdefault(key, line)
            if prior != line:
                errors.append((line, f"arm shared with record {prior}"))
    if not seen:
        raise ValueError("No comparisons")
    return errors


def main(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        errors = audit(stream)
    for line, message in errors:
        print(f"Record {line}: {message}")
    print(f"{len(errors)} flags")
    return int(bool(errors))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python pools.py comparisons.csv")
    try:
        sys.exit(main(sys.argv[1]))
    except (ValueError, csv.Error, OSError) as exc:
        sys.exit(f"Check input ({type(exc).__name__})")
