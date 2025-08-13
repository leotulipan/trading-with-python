# IBKR Newsletter Trading System (Tool)

A Python 3 tool to ingest newsletter recommendations, map symbols to IBKR instruments, and generate tranche-based orders with read-only bootstrap.

## Quickstart

- Run the CLI:

```bash
python -m ibkr_newsletter_trader --help
```

- Run tests (from repo root):

```bash
pytest
```

## Config

Environment variables (optional):
- `IBN_DATA_DIR`: base data directory (default: `./.ibn_data`)
- `IBN_DB_PATH`: SQLite DB path (default: `<data_dir>/newsletter_trader.sqlite3`)
- `IBN_READ_ONLY`: `true|false` (default: `true`)