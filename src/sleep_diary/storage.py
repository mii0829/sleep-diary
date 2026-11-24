"""Read and write sleep records in a CSV file."""

import csv
import logging
from datetime import date
from pathlib import Path

logger = logging.getLogger(__name__)
FIELDS = ["date", "hours"]

MAX_HOURS = 24.0


class DataFileError(Exception):
    """raised when the data file cannot be used at all"""


def validate_hours(hours: float) -> float:
    """return hours if it is a possible night of sleep, else return error message"""
    if not 0 <= hours <= MAX_HOURS:
        raise ValueError(f"hours must be between 0 and {MAX_HOURS}, got {hours}")
    return hours


def add_record(path: Path, hours: float, day: date | None = None) -> None:
    """Append one night of sleep to the CSV file (created if missing)."""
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
    """Return all records as a list of (date, hours) pairs."""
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
