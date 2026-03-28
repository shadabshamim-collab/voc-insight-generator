"""
Gmail API integration for fetching VOC reports
Handles OAuth 2.0, email search, and ZIP file downloads
"""

import os
import re
import requests
from pathlib import Path
from typing import Optional, Tuple
from datetime import datetime, timedelta
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from bs4 import BeautifulSoup


class GmailFetcher:
    """Handles Gmail API operations"""

    SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
    VOC_EMAIL_SENDER = "notify@greylabs.ai"
    VOC_SUBJECT_PATTERN = "CS - VOC"

    def __init__(self, credentials_path: str, token_path: str):
        """
        Initialize Gmail fetcher

        Args:
            credentials_path: Path to credentials.json from Google Cloud Console
            token_path: Path to store/load token.json
        """
        self.credentials_path = credentials_path
        self.token_path = token_path
        self.service = None

    def authenticate(self) -> None:
        """
        Authenticate with Gmail API
        Uses stored token if available, otherwise initiates OAuth flow
        """
        creds = None

        # Load existing token
        if os.path.exists(self.token_path):
            creds = Credentials.from_authorized_user_file(self.token_path, self.SCOPES)

        # Refresh or create new token
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        elif not creds or not creds.valid:
            raise RuntimeError(
                f"Token not found at {self.token_path}\n"
                f"Run setup_oauth.py to generate token.json first"
            )

        self.service = build('gmail', 'v1', credentials=creds)

    def find_voc_email(self, days_back: int = 1) -> Optional[dict]:
        """
        Search for VOC report email from notify@greylabs.ai

        Args:
            days_back: Search emails from the last N days

        Returns:
            Email dict with id, snippet, payload (headers, body) or None if not found
        """
        if not self.service:
            self.authenticate()

        # Build search query
        date_since = (datetime.now() - timedelta(days=days_back)).strftime("%Y/%m/%d")
        query = f'from:{self.VOC_EMAIL_SENDER} subject:"{self.VOC_SUBJECT_PATTERN}" after:{date_since}'

        try:
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=1
            ).execute()

            messages = results.get('messages', [])
            if not messages:
                return None

            # Get full message
            msg_id = messages[0]['id']
            message = self.service.users().messages().get(
                userId='me',
                id=msg_id,
                format='full'
            ).execute()

            return message

        except Exception as e:
            print(f"❌ Gmail search failed: {e}")
            return None

    def extract_download_link(self, message: dict) -> Optional[str]:
        """
        Extract download link from email HTML
        Looks for button/link text matching "Download CS - VOC Report"

        Args:
            message: Email message dict from Gmail API

        Returns:
            Download URL or None if not found
        """
        try:
            # Get HTML body
            payload = message.get('payload', {})
            parts = payload.get('parts', [payload])

            html_content = None
            for part in parts:
                if part.get('mimeType') == 'text/html':
                    data = part['body'].get('data', '')
                    if data:
                        import base64
                        html_content = base64.urlsafe_b64decode(data).decode('utf-8')
                        break

            if not html_content:
                return None

            # Parse HTML with BeautifulSoup
            soup = BeautifulSoup(html_content, 'html.parser')

            # Find link with "Download CS - VOC Report" text
            for link in soup.find_all('a'):
                link_text = link.get_text(strip=True)
                if 'download' in link_text.lower() and 'cs' in link_text.lower() and 'voc' in link_text.lower():
                    href = link.get('href')
                    if href:
                        return href

            # Fallback: look for href containing 'download' and check nearby text
            for link in soup.find_all('a'):
                href = link.get('href', '')
                if 'download' in href.lower() or href.startswith('http'):
                    return href

            return None

        except Exception as e:
            print(f"❌ Failed to extract download link: {e}")
            return None

    def download_zip(self, url: str, dest_dir: str) -> Optional[str]:
        """
        Download ZIP file from URL

        Args:
            url: Download URL
            dest_dir: Directory to save ZIP file

        Returns:
            Path to downloaded ZIP file or None if failed
        """
        try:
            Path(dest_dir).mkdir(parents=True, exist_ok=True)

            # Generate filename from URL or use timestamp
            if '/' in url:
                filename = url.split('/')[-1].split('?')[0]
            else:
                filename = f"voc_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"

            if not filename.endswith('.zip'):
                filename += '.zip'

            dest_path = os.path.join(dest_dir, filename)

            # Download with streaming
            response = requests.get(url, timeout=30)
            response.raise_for_status()

            with open(dest_path, 'wb') as f:
                f.write(response.content)

            print(f"✅ Downloaded ZIP: {filename} ({os.path.getsize(dest_path)} bytes)")
            return dest_path

        except Exception as e:
            print(f"❌ Download failed: {e}")
            return None

    def get_email_date_range(self, message: dict) -> Optional[Tuple[str, str]]:
        """
        Extract date range from email headers
        Looks for date range in subject like "26 Mar 2026 - 27 Mar 2026"

        Args:
            message: Email message dict

        Returns:
            Tuple of (start_date, end_date) or None
        """
        try:
            headers = message['payload']['headers']
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '')

            # Extract date range: "26 Mar 2026 - 27 Mar 2026"
            match = re.search(r'(\d{1,2}\s+\w+\s+\d{4})\s*-\s*(\d{1,2}\s+\w+\s+\d{4})', subject)
            if match:
                return (match.group(1), match.group(2))

            return None

        except Exception:
            return None


def get_fetcher(credentials_path: str, token_path: str) -> GmailFetcher:
    """Factory function to create and authenticate fetcher"""
    fetcher = GmailFetcher(credentials_path, token_path)
    fetcher.authenticate()
    return fetcher


if __name__ == "__main__":
    # Test
    from config import load_config

    try:
        cfg = load_config()
        fetcher = get_fetcher(cfg.gmail_credentials_path, cfg.gmail_token_path)
        print("✅ Gmail authentication successful")

        email = fetcher.find_voc_email(days_back=3)
        if email:
            print(f"✅ Found VOC email: {email['id']}")
            link = fetcher.extract_download_link(email)
            if link:
                print(f"✅ Download link: {link[:80]}...")
        else:
            print("⚠️  No VOC email found in last 3 days")

    except Exception as e:
        print(f"❌ Error: {e}")
