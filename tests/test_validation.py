import logging
from datetime import date

import pytest

from sleep_diary.storage import (
    add_record,
    validate_hours,
)


@pytest.mark.parametrize("hours", [0, 7.5, 24])
def test_accept_possible_value(hours):
    assert validate_hours(hours) == hours


@pytest.mark.parametrize("hours", [-1, 24.5, 100])
def test_valueerror_with_impossible_value(hours):
    with pytest.raises(ValueError):
        validate_hours(hours)


def test_reject_making_newfile(tmp_path):
    csv_file = tmp_path / "sleep.csv"

    with pytest.raises(ValueError):
        add_record(csv_file, 30)

    assert not csv_file.exists()


def test_warns_with_unusual_values(tmp_path, caplog):
    with caplog.at_level(logging.WARNING):
        add_record(tmp_path / "sleep.csv", 2, day=date(2026, 11, 20))

    assert "unusual value" in caplog.text
