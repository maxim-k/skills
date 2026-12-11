"""Build the QC table."""

from covqc.loader import sample_coverage


def build_qc_table(manifest: list[dict], coverage: dict[str, float], decimals: int) -> list[dict]:
    """Return one QC row per sample, with its lanes joined."""
    lanes: dict[str, list[str]] = {}
    first_row: dict[str, dict] = {}
    for row in manifest:
        lanes.setdefault(row["sample_id"], []).append(row["lane"])
        first_row.setdefault(row["sample_id"], row)
    return [
        {
            "sample_id": sample_id,
            "batch": row["batch"],
            "type": row["type"],
            "lanes": ",".join(lanes[sample_id]),
            "mean_coverage": round(sample_coverage(sample_id, coverage), decimals),
        }
        for sample_id, row in first_row.items()
    ]
