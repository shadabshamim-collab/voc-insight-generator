"""
Slack Block Kit formatter and poster for VOC insights
Creates rich, formatted Slack messages
"""

import requests
from typing import Dict, List, Any, Optional
from datetime import datetime
from voc_engine import VocResult


class SlackPoster:
    """Formats and posts VOC insights to multiple Slack channels"""

    def __init__(self, webhook_urls: List[str], channel_names: List[str] = None):
        """
        Initialize poster

        Args:
            webhook_urls: List of Slack Incoming Webhook URLs (one per channel)
            channel_names: List of channel names for logging
        """
        if isinstance(webhook_urls, str):
            # Handle single webhook URL for backward compatibility
            webhook_urls = [webhook_urls]

        self.webhook_urls = webhook_urls
        self.channel_names = channel_names or [f"channel_{i+1}" for i in range(len(webhook_urls))]

    def build_blocks(
        self,
        voc_result: VocResult,
        date_range: str,
        recording_samples: List[Dict[str, Any]] = None,
        product_name: str = "Kissht"
    ) -> List[Dict[str, Any]]:
        """
        Build Slack Block Kit message blocks

        Args:
            voc_result: VocResult from analysis
            date_range: Date range string (e.g., "26-27 Mar 2026")
            recording_samples: List of calls with recording URLs
            product_name: Product name for header

        Returns:
            List of Slack block dicts
        """
        blocks = []

        # Header block
        blocks.append({
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": f"🎯 Daily VOC Insights | {product_name} CS | {date_range}",
                "emoji": True
            }
        })

        blocks.append({"type": "divider"})

        # Metrics snapshot
        metrics = voc_result.metrics
        metric_fields = [
            {
                "type": "mrkdwn",
                "text": f"📊 *Total Calls*\n{metrics.get('total_calls', 'N/A')}"
            },
            {
                "type": "mrkdwn",
                "text": f"🔄 *Objection Rate*\n{metrics.get('objection_rate_pct', 0):.1f}%"
            },
            {
                "type": "mrkdwn",
                "text": f"⏱️ *Avg Duration*\n{metrics.get('avg_call_duration_sec', 0)}s"
            },
            {
                "type": "mrkdwn",
                "text": f"🚨 *Sentiment Flagged*\n{metrics.get('calls_with_sentiment_flagged', 0)} ({(metrics.get('calls_with_sentiment_flagged', 0) / max(metrics.get('total_calls', 1), 1) * 100):.1f}%)"
            },
        ]

        blocks.append({
            "type": "section",
            "fields": metric_fields
        })

        blocks.append({"type": "divider"})

        # Executive summary
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*🔍 Executive Summary (Product Team)*"
            }
        })

        summary_text = "\n".join([f"• {bullet}" for bullet in voc_result.executive_summary[:5]])
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": summary_text
            }
        })

        blocks.append({"type": "divider"})

        # Top friction points (with recordings)
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*🔥 Top 5 Friction Points*"
            }
        })

        friction_text_parts = []
        for i, fp in enumerate(voc_result.top_friction_points[:5], 1):
            name = fp.get('name', 'Unknown')
            pct = fp.get('evidence_pct', 0)
            action = fp.get('action', 'TBD')
            confidence = fp.get('confidence', 'MEDIUM')

            friction_text_parts.append(f"*{i}. {name}* — {pct:.1f}%")
            friction_text_parts.append(f"   └ {action}")

        friction_text = "\n".join(friction_text_parts)

        # Add recording links if available
        if recording_samples:
            friction_text += "\n\n*📹 Sample Recordings:*"
            for sample in recording_samples[:3]:
                call_id = sample.get('call_id', 'Unknown')
                url = sample.get('recording_url', '#')
                friction_text += f"\n   • <{url}|{call_id}>"

        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": friction_text
            }
        })

        blocks.append({"type": "divider"})

        # Sentiment flags
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*🚨 Customer Sentiment Flags*"
            }
        })

        sentiment_parts = []
        for flag in voc_result.sentiment_flags:
            stype = flag.get('sentiment_type', 'Unknown').title()
            count = flag.get('count', 0)
            pct = flag.get('pct', 0)
            quote = flag.get('sample_quote', '')

            sentiment_parts.append(f"• *{stype}:* {count} calls ({pct:.1f}%)")
            if quote:
                sentiment_parts.append(f"  _{quote}_")

        sentiment_text = "\n".join(sentiment_parts)
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": sentiment_text
            }
        })

        blocks.append({"type": "divider"})

        # Footer
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S IST")
        blocks.append({
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": f"⚡ Powered by VOC Insight Generator | {timestamp}"
                }
            ]
        })

        return blocks

    def post(self, blocks: List[Dict[str, Any]]) -> bool:
        """
        Post blocks to all Slack webhooks (multiple channels)

        Args:
            blocks: List of Slack blocks

        Returns:
            True if all posts successful, False if any failed
        """
        payload = {
            "blocks": blocks,
            "text": "Daily VOC Insights"  # Fallback text
        }

        all_success = True

        for i, webhook_url in enumerate(self.webhook_urls):
            try:
                channel_name = self.channel_names[i] if i < len(self.channel_names) else f"channel_{i+1}"
                response = requests.post(
                    webhook_url,
                    json=payload,
                    timeout=10
                )

                if response.status_code == 200:
                    print(f"✅ Posted to #{channel_name}")
                else:
                    print(f"❌ Post to #{channel_name} failed: {response.status_code}")
                    all_success = False

            except Exception as e:
                channel_name = self.channel_names[i] if i < len(self.channel_names) else f"channel_{i+1}"
                print(f"❌ Post to #{channel_name} error: {e}")
                all_success = False

        if all_success:
            print("✅ Slack post successful (all channels)")
        return all_success

    def post_error(self, error_message: str, date_range: str = "Today") -> bool:
        """
        Post error alert to Slack

        Args:
            error_message: Error description
            date_range: Date range for context

        Returns:
            True if successful
        """
        try:
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"⚠️ VOC Insights Error | {date_range}",
                        "emoji": True
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Error:* {error_message}"
                    }
                },
                {
                    "type": "context",
                    "elements": [
                        {
                            "type": "mrkdwn",
                            "text": f"⚡ {datetime.now().strftime('%Y-%m-%d %H:%M:%S IST')}"
                        }
                    ]
                }
            ]

            return self.post(blocks)

        except Exception as e:
            print(f"❌ Error alert failed: {e}")
            return False


def demo_blocks() -> List[Dict[str, Any]]:
    """Generate demo blocks for testing"""
    from voc_engine import VocResult

    # Create demo result
    demo_result = VocResult(
        executive_summary=[
            "Loan amount mismatch remains #1 blocker (47% of calls)",
            "EMI transparency drives faster customer decisions",
            "41% achieve clarity and are ready to proceed",
            "Approval anxiety implicit in 92% of interactions",
            "System-generated messaging triggers pushback"
        ],
        top_friction_points=[
            {
                "name": "Loan Amount Mismatch",
                "evidence_pct": 47.0,
                "evidence_count": 23,
                "root_cause": "Underwriting algorithm sizes too aggressively",
                "action": "Review algorithm; test lower-amount tiers",
                "confidence": "HIGH"
            },
            {
                "name": "EMI Transparency",
                "evidence_pct": 25.6,
                "evidence_count": 12,
                "root_cause": "Monthly payment not highlighted in offer",
                "action": "Display EMI prominently; add calculator",
                "confidence": "HIGH"
            },
        ],
        metrics={
            "total_calls": 49,
            "objection_rate_pct": 64.3,
            "avg_call_duration_sec": 78,
            "calls_with_sentiment_flagged": 23
        },
        sentiment_flags=[
            {
                "sentiment_type": "frustrated",
                "count": 34,
                "pct": 30.1,
                "sample_quote": "Cannot modify terms"
            },
            {
                "sentiment_type": "positive",
                "count": 45,
                "pct": 39.5,
                "sample_quote": "Smooth process, got approved"
            }
        ],
        raw_analysis="Full analysis here"
    )

    demo_samples = [
        {"call_id": "CALL_001", "recording_url": "https://example.com/rec1.mp3"},
        {"call_id": "CALL_002", "recording_url": "https://example.com/rec2.mp3"},
    ]

    poster = SlackPoster("https://hooks.slack.com/...", "voc-insights")
    return poster.build_blocks(demo_result, "26-27 Mar 2026", demo_samples)


if __name__ == "__main__":
    import json
    blocks = demo_blocks()
    print(json.dumps(blocks, indent=2))
