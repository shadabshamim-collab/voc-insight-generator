"""
Gmail Fetcher using Google Workspace MCP
Eliminates need for credentials.json / token.json setup
"""

import json
import re
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional, Tuple
from dataclasses import dataclass


@dataclass
class VOCEmail:
    """VOC email metadata"""
    message_id: str
    thread_id: str
    subject: str
    date: str
    from_email: str


def search_voc_emails(days_back: int = 1) -> Optional[VOCEmail]:
    """
    Search for latest unprocessed VOC email

    This function would be called by the orchestrator with MCP context.
    For now, returns example structure.

    Returns:
        VOCEmail object with message_id, or None if not found
    """
    # Query: from:notify@greylabs.ai subject:CS - VOC
    # Results would come from mcp__google-workspace__search_gmail_messages
    # This is a template for integration

    return None


def get_email_content_for_download_link(message_id: str) -> Optional[str]:
    """
    Get email content and extract download link

    The VOC email has HTML structure:
    <a href="https://...">Download CS - VOC Report</a>

    This function should:
    1. Call mcp__google-workspace__get_gmail_message_content
    2. Parse for download link pattern
    3. Return the download URL
    """
    # Would be implemented with MCP context
    # For now, placeholder
    return None


def mark_processed(email_id: str, state_file: str = "state.json") -> None:
    """Mark email as processed"""
    state_path = Path(state_file)

    if state_path.exists():
        with open(state_path, 'r') as f:
            state = json.load(f)
    else:
        state = {"processed_emails": [], "last_run": None}

    if email_id not in state["processed_emails"]:
        state["processed_emails"].append(email_id)

    state["last_run"] = datetime.utcnow().isoformat() + "Z"

    with open(state_path, 'w') as f:
        json.dump(state, f, indent=2)


def is_already_processed(email_id: str, state_file: str = "state.json") -> bool:
    """Check if email was already processed"""
    state_path = Path(state_file)

    if not state_path.exists():
        return False

    with open(state_path, 'r') as f:
        state = json.load(f)

    return email_id in state.get("processed_emails", [])


# NOTE: The actual implementation requires MCP context from the orchestrator
# This module is designed to be called from daily_voc_bot_mcp.py which has MCP access
