import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    api_key: str
    model: str
    home_dir: Path
    workspace_dir: Path
    data_dir: Path
    cycle_interval: int
    request_timeout: float

    @classmethod
    def load(cls) -> "Settings":
        load_dotenv()
        api_key = os.getenv("XAI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("XAI_API_KEY is missing. Add it to .env or your environment.")
        model = os.getenv("XAI_MODEL", "grok-4.7").strip()
        if not model:
            raise RuntimeError("XAI_MODEL cannot be empty.")
        home = Path(os.getenv("AIMAN_HOME", str(Path.home() / "Desktop" / "AI-man"))).expanduser()
        workspace = Path(os.getenv("AIMAN_WORKSPACE_DIR", str(home / "workspace"))).expanduser()
        data = Path(os.getenv("AIMAN_DATA_DIR", str(home / "data"))).expanduser()
        interval = int(os.getenv("AIMAN_CYCLE_INTERVAL", "45"))
        timeout = float(os.getenv("AIMAN_REQUEST_TIMEOUT", "90"))
        if not 5 <= interval <= 3600:
            raise ValueError("AIMAN_CYCLE_INTERVAL must be between 5 and 3600 seconds.")
        if not 5 <= timeout <= 180:
            raise ValueError("AIMAN_REQUEST_TIMEOUT must be between 5 and 180 seconds.")
        return cls(api_key, model, home, workspace, data, interval, timeout)
