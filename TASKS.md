### IBKR Newsletter Trading System — Delivery Plan


## Sprint 0: Project Bootstrap and Testing (Days 1–2)
- **Objectives**: Create a new Python 3 tool, establish testing from day one, lay down basic scaffolding and CI hooks.
- **Tasks**:
  - **T0.1 Tool Scaffold**
    - Create package `ibkr_newsletter_trader` with CLI (`python -m ibkr_newsletter_trader`) and versioning.
    - Add `pyproject.toml` and `README` for local install and usage.
  - **T0.2 Testing Framework**
    - Add `pytest` with root `pytest.ini` and first smoke tests (CLI `--help` and `--version`).
    - Add coverage configuration (threshold 80% by default; can relax in early sprints).
  - **T0.3 Configuration & Logging**
    - Add basic config loader (env vars + defaults) and structured logger.
  - **T0.4 DB Seed**
    - Create SQLite-backed local DB bootstrap with schema placeholders.
- **Deliverables**: Passing `pytest`; runnable `ibkr-newsletter-trader --help`.
- **Acceptance**: CI/test run passes; no external deps required to run smoke tests.


## Sprint 1: API & Data Access (Read-only) (Days 3–5)
- **Objectives**: Decide IBKR API wrapper, implement read-only portfolio/watchlist access, change detection.
- **Tasks**:
  - **T1.1 API Decision & Adapter Interface**
    - Choose between `ib_insync` and Client Portal Web API.
    - Define `BrokerApi` interface with methods: `get_portfolio()`, `get_watchlist()`, `detect_watchlist_changes(prev, curr)`.
    - Provide `NullBrokerApi` simulator for tests.
  - **T1.2 Portfolio Retrieval**
    - Implement fields: symbol, quantity, avg_price, unrealized_pl, instrument_type.
    - Unit tests with simulated returns.
  - **T1.3 Watchlist Retrieval**
    - Implement fields: symbol, instrument_type, tradability.
    - Unit tests; fixtures for snapshots.
  - **T1.4 Change Detection**
    - Detect additions/removals between snapshots.
    - Unit tests covering edge cases.
- **Deliverables**: Adapter interface + simulated implementation; unit tests green.
- **Acceptance**: CLI subcommand `api:check` prints portfolio and watchlist in read-only mode.


## Sprint 2: Newsletter → CSV Import (Days 6–8)
- **Objectives**: Parse newsletters to CSV, persist rows with deduplication.
- **Tasks**:
  - **T2.1 Schema Definition**
    - Columns: `symbol_raw`, `buy_price`, `sell_price`, `validity` (day|week), `source_type` (daily|weekly), `ingested_at`.
  - **T2.2 Parser**
    - Pluggable parsers for daily/weekly formats; robust numeric parsing.
    - Unit tests using sample fixtures.
  - **T2.3 Persistence & Dedup**
    - Insert-or-replace by `(symbol_raw, source_type)` keeping latest by `ingested_at`.
    - Unit tests for duplicates.
- **Deliverables**: Parser + DB table + tests.
- **Acceptance**: CLI `ingest --file path/to/newsletter.*` writes rows; `list-newsletter` shows deduped entries.


## Sprint 3: Symbol Matching (Days 9–11)
- **Objectives**: Map `symbol_raw` to IBKR tradable instruments.
- **Tasks**:
  - **T3.1 Matching Engine**
    - Exact and exchange-qualified matching.
    - CFD mapping when required.
  - **T3.2 Manual Overrides**
    - Maintain override table; CLI to add/list/remove overrides.
  - **T3.3 Non-tradable Marking**
    - Mark unmapped symbols as non-tradable; alert via notifier.
- **Deliverables**: Matching module + overrides.
- **Acceptance**: Tests verifying mapping priority (override > exact > exchange-qualified > CFD > non-tradable).


## Sprint 4: Portfolio & Exposure Check (Days 12–14)
- **Objectives**: Exposure computation and limit enforcement.
- **Tasks**:
  - **T4.1 Exposure Model**
    - Compute exposure including open orders; configurable limits per instrument type (Stock/ETF/CFD).
  - **T4.2 Pre-trade Filter**
    - Skip buys at/above limit.
- **Deliverables**: Exposure service + tests.
- **Acceptance**: Simulation shows symbols filtered when exposure limits exceeded.


## Sprint 5: Buy Strategy (Tranches) (Days 15–17)
- **Objectives**: Implement tranche logic and buy order generation.
- **Tasks**:
  - **T5.1 Tranche State**
    - Track tranches filled, last buy price; validity-aware order lifecycle.
  - **T5.2 Order Planning**
    - First tranche at `buy_price`; subsequent tranches only upon new newsletter prices.
    - Expire unfilled orders per validity.
- **Deliverables**: Strategy planner; deterministic simulation mode with unit tests.
- **Acceptance**: Given sequences of newsletters and fills, planner emits expected buy orders.


## Sprint 6: Sell Strategy (Days 18–19)
- **Objectives**: Implement partial take-profit and final exit logic.
- **Tasks**:
  - **T6.1 Partial Exit**
    - Once ≥ 2 tranches filled, sell half at `sell_price`.
  - **T6.2 Final Exit**
    - Remaining portion exited on sell trigger, stop, or expiry.
- **Deliverables**: Sell planner + tests.
- **Acceptance**: Simulations verify correct sell orders and remaining holdings.


## Sprint 7: Order Generation & Management (Days 20–22)
- **Objectives**: Limit orders, optional trailing stops, human confirmation workflow.
- **Tasks**:
  - **T7.1 Order Types**
    - Limit buys/sells; optional trailing stops for sells.
  - **T7.2 Confirmation UI**
    - TTY/CLI confirmation showing mapping, position, tranche state, exposure.
  - **T7.3 Open Orders Maintenance**
    - Track and cancel expired orders by validity.
- **Deliverables**: Order manager + CLI confirmation.
- **Acceptance**: Dry-run creates orders but requires confirmation to submit.


## Sprint 8: State Tracking (Days 23–24)
- **Objectives**: Durable state per symbol and sync with broker fills.
- **Tasks**:
  - **T8.1 State Model**
    - Track tranches, last buy/sell prices, exposure %.
  - **T8.2 Sync**
    - Reconcile with fills, partial fills, and manual trades.
- **Deliverables**: State store + reconciler + tests.
- **Acceptance**: State matches IBKR snapshots after simulated fills.


## Sprint 9: Alerts & Logs (Days 25–26)
- **Objectives**: Notifications and complete audit trail.
- **Tasks**:
  - **T9.1 Notifications**
    - New symbols needing mapping; buy/sell triggers; order lifecycle events.
  - **T9.2 Audit Log**
    - Persist newsletter entries, mapping decisions, generated/submitted orders, confirmations.
- **Deliverables**: Notifier + audit log with tests.
- **Acceptance**: Hooks fire on simulated events; audit log contains full trace.


## Sprint 10: Testing & Rollout (Days 27–30)
- **Objectives**: Progression from read-only to paper trading and, after checks, to live.
- **Tasks**:
  - **T10.1 Read-only Mode**
    - Portfolio/watchlist and ingestion only.
  - **T10.2 Simulation Mode**
    - End-to-end dry-run of tranche/exposure logic.
  - **T10.3 Paper Trading**
    - Full strategy dry-run against IBKR paper account.
  - **T10.4 Go-live Checklist**
    - Secrets, rate limits, safeguards, and rollback plan.
- **Deliverables**: Runbooks and checklists.
- **Acceptance**: All tests green; sign-off after paper-trading burn-in.


## Cross-cutting
- **Quality**: Type hints, docstrings, 80%+ coverage target, pre-commit hooks (black, isort, flake8) added gradually.
- **Security**: `.env` for secrets; never store credentials in code.
- **DX**: Makefile tasks for test/lint/run; clear README with examples.