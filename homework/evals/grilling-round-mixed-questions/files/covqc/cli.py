"""Command line entry point."""

import argparse
import csv
import sys
from pathlib import Path

from covqc.config import load_config
from covqc.loader import load_coverage, load_manifest
from covqc.qc import build_qc_table


def main() -> None:
    parser = argparse.ArgumentParser(prog="covqc")
    parser.add_argument("--config", type=Path, default=Path("config.yaml"))
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="print the QC table to stdout and write no file",
    )
    args = parser.parse_args()

    config = load_config(args.config)
    paths = config["paths"]
    table = build_qc_table(
        load_manifest(Path(paths["manifest"])),
        load_coverage(Path(paths["coverage"])),
        config["report"]["decimals"],
    )
    if args.dry_run:
        handle = sys.stdout
    else:
        Path(paths["output"]).parent.mkdir(parents=True, exist_ok=True)
        handle = Path(paths["output"]).open("w")
    writer = csv.DictWriter(handle, fieldnames=list(table[0]), delimiter="\t")
    writer.writeheader()
    writer.writerows(table)


if __name__ == "__main__":
    main()
