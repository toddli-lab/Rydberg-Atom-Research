"""Plain CSV import and reproducible analysis metadata helpers."""
import csv
import hashlib
import json
from pathlib import Path
import numpy as np


def load_two_column_csv(path, x_column, y_column, *, delimiter=",", skip_rows=0):
    """Load named CSV columns as finite float arrays; no proprietary format assumed."""
    if skip_rows < 0 or len(delimiter) != 1:
        raise ValueError("skip_rows must be >= 0 and delimiter one character")
    with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
        for _ in range(skip_rows):
            next(handle, None)
        reader = csv.DictReader(handle, delimiter=delimiter)
        if reader.fieldnames is None or x_column not in reader.fieldnames or y_column not in reader.fieldnames:
            raise ValueError(f"CSV must contain columns {x_column!r} and {y_column!r}")
        rows = [(row[x_column], row[y_column]) for row in reader]
    try:
        values = np.asarray(rows, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("selected CSV columns must be numeric") from exc
    if values.ndim != 2 or values.shape[0] < 2 or not np.all(np.isfinite(values)):
        raise ValueError("CSV must contain at least two finite numeric rows")
    return values[:, 0], values[:, 1]


def sha256_file(path):
    """Return SHA-256 checksum for raw-data provenance."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024*1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_analysis_metadata(path, metadata):
    """Write JSON metadata beside derived results; raw data remains untouched."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(metadata, ensure_ascii=False, indent=2,
        sort_keys=True, allow_nan=False)+"\n", encoding="utf-8")
    return output
