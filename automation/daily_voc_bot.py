#!/usr/bin/env python3
"""
Daily VOC Insight Bot
Main orchestrator that runs the full pipeline:
Gmail → Download ZIP → Extract XLSX → Combine data → Claude API → Slack

Usage:
    python daily_voc_bot.py                # Run normal flow
    python daily_voc_bot.py --test-slack   # Test Slack post
    python daily_voc_bot.py --dry-run      # Simulate without posting
"""

import os
import sys
import json
import argparse
import tempfile
import shutil
from pathlib import Path
from datetime import datetime
from typing import Optional

from config import load_config, Config
from gmail_fetcher import get_fetcher
from data_extractor import process_data
from voc_engine import VocEngine
from slack_poster import SlackPoster


class StateManager:
    """Manages processed email IDs to avoid duplicates"""

    def __init__(self, state_file: str):
        self.state_file = state_file
        self.state = self._load_state()

    def _load_state(self) -> dict:
        """Load state from file or initialize empty"""
        if Path(self.state_file).exists():
            try:
                with open(self.state_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        return {"processed_emails": [], "last_run": None, "last_success": None}

    def save(self) -> None:
        """Save state to file"""
        Path(self.state_file).parent.mkdir(parents=True, exist_ok=True)
        with open(self.state_file, 'w') as f:
            json.dump(self.state, f, indent=2)

    def mark_processed(self, email_id: str) -> None:
        """Mark email as processed"""
        if email_id not in self.state["processed_emails"]:
            self.state["processed_emails"].append(email_id)
            self.state["last_success"] = datetime.now().isoformat()
            self.save()

    def is_processed(self, email_id: str) -> bool:
        """Check if email already processed"""
        return email_id in self.state["processed_emails"]


class DailyVocBot:
    """Main bot orchestration"""

    def __init__(self, config: Config):
        self.config = config
        self.state = StateManager(config.state_file)
        self.logger = self._setup_logger()

    def _setup_logger(self) -> None:
        """Setup logging"""
        log_file = os.path.join(self.config.log_dir, "bot.log")
        # Simple logging to file
        return log_file

    def log(self, message: str, level: str = "INFO") -> None:
        """Log message"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] [{level}] {message}"
        print(log_message)

        # Write to log file
        try:
            with open(self.logger, 'a') as f:
                f.write(log_message + "\n")
        except:
            pass

    def run(self, dry_run: bool = False, test_slack: bool = False) -> bool:
        """
        Run full pipeline

        Args:
            dry_run: If True, don't post to Slack
            test_slack: If True, post test message and exit

        Returns:
            True if successful
        """
        try:
            self.log("=" * 60)
            self.log("Daily VOC Bot started")

            if test_slack:
                return self._test_slack()

            # 1. Authenticate with Gmail
            self.log("🔐 Authenticating with Gmail...")
            fetcher = get_fetcher(
                self.config.gmail_credentials_path,
                self.config.gmail_token_path
            )
            self.log("✅ Gmail authenticated")

            # 2. Find VOC email
            self.log("📧 Searching for VOC report email...")
            email = fetcher.find_voc_email(days_back=1)

            if not email:
                self.log("⚠️  No VOC email found (OK - will try next time)")
                return True

            email_id = email.get('id')
            self.log(f"✅ Found email: {email_id}")

            # Check if already processed
            if self.state.is_processed(email_id):
                self.log("⚠️  Email already processed, skipping")
                return True

            # 3. Extract download link
            self.log("🔗 Extracting download link from email...")
            download_url = fetcher.extract_download_link(email)

            if not download_url:
                error_msg = "Could not extract download link from email"
                self.log(f"❌ {error_msg}")
                self._post_slack_error(error_msg)
                return False

            self.log(f"✅ Download link found")

            # Get date range for context
            date_range = fetcher.get_email_date_range(email)
            if date_range:
                self.log(f"   Date range: {date_range[0]} - {date_range[1]}")
                date_range_str = f"{date_range[0]} - {date_range[1]}"
            else:
                date_range_str = datetime.now().strftime("%d %b %Y")

            # 4. Download ZIP
            self.log("📥 Downloading ZIP file...")
            with tempfile.TemporaryDirectory() as temp_dir:
                zip_path = fetcher.download_zip(download_url, temp_dir)

                if not zip_path:
                    error_msg = "ZIP download failed"
                    self.log(f"❌ {error_msg}")
                    self._post_slack_error(error_msg)
                    return False

                # 5. Process data
                self.log("📊 Processing XLSX data...")
                result = process_data(zip_path)

                if not result:
                    error_msg = "Data processing failed"
                    self.log(f"❌ {error_msg}")
                    self._post_slack_error(error_msg)
                    return False

                analysis_string, recording_samples, total_calls = result
                self.log(f"✅ Processed {total_calls} calls")

            # 6. Run VOC analysis
            self.log("🤖 Running VOC analysis with Groq...")
            engine = VocEngine(self.config.groq_api_key)
            voc_result = engine.analyze(
                analysis_string,
                product_name="Kissht",
                date_range=date_range_str,
                call_count=total_calls
            )

            if not voc_result:
                error_msg = "VOC analysis failed"
                self.log(f"❌ {error_msg}")
                self._post_slack_error(error_msg)
                return False

            self.log("✅ VOC analysis complete")

            # 7. Format and post to Slack
            self.log("📤 Posting to Slack...")
            poster = SlackPoster(
                self.config.slack_webhook_urls,
                self.config.slack_channel_names
            )

            blocks = poster.build_blocks(
                voc_result,
                date_range_str,
                recording_samples=recording_samples,
                product_name="Kissht"
            )

            if not dry_run:
                if not poster.post(blocks):
                    error_msg = "Slack post failed"
                    self.log(f"❌ {error_msg}")
                    return False

            else:
                self.log("⏭️  DRY RUN - Slack post skipped")
                self.log(f"Would post {len(blocks)} blocks to Slack")

            self.log("✅ Slack post successful")

            # 8. Mark as processed
            self.state.mark_processed(email_id)
            self.log(f"✅ Email marked as processed")

            self.log("✅ Daily VOC Bot completed successfully")
            self.log("=" * 60)
            return True

        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            self.log(f"❌ {error_msg}")
            self._post_slack_error(error_msg)
            return False

    def _test_slack(self) -> bool:
        """Post test message to Slack"""
        self.log("🧪 Testing Slack webhook...")

        from voc_engine import VocResult

        demo_result = VocResult(
            executive_summary=[
                "✅ VOC bot is working correctly",
                "✅ Slack webhook is active",
                "✅ Message formatting is correct",
                "✅ All systems operational",
                "✅ Ready for daily analysis"
            ],
            top_friction_points=[
                {
                    "name": "Test Friction Point 1",
                    "evidence_pct": 45.0,
                    "root_cause": "This is a test",
                    "action": "Verify Slack message appears",
                    "confidence": "HIGH"
                }
            ],
            metrics={
                "total_calls": 100,
                "objection_rate_pct": 50.0,
                "avg_call_duration_sec": 75,
                "calls_with_sentiment_flagged": 25
            },
            sentiment_flags=[
                {
                    "sentiment_type": "test",
                    "count": 25,
                    "pct": 25.0,
                    "sample_quote": "Test message"
                }
            ],
            raw_analysis="Test"
        )

        poster = SlackPoster(
            self.config.slack_webhook_urls,
            self.config.slack_channel_names
        )

        blocks = poster.build_blocks(
            demo_result,
            "Test",
            product_name="VOC Bot Test"
        )

        if poster.post(blocks):
            self.log("✅ Test post successful - check Slack!")
            return True
        else:
            self.log("❌ Test post failed - check webhook URLs")
            return False

    def _post_slack_error(self, error_msg: str) -> None:
        """Post error to Slack"""
        try:
            poster = SlackPoster(
                self.config.slack_webhook_urls,
                self.config.slack_channel_names
            )
            poster.post_error(error_msg)
        except:
            pass


def main():
    """CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Daily VOC Insight Bot"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulate pipeline without posting to Slack"
    )
    parser.add_argument(
        "--test-slack",
        action="store_true",
        help="Post test message to Slack and exit"
    )

    args = parser.parse_args()

    try:
        # Load configuration
        config = load_config()

        # Run bot
        bot = DailyVocBot(config)
        success = bot.run(dry_run=args.dry_run, test_slack=args.test_slack)

        sys.exit(0 if success else 1)

    except ValueError as e:
        print(f"❌ Configuration error:\n{e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
