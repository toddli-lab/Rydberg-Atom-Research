# Data management policy

Keep raw data immutable and separate from processed results.

Suggested local layout:

    data/
      raw/          Original instrument exports; do not edit
      metadata/     YAML/JSON run records and calibration files
      processed/    Derived arrays with scripts and provenance
      reference/    Public reference datasets with source and license

Do not commit confidential, personal, classified, contract-restricted or otherwise non-public data. Large binary files should remain in approved institutional storage unless there is a clear reason and permission to share them.

For every dataset record run ID, timestamp/time zone, instrument settings, calibration reference plane, units, processing script/commit and SHA-256 checksum. Never overwrite original acquisition files.
