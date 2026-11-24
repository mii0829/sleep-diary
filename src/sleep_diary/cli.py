"""command-line interface: sleep-diary add | report."""

import logging
from pathlib import Path

import typer

from sleep_diary.stats import make_report
from sleep_diary.storage import DataFileError, add_record, load_records

app = typer.Typer(help="Log your sleep and see how you are doing.")
DATA = typer.Option(Path("sleep.csv"), help="CSV file with your records.")
GOAL = typer.Option(8.0, help="Target hours of sleep per night.")
LEVEL = typer.Option("WARNING", help="DEBUG, INFO, WARNING, ERROR or CRITICAL")

logger = logging.getLogger(__name__)
LOG_FORMAT = "%(asctime)s %(levelname)-8s %(name)s: %(message)s"


@app.callback()
def configure(log_level: str = LEVEL) -> None:
    """LOg your sleep and see how you are doing"""
    logging.basicConfig(level=log_level.upper(), format=LOG_FORMAT)


@app.command()
def add(hours: float, data: Path = DATA) -> None:
    """Record last night's sleep, e.g. `sleep-diary add 7.5`."""
    try:
        add_record(data, hours)
    except ValueError as err:
        logger.error("Record rejected: %s", err)
        raise typer.Exit(code=1) from err
    typer.echo(f"Saved {hours} h to {data}")


@app.command()
def report(data: Path = DATA, goal: float = GOAL) -> None:
    """Show average, shortest, longest and nights below the goal."""
    try:
        records = load_records(data)
    except DataFileError as err:
        logger.critical("cannnot read any record, stopping : %s", err)
        raise typer.Exit(code=2) from err

    if not records:
        typer.echo("No records yet. Try: sleep-diary add 7.5")
        raise typer.Exit(code=1)
    r = make_report([h for _, h in records], goal)
    logger.info("Report computed over %d nights", r.nights)

    typer.echo(f"Nights:      {r.nights}")
    typer.echo(f"Average:     {r.average} h (goal {goal} h)")
    typer.echo(f"Shortest:    {r.shortest} h")
    typer.echo(f"Longest:     {r.longest} h")
    typer.echo(f"Below goal:  {r.below_goal} night(s)")
