import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    api_key: str
    model: str
    data_dir: Path
    max_cycles: int
    request_timeout: float

    @classmethod
    def load(cls) -> "Settings":
        load_dotenv()
        api_key = os.getenv("XAI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("XAI_API_KEY is missing. Add it to .env or your environment.")
        model = os.getenv("XAI_MODEL", "grok-4.1-fast").strip()
        if not model:
            raise RuntimeError("XAI_MODEL cannot be empty.")
        max_cycles = int(os.getenv("AIMAN_MAX_CYCLES", "5"))
        timeout = float(os.getenv("AIMAN_REQUEST_TIMEOUT", "60"))
        if not 1 <= max_cycles <= 50:
            raise ValueError("AIMAN_MAX_CYCLES must be between 1 and 50.")
        if not 5 <= timeout <= 180:
            raise ValueError("AIMAN_REQUEST_TIMEOUT must be between 5 and 180 seconds.")
        return cls(
            api_key=api_key,
            model=model,
            data_dir=Path(os.getenv("AIMAN_DATA_DIR", "./data")).expanduser(),
            max_cycles=max_cycles,
            request_timeout=timeout,
        )
