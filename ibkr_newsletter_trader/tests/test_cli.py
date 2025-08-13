import re
import pytest

from ibkr_newsletter_trader import __version__
from ibkr_newsletter_trader.cli import build_parser, main


def test_cli_help_exits_cleanly():
    parser = build_parser()
    with pytest.raises(SystemExit) as excinfo:
        parser.parse_args(["--help"])  # argparse exits on --help
    assert excinfo.value.code == 0


def test_cli_version_flag_prints_version(capsys):
    exit_code = main(["--version"])  # version action prints and exits via argparse internally
    # argparse's version action exits via SystemExit; ensure main handles as 0
    # Our main returns 0 because version action short-circuits parse_args
    assert exit_code == 0 or exit_code is None

    # Call the underlying parser to capture printed version reliably
    parser = build_parser()
    with pytest.raises(SystemExit):
        parser.parse_args(["--version"])  # will print version and exit
    captured = capsys.readouterr()
    assert re.search(rf"{re.escape(__version__)}", captured.out)