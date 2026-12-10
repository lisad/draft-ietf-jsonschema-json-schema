# Format checks

These Python scripts test the format examples in `../examples/*-formats.csv`.
Each CSV row gives a value, says whether it is valid (`yes` or `no`) for a
format attribute, and explains why.  Validity is what the spec requires,
not what any particular library does.

The scripts check the same examples in different ways: against reference
checkers (the `idna` and `abnf` packages), against the `jsonschema` library's
format checker, or through a full 2020-12 schema validation.  These approaches
do not all agree with the spec or with each other, so some scripts have known
failures.  A failure usually means the library disagrees with the spec, not
that the CSV is wrong, but the CSVs are there so we can debate the fine points.

Note that CI does not run these scripts.

