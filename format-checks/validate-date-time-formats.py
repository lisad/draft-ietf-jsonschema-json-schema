#!/usr/bin/env python3.11
"""Test examples/date-time-formats.csv against the jsonschema library.

Each case gives a value, one of the "date-time", "date", "time" or
"duration" format attributes, whether the value is valid for that
attribute ("yes" or "no"), and a comment.  The checks are the 2020-12
format checkers in the jsonschema library, which need the library's
"format-nongpl" extra installed.

The CSV records what the spec requires, so a failure can mean the library
disagrees with RFC 3339 rather than that the CSV is wrong.  Several cases
(leap seconds, year zero, some duration forms) are known to fail with the
jsonschema imported below.
"""

import csv
import os
import sys

from jsonschema import Draft202012Validator

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cases_path = os.path.join(base_dir, "examples", "date-time-formats.csv")

checker = Draft202012Validator.FORMAT_CHECKER
formats = ("date-time", "date", "time", "duration")

with open(cases_path, newline="", encoding="utf-8") as f:
    cases = list(csv.DictReader(f))

errors = []

for case in cases:
    value = case["value"]
    fmt = case["format"]
    expected = case["valid"]

    if expected not in ("yes", "no"):
        print(f" ERROR {value!r}: valid must be 'yes' or 'no', got {expected!r}")
        errors.append(value)

    else:
        actual = "yes" if checker.conforms(value, fmt) else "no"
        if actual == expected:
            print(f" OK    {fmt:9} {value!r} ({expected})")
        else:
            print(f" FAIL  {fmt:9} {value!r}: expected {expected}, jsonschema library says {actual}"
                  f" -- {case['comment']}")
            errors.append(value)

if errors:
    print(f"\n{len(errors)} of {len(cases)} case(s) failed.")
    sys.exit(1)
else:
    print(f"\nAll {len(cases)} cases pass.")
