#!/usr/bin/env python3
"""
One-time OAuth 2.0 setup for Gmail API
Generates token.json for use by daily_voc_bot.py

Run this once manually:
    python setup_oauth.py --credentials /path/to/credentials.json
"""

import os
import argparse
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow


SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def setup_oauth(credentials_path: str, token_path: str = None) -> str:
    """
    Perform OAuth 2.0 authentication flow and save token

    Args:
        credentials_path: Path to credentials.json from Google Cloud Console
        token_path: Where to save token.json (default: same dir as credentials.json)

    Returns:
        Path to saved token.json
    """
    if not Path(credentials_path).exists():
        raise FileNotFoundError(
            f"credentials.json not found at {credentials_path}\n\n"
            f"Steps:\n"
            f"1. Go to https://console.cloud.google.com\n"
            f"2. Create a project or select existing\n"
            f"3. Enable Gmail API\n"
            f"4. Create OAuth 2.0 credential (Desktop app)\n"
            f"5. Download credentials JSON file\n"
            f"6. Place it at: {credentials_path}"
        )

    if token_path is None:
        token_path = str(Path(credentials_path).parent / "token.json")

    print("🔐 Starting OAuth 2.0 authentication flow...")
    print("   A browser window will open for you to authorize access.\n")

    # Create flow
    flow = InstalledAppFlow.from_client_secrets_file(
        credentials_path,
        SCOPES,
        redirect_uri='http://localhost:8080/'
    )

    # Run local server for OAuth callback
    creds = flow.run_local_server(port=8080, open_browser=True)

    # Save token
    Path(token_path).parent.mkdir(parents=True, exist_ok=True)
    with open(token_path, 'w') as f:
        import json
        json.dump({
            'token': creds.token,
            'refresh_token': creds.refresh_token,
            'token_uri': creds.token_uri,
            'client_id': creds.client_id,
            'client_secret': creds.client_secret,
            'scopes': creds.scopes
        }, f, indent=2)

    print(f"\n✅ OAuth token saved to: {token_path}")
    print(f"   You can now run: python daily_voc_bot.py")

    return token_path


def main():
    """CLI entry point"""
    parser = argparse.ArgumentParser(
        description="One-time OAuth 2.0 setup for Gmail API"
    )
    parser.add_argument(
        "--credentials",
        type=str,
        default="credentials.json",
        help="Path to credentials.json from Google Cloud Console (default: credentials.json)"
    )
    parser.add_argument(
        "--token",
        type=str,
        help="Path to save token.json (default: same directory as credentials)"
    )

    args = parser.parse_args()

    try:
        token_path = setup_oauth(args.credentials, args.token)
        print(f"\n✅ Setup complete!")
        print(f"\nNext steps:")
        print(f"1. Copy credentials.json and token.json to /automation directory")
        print(f"2. Create .env file with:")
        print(f"   GROQ_API_KEY=your_key")
        print(f"   SLACK_WEBHOOK_URL=your_webhook")
        print(f"   GMAIL_USER=your.email@gmail.com")
        print(f"   GMAIL_CREDENTIALS_PATH=/path/to/credentials.json")
        print(f"   GMAIL_TOKEN_PATH=/path/to/token.json")
        print(f"3. Run: python daily_voc_bot.py --test")

    except FileNotFoundError as e:
        print(f"❌ {e}")
        exit(1)
    except Exception as e:
        print(f"❌ OAuth setup failed: {e}")
        exit(1)


if __name__ == "__main__":
    main()
