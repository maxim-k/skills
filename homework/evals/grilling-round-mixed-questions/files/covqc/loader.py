"""Read the manifest and the coverage table."""

import csv
from pathlib import Path


class MissingCoverageError(LookupError):
    """A sample in the manifest has no row in the coverage table."""


def load_manifest(path: Path) -> list[dict]:
    """Return one row per sample and lane."""
    with path.open() as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def load_coverage(path: Path) -> dict[str, float]:
    """Return the mean coverage of each sample."""
    with path.open() as handle:
        return {
            row["sample_id"]: float(row["mean_coverage"])
            for row in csv.DictReader(handle, delimiter="\t")
        }


def sample_coverage(sample_id: str, coverage: dict[str, float]) -> float:
    """Return the coverage of one sample, or stop the run if it has none."""
    if sample_id not in coverage:
        raise MissingCoverageError(f"no coverage row for sample {sample_id}")
    return coverage[sample_id]
