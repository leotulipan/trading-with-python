import re
import pytest

from click.testing import CliRunner

from ibkr_newsletter_trader.cli import cli


def test_cli_help_exits_cleanly():
    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "Usage" in result.output


def test_cli_version_flag_prints_version():
    runner = CliRunner()
    result = runner.invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert "ibkr-newsletter-trader" in result.output


def test_cli_hello_command():
    runner = CliRunner()
    result = runner.invoke(cli, ["hello"])
    assert result.exit_code == 0
    assert "Hello from ibkr-newsletter-trader!" in result.output