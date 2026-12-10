#!/usr/bin/env python3.11
"""Test the email regex included in the spec against examples/email-formats.csv.

The regex in email-format.regex is wrapped across lines so it fits in the
draft; line breaks are removed before use, as the spec text instructs.

Each case gives a value, whether it is valid for the "email" format
attribute ("yes" or "no") as a fully conformant implementation would decide,
and a comment.  The regex is
deliberately simple and does not check hostname rules, address literals or
lengths, so some invalid cases are known to fail; their comments say so.
"""

import csv
import os
import re
import sys

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
regex_path = os.path.join(base_dir, "email-format.regex")
cases_path = os.path.join(base_dir, "examples", "email-formats.csv")

with open(regex_path, encoding="utf-8") as f:
    email_re = re.compile(f.read().replace("\n", ""))

with open(cases_path, newline="", encoding="utf-8") as f:
    cases = list(csv.DictReader(f))

errors = []

for case in cases:
    value = case["value"]
    expected = case["valid"]
    if expected not in ("yes", "no"):
        print(f" ERROR {value!r}: valid must be 'yes' or 'no', got {expected!r}")
        errors.append(value)
        continue
    actual = "yes" if email_re.fullmatch(value) else "no"
    if actual == expected:
        print(f" OK    {value!r} ({expected})")
    else:
        print(f" FAIL  {value!r}: expected {expected}, regex says {actual}"
              f" -- {case['comment']}")
        errors.append(value)

if errors:
    print(f"\n{len(errors)} of {len(cases)} case(s) failed.")
    sys.exit(1)
else:
    print(f"\nAll {len(cases)} cases match the email regex.")
