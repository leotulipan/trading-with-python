import click

from . import __version__


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.version_option(__version__, prog_name="ibkr-newsletter-trader")
def cli() -> None:
    """IBKR Newsletter Trading System (read-only scaffold)."""
    # No-op root; subcommands implement behavior
    pass


@cli.command()
def hello() -> None:
    """Smoke command to verify CLI is working."""
    click.echo("Hello from ibkr-newsletter-trader!")