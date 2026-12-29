# jsonl-checkup

Check a UTF-8 dataset before importing it. Python 3.10+, standard library only.
Run from the repository root.

    python checkup.py sample.jsonl --require id --require text
    python -m unittest

The sample passes. Use - for stdin. Each line must contain one JSON object.
Blank lines, nested duplicate keys, NaN, Infinity and invalid UTF-8 fail.
Required keys are top-level only. Null counts as present.

Reports one error per bad line to stderr and continues. Empty files fail at
line 0. Exit 0 means clean, 1 means rejected data, 2 means invalid arguments.
Memory scales with the largest row. This checks structure, not field types.

For contributions, include a minimal synthetic row and a regression test.
