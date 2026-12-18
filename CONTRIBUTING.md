# Contributing

## Scientific changes

1. State the physical question and observable.
2. Identify assumptions and validity range.
3. Use SI units internally and include units in public API docstrings.
4. Cite every literature parameter with state labels and uncertainty where available.
5. Add tests for numerical values and limiting cases.
6. Keep raw experimental data immutable; commit only approved shareable data.

## Code style

- Python 3.10+
- Type hints for public functions
- Descriptive names with units where helpful
- Separate acquisition from offline analysis
- Do not make notebooks the only home of reusable calculations

## Before submitting

~~~bash
ruff check .
pytest
~~~

Record Python/package versions, data provenance and instrument settings for published results.
