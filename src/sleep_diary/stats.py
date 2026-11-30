"""Compute a small report from sleep hours."""

from dataclasses import dataclass
from statistics import mean


@dataclass
class Report:
    """Summary of the recorded night compared to a goal

    :ivar nights: how many nights we have a record
    :ivar average: the average hours you sleep per night
    :ivar shortest: the shortest hours you sleep per night
    :ivar longest: the longest hours you sleep per night
    :ivar below_goal: the number of nights you have a sleep shorter than goal
    """

    nights: int
    average: float
    shortest: float
    longest: float
    below_goal: int


def make_report(hours: list[float], goal: float) -> Report:
    """Summarise a list of sleep hours against a nightly goal.

    :param hours: hours of sleep per night
    :param goal: hours you want to sleep per night
    :returns: report about your sleep.
        it include nights, average, shortest, longest, below_goal
    :raises statistics.StatisticsError: if ``hours`` is empty
    """

    return Report(
        nights=len(hours),
        average=round(mean(hours), 2),
        shortest=min(hours),
        longest=max(hours),
        below_goal=sum(1 for h in hours if h < goal),
    )
