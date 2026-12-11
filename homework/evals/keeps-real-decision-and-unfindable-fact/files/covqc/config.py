"""Load and validate config.yaml."""

from pathlib import Path

import yaml

REQUIRED_PATHS = ("manifest", "coverage", "output")


class ConfigError(ValueError):
    """The config file is missing a key or holds a bad value."""


def load_config(path: Path) -> dict:
    """Read the config file and check every value the step needs."""
    config = yaml.safe_load(path.read_text())
    for key in REQUIRED_PATHS:
        if key not in config.get("paths", {}):
            raise ConfigError(f"{path}: paths.{key} is missing")
    decimals = config.get("report", {}).get("decimals")
    if not isinstance(decimals, int) or not 0 <= decimals <= 4:
        raise ConfigError(f"{path}: report.decimals must be an integer from 0 to 4")
    return config
