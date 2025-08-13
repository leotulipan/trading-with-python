import argparse
from typing import Iterable, Optional

from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ibkr-newsletter-trader",
        description="IBKR Newsletter Trading System (read-only scaffold)",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"ibkr-newsletter-trader {__version__}",
        help="Show version and exit",
    )

    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser(
        "hello", help="Smoke command to verify CLI is working"
    )

    return parser


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(list(argv) if argv is not None else None)
    except SystemExit as exc:
        # Convert argparse's internal SystemExit (e.g., --version/--help) to int
        return int(exc.code or 0)

    if args.command == "hello":
        print("Hello from ibkr-newsletter-trader!")
        return 0

    # Default: show help when no command provided
    parser.print_help()
    return 0