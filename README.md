# Sleep diary
log your night sleep and check with a report. In the report, you can see average, shortest sleep, longest sleep, the number of nights below your goal.

## Requirements
- Python 3.10 or newer
- [uv](https://docs.astral.sh/uv/) (build tool and package manager)

## Installation
```bash
git clone https://github.com/mii0829/sleep-diary.git
cd sleep-diary
uv sync --locked
```

## Usage
```bash
uv run sleep-diary --help
uv run sleep-diary add 7.5
uv run sleep-diary report --goal 8
```

### Example output

```text
Saved 7.5 h to sleep.csv
```
```text
Nights:      3
Average:     7.0 h (goal 8.0 h)
Shortest:    6.0 h
Longest:     7.5 h
Below goal:  3 night(s)
```
Records are stored in 'sleep.csv' in the current folder

### Logging
``` bash
uv run sleep-diary --log-level DEBUG add 7.5
```

| level | when
| --- | --- |
| DEBUG | details for developers |
| INFO| normal events |
| WARNING | unusual value, invalid line skipped in the CSV |
| ERROR | a record is rejected |
| CRITICAL | the data file has wrong colums: no record can be read |

## Documentation
- [Tutorial](docs/tutorials/tutorial.md): learn how to use the tools with a first-week of record
- API reference:generated with sphinx. detail is in [Reference documentation](#reference-documentation)


## Development
| Task | Command
| --- | --- |
| Run the tests | `uv run pytest -v` |
| Add a run time dependency | ` uv add <package>` |
| Add a development dependency | ` uv add --dev <package>` |
| remove a dependency | ` uv remove <package>` |
| show the dependency tree | `uv tree` |
| Bump the version | `uv version --bump minor` |
| Build the wheel and sdist | `uv build ` |

### Static Code analysis
I used Ruff. this is used as linter and formatter. installed with the dev dependencies (`uv sync `). the rules are configured in '[tool.ruff]` in `pyproject.toml`.

```bash
uv run ruff check .
uv run ruff check --fix .
uv run ruff format .
```


### Pre-commit hooks
the static analysis automatically run before each commit with pre-commit .
the hooks are configured `.pre-commit-config.yaml`.

```bash
uv sync
uv run pre-commit install
uv run pre-commit run --all-files
```

###◊ Reference documentation
the code is documented with docstrings in reStructueredText style.
the API reference is generated from them with [Sphinx](https://www.sphinx-doc.org/):

```bash
uv sync
uv run sphinx-build -b html docs docs/_build/html
open docs/_build/html/index.html
```

## Contributing
Issues and pull requests are welcome on Github
before sending pull-request, install pre-commit hook, and check success of `uv run pytest`

## License
[MIT](LICENSE)

## Author
kanoka sakurai
