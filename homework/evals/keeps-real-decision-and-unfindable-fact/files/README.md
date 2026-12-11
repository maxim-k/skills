# covqc

Coverage QC step of the WGS pipeline. Reads the sample manifest and the
per-sample coverage table, and writes a QC table for the report.

    python -m covqc.cli --config config.yaml

Design decisions are in `docs/adr/`. Release state is in `docs/releases.md`.
