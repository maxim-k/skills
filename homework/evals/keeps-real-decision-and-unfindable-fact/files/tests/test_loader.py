import pytest

from covqc.loader import MissingCoverageError, sample_coverage


def test_sample_coverage_returns_value():
    assert sample_coverage("S001", {"S001": 41.2}) == 41.2


def test_sample_coverage_names_missing_sample():
    with pytest.raises(MissingCoverageError, match="S002"):
        sample_coverage("S002", {"S001": 41.2})
