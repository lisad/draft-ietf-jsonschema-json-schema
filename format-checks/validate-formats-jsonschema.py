#!/usr/bin/env python3.11
"""Run the format example CSVs through a real JSON Schema validator.

The other validate-*-formats.py scripts check the CSVs against reference
checkers (the idna and abnf packages, or the jsonschema library's format
checker called directly).  This script instead builds a 2020-12 schema
for each case.  The library does not turn format assertion on from the
format-assertion vocabulary, so it is enabled with the format_checker option.
The checks need the library's "format-nongpl" extra installed.

The CSVs record what the spec requires, so a DIFF here means the library
disagrees with the spec, not that the CSV is wrong.  The script exits
non-zero only if a CSV row is malformed or the library has no checker for
a format.

Usage: validate-formats-jsonschema.py [date-time|email|idn-hostname|uri ...]

With no arguments, every examples/*-formats.csv is checked.
"""

import csv
import glob
import os
import sys

from jsonschema import Draft202012Validator

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
examples_dir = os.path.join(base_dir, "examples")

format_checker = Draft202012Validator.FORMAT_CHECKER


def validates(fmt, value):
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "format": fmt,
    }
    validator = Draft202012Validator(schema, format_checker=format_checker)
    return validator.is_valid(value)


available = sorted(os.path.basename(path).removesuffix("-formats.csv")
                   for path in glob.glob(os.path.join(examples_dir, "*-formats.csv")))
names = sys.argv[1:] or available
unknown = [name for name in names if name not in available]
if unknown:
    print(f"Unknown CSV name(s): {', '.join(unknown)};"
          f" choose from {', '.join(available)}")
    sys.exit(2)

errors = []
diffs = []
tested = 0

for name in names:
    path = os.path.join(examples_dir, f"{name}-formats.csv")
    with open(path, newline="", encoding="utf-8") as f:
        cases = list(csv.DictReader(f))

    print(f"== {name}-formats.csv")
    for case in cases:
        value = case["value"]
        fmt = case["format"]
        expected = case["valid"]

        if fmt not in format_checker.checkers:
            print(f" ERROR {fmt:13} {value!r}: jsonschema has no checker for"
                  f" this format (is the format-nongpl extra installed?)")
            errors.append(value)
        elif expected not in ("yes", "no"):
            print(f" ERROR {fmt:13} {value!r}: valid must be 'yes' or 'no',"
                  f" got {expected!r}")
            errors.append(value)
        else:
            tested += 1
            actual = "yes" if validates(fmt, value) else "no"
            if actual == expected:
                print(f" OK    {fmt:13} {value!r} ({expected})")
            else:
                print(f" DIFF  {fmt:13} {value!r}: spec says {expected},"
                      f" jsonschema says {actual} -- {case['comment']}")
                diffs.append(value)
    print()

print(f"{tested - len(diffs)} of {tested} tested case(s) agree with the"
      f" jsonschema library; {len(diffs)} differ.")
if errors:
    print(f"{len(errors)} case(s) could not be tested.")
    sys.exit(1)
