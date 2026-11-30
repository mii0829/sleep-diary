# Tutorial: your first week with sleep-diary

In this tutorial you will record a few night of sleep, read your first report and look at the logs to understand what the tool does behind the scenes.

**You need:** Python 3.10+ and uv.

## 1. Install the tool
```bash
git clone https://github.com/mii0829/sleep-diary.git
cd sleep-diary
uv sync
```
`uv sync` creates a virtual environment and install dependencies, for example typer.


## 2. Record three nights
```bash
uv run sleep-diary add 7.5 --data week.csv
uv run sleep-diary add 6 --data week.csv
uv run sleep-diary add 8.5 --data week.csv
```
```text
Saved 7.5 h to week.csv
Saved 6.0 h to week.csv
Saved 8.5 h to week.csv
```
Look at the file:
```bash
cat week.csv
```
```text
date,hours
2026-11-30,7.5
2026-11-30,6.0
2026-11-30,8.5
```

with `--data` you choose the file where you want store the data .
file and header is made in first time.
each record is dated today.

## 3. Read your report
```bash
uv run sleep-diary report --data week.csv --goal 8
```
```text
Nights:      3
Average:     7.33 h (goal 8.0 h)
Shortest:    6.0 h
Longest:     8.5 h
Below goal:  2 night(s)
```
meaning of each line:

- nights: you have 3 records.
- average: on average you slept 7.33h per night.
- shortest: your shortest period of sleeping is 6.0h
- longest: your longest period of sleeping is 8.5h
- below goals: 2 nights were shorter than your goal 8.0 ( 6.0 and 7.5 is below then 8.0)

try `--goal 7`: goal is changed and only one night is now below the goal

## 4. Look behind the scenes with logs
```bash
uv run sleep-diary --log-level DEBUG add 7 --data week.csv
```
```text
2026-11-30 22:54:53,588 DEBUG    sleep_diary.storage: appended 7.0 h for 2026-11-30 to week.csv
Saved 7.0 h to week.csv
```
by default, only message of level WARNING and above are shown.
write --log-level before command name.
Each log line shows: time, level, module, message

## 5. What happens when you make a mistake
```bash
uv run sleep-diary add 30 --data week.csv
```
```text
2026-11-30 22:55:11,640 ERROR    sleep_diary.cli: Record rejected: hours must be between 0 and 24.0, got 30.0
```
data is not stored, if the data is less than 0h or more than 24h.
when the data is smaller than 3h or more than 14h, data is stored but warning is shown.

Now break the file on purpose:
```bash
echo "2026-11-30,seven" >> week.csv
uv run sleep-diary report --data week.csv
```
```text
2026-11-30 22:55:24,631 WARNING  sleep_diary.storage: skipping line 6 of week.csv: invalid hours 'seven'
Nights:      4
Average:     7.25 h (goal 8.0 h)
Shortest:    6.0 h
Longest:     8.5 h
Below goal:  3 night(s)
```

The invalid line is skipped and the report is made with the other records.
The warning tells you the line number, so you can fix file with this information.

## What you learned / next steps
your recorded nights read a report, and used the logs to see what happend the tool.

- All command and options: see the [README](../../README.md)
- Functions and classes: see the [Reference documentation](../../README.md#documentation)
