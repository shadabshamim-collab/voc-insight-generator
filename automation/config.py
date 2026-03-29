"""
Configuration management for Daily VOC Bot
Loads and validates environment variables
"""

import os
from pathlib import Path
from dataclasses import dataclass
from dotenv import load_dotenv


@dataclass
class Config:
    """Typed configuration object"""
    groq_api_key: str
    slack_webhook_urls: list  # List of webhook URLs for multiple channels
    gmail_user: str
    gmail_credentials_path: str
    gmail_token_path: str
    cron_hour_ist: int = 9
    slack_channel_names: list = None  # List of channel names for display
    automation_dir: str = str(Path(__file__).parent)
    log_dir: str = str(Path(__file__).parent / "logs")
    state_file: str = str(Path(__file__).parent / "state.json")

    def __post_init__(self):
        """Validate paths exist"""
        Path(self.log_dir).mkdir(parents=True, exist_ok=True)


def load_config() -> Config:
    """
    Load and validate configuration from environment
    Raises: ValueError if required env vars are missing
    """
    # Load .env file if it exists (check automation dir first, then parent)
    env_path = Path(__file__).parent / ".env"
    if not env_path.exists():
        env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)

    # Required keys
    required = {
        "GROQ_API_KEY": "Groq API key from https://console.groq.com",
        "SLACK_WEBHOOK_URLS": "Comma-separated Slack webhook URLs for multiple channels",
        "GMAIL_USER": "Gmail user email (for API context)",
        "GMAIL_CREDENTIALS_PATH": "Path to credentials.json from Google Cloud",
        "GMAIL_TOKEN_PATH": "Path to token.json (created by setup_oauth.py)",
    }

    missing = []
    for key, description in required.items():
        if not os.environ.get(key):
            missing.append(f"  {key}: {description}")

    if missing:
        raise ValueError(
            f"Missing required environment variables:\n" + "\n".join(missing) +
            f"\n\nSee .env.example for template"
        )

    # Optional keys
    cron_hour = int(os.environ.get("CRON_HOUR_IST", "9"))

    # Parse webhook URLs and channel names (comma-separated)
    webhook_urls = [url.strip() for url in os.environ["SLACK_WEBHOOK_URLS"].split(",")]
    channel_names_str = os.environ.get("SLACK_CHANNEL_NAMES", "voc-insights,product-team")
    channel_names = [ch.strip() for ch in channel_names_str.split(",")]

    config = Config(
        groq_api_key=os.environ["GROQ_API_KEY"],
        slack_webhook_urls=webhook_urls,
        gmail_user=os.environ["GMAIL_USER"],
        gmail_credentials_path=os.environ["GMAIL_CREDENTIALS_PATH"],
        gmail_token_path=os.environ["GMAIL_TOKEN_PATH"],
        cron_hour_ist=cron_hour,
        slack_channel_names=channel_names,
    )

    # Validate paths
    if not Path(config.gmail_credentials_path).exists():
        raise FileNotFoundError(
            f"credentials.json not found at {config.gmail_credentials_path}\n"
            f"Download from Google Cloud Console and place it there"
        )

    return config


if __name__ == "__main__":
    try:
        cfg = load_config()
        print("✅ Configuration loaded successfully")
        print(f"  Gmail user: {cfg.gmail_user}")
        print(f"  Slack channels: {', '.join([f'#{ch}' for ch in cfg.slack_channel_names])}")
        print(f"  Webhook URLs configured: {len(cfg.slack_webhook_urls)}")
        print(f"  Groq API configured: {'Yes' if cfg.groq_api_key else 'No'}")
        print(f"  Cron time (IST): {cfg.cron_hour_ist}:00")
        print(f"  Log directory: {cfg.log_dir}")
    except (ValueError, FileNotFoundError) as e:
        print(f"❌ Configuration error:\n{e}")
