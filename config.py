import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    anthropic_api_key: str
    google_creds_path: str
    sheet_id: str


def load_config() -> Config:
    required = ["ANTHROPIC_API_KEY", "GOOGLE_CREDS_PATH", "SHEET_ID"]
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        raise RuntimeError(f"Missing required env vars: {', '.join(missing)}")
    return Config(
        anthropic_api_key=os.environ["ANTHROPIC_API_KEY"],
        google_creds_path=os.environ["GOOGLE_CREDS_PATH"],
        sheet_id=os.environ["SHEET_ID"],
    )
