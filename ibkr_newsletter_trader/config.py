from dataclasses import dataclass
import os
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    # Paths
    data_dir: Path
    db_path: Path

    # Modes
    read_only: bool = True


def load_config() -> AppConfig:
    base_dir = Path(os.getenv("IBN_DATA_DIR", Path.cwd() / ".ibn_data")).expanduser()
    db_path = Path(os.getenv("IBN_DB_PATH", base_dir / "newsletter_trader.sqlite3")).expanduser()
    read_only_env = os.getenv("IBN_READ_ONLY", "true").lower()
    read_only = read_only_env in {"1", "true", "yes", "on"}

    return AppConfig(data_dir=base_dir, db_path=db_path, read_only=read_only)