from typer.testing import CliRunner

from sleep_diary.cli import app

runner = CliRunner()


def test_add_then_report(tmp_path):
    data = str(tmp_path / "sleep.csv")

    runner.invoke(app, ["add", "7", "--data", data])
    result = runner.invoke(app, ["report", "--data", data, "--goal", "8"])

    assert result.exit_code == 0
    assert "Nights:      1" in result.output
    assert "Below goal:  1 night(s)" in result.output


def test_add_impossible_calue_fails(tmp_path):
    result = runner.invoke(app, ["add", "30", "--data", str(tmp_path / "s.csv")])

    assert result.exit_code == 1


def test_report_on_wrong_columns_strings(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("day,h\n1,2\n")

    result = runner.invoke(app, ["report", "--data", str(bad)])

    assert result.exit_code == 2
