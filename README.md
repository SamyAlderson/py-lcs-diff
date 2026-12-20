# py-lcs-diff

Computes longest common subsequences and a compact character diff with a dynamic-programming table, plus a similarity ratio.

A algorithm written in Python — no third-party dependencies, no build magic, just the code and the tests that prove it behaves.

## Highlights

- Longest common subsequence length and value
- Diff as merged equal / insert / delete runs
- Similarity ratio in [0, 1]

Domain: algorithm. Keywords: `strings`, `dynamic-programming`, `diff`.

## Layout

```text
.
├── lcs_diff.py           # implementation
├── demo.py               # runnable example
├── tests/
│   ├── __init__.py
│   └── test_lcs_diff.py
├── Makefile
├── CHANGELOG.md
└── .github/workflows/ci.yml
```

## Quick start

```python
from lcs_diff import diff, similarity

for operation, text in diff("kitten", "sitting"):
    print(operation, repr(text))

print(similarity("kitten", "sitting"))  # 0.615...
```

## API

| Symbol | Description |
| --- | --- |
| `lcs_length(a, b)` | Length of the longest common subsequence. |
| `lcs(a, b)` | One longest common subsequence. |
| `diff(a, b)` | Merged equal / insert / delete runs. |
| `similarity(a, b)` | Ratio in [0, 1], 1.0 for two empty strings. |

## Tests

```bash
make test
```

The suite is plain `unittest` for Python and a self-contained assert harness for C. Both run with zero external services, which keeps the build reproducible on a Raspberry Pi.

## Design notes

The table uses O(n*m) memory. For very large inputs prefer Myers' algorithm; this implementation favours clarity over peak scale.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Samy Alderson.
