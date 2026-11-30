"""Read and write sleep records in a CSV file."""

import csv
import logging
from datetime import date
from pathlib import Path

logger = logging.getLogger(__name__)
FIELDS = ["date", "hours"]

MAX_HOURS = 24.0


class DataFileError(Exception):
    """Raised when the data file cannot be used at all"""


def validate_hours(hours: float) -> float:
    """check that a number of hours is a possible night of sleep

    :param hours: hours of sleep for one night
    :returns: the same ``hours``, so the call can be used in an expression.
    :raises ValueError: if ``hours`` is not between 0 and :data:`MAX_HOURS`
    """
    if not 0 <= hours <= MAX_HOURS:
        raise ValueError(f"hours must be between 0 and {MAX_HOURS}, got {hours}")
    return hours


def add_record(path: Path, hours: float, day: date | None = None) -> None:
    """Append one night of sleep to the CSV file (created if missing).

    :param path: file path record is added
    :param hours: hours of sleep for one night
    :param day: the day when you want record
        (if you not set the value, the daye of today is set automatically)
    :raises ValueError: if ``hours`` is not between 0 and 24
    """
    validate_hours(hours)
    if hours < 3 or hours > 14:
        logger.warning("unusual value %s h of sleep", hours)
    if day is None:
        day = date.today()

    file_is_new = not path.exists()
    if file_is_new:
        logger.info("creating new data file %s", path)
    with path.open("a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)

        if file_is_new:
            writer.writeheader()
        writer.writerow({"date": day.isoformat(), "hours": hours})
    logger.debug("appended %s h for %s to %s", hours, day, path)


def load_records(path: Path) -> list:
    """Return all records as a list of (date, hours) pairs.

    lines whose hours are not a number between 0 and 24 are skipped with a warning.

    :param path: file path which you want to read records
    :returns: a list of ``date, hours`` pairs
    :raises DataFileError: if the columns are not correct (``data,hours``)
    """
    if not path.exists():
        logger.info("no data file at %s yet", path)
        return []

    records = []
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise DataFileError(f"{path} has columns {reader.fieldnames}")
        for line, row in enumerate(reader, start=2):
            try:
                hours = validate_hours(float(row["hours"]))
            except (TypeError, ValueError):
                logger.warning(
                    "skipping line %d of %s: invalid hours %r", line, path, row["hours"]
                )
                continue
            records.append((row["date"], hours))
        logger.debug("loaded %d record from %s", len(records), path)
    return records
