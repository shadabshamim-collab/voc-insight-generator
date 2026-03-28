# Daily VOC Bot Setup Guide

Complete step-by-step guide to set up daily VOC insights on Slack.

---

## Prerequisites

- ✅ Python 3.8+
- ✅ macOS (for cron setup)
- ✅ Gmail account (for receiving VOC reports)
- ✅ Slack workspace admin access
- ✅ Claude API key from Anthropic
- ✅ Google Cloud Console account

---

## Setup Steps

### 1. Install Python Dependencies

```bash
cd /Users/shadabshamim/voc-insight-generator/automation

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

Check dependencies:
```bash
pip list | grep -E "anthropic|google|pandas|requests"
```

---

### 2. Google Cloud Console Setup (OAuth 2.0)

**Why:** Daily bot needs permission to read emails from Gmail

#### 2a. Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Click the project selector (top-left)
3. Click "NEW PROJECT"
4. Enter name: `VOC Bot`
5. Click "CREATE"
6. Wait for project to be created

#### 2b. Enable Gmail API

1. In Google Cloud Console, go to **APIs & Services** → **Library**
2. Search for "Gmail API"
3. Click it, then click "ENABLE"
4. Wait for it to enable

#### 2c. Create OAuth 2.0 Credentials

1. Go to **APIs & Services** → **Credentials**
2. Click "**+ CREATE CREDENTIALS**" → **OAuth Client ID**
3. If prompted, click "CONFIGURE CONSENT SCREEN" first:
   - Select **External** (or **Internal** if available)
   - Fill in: App name, User support email
   - Under "Scopes", search and add: `Gmail API > gmail.readonly`
   - Save
4. Back to Credentials, click "**+ CREATE CREDENTIALS**" → **OAuth Client ID**
5. Choose: **Desktop Application**
6. Click "CREATE"
7. Download the JSON file
   - Click the download icon
   - Save as: **`credentials.json`**
   - Place it in: `/Users/shadabshamim/voc-insight-generator/automation/`

#### 2d. Run OAuth Setup

```bash
cd /Users/shadabshamim/voc-insight-generator/automation

python setup_oauth.py --credentials credentials.json
```

What happens:
- Browser opens automatically
- You log in with your Gmail account
- Authorize "VOC Bot" to read emails
- **`token.json`** is created automatically

**Important:** Do NOT share `token.json` or `credentials.json` publicly!

---

### 3. Slack Webhook Setup

**Why:** Bot posts insights to Slack channel

#### 3a. Create Slack App

1. Go to [Slack Apps](https://api.slack.com/apps)
2. Click **"Create New App"** → **"From scratch"**
3. App name: `VOC Insight Bot`
4. Select your workspace
5. Click "CREATE APP"

#### 3b. Enable Incoming Webhooks

1. In app settings, go to **Incoming Webhooks** (left sidebar)
2. Toggle **"Activate Incoming Webhooks"** ON
3. Click **"Add New Webhook to Workspace"**
4. Select channel: `#voc-insights` (or create it first)
5. Click "ALLOW"
6. Copy the **Webhook URL** (looks like: `https://hooks.slack.com/services/...`)

#### 3c. Create Channel (if needed)

1. In Slack, click **"+"** next to channels
2. Name: `voc-insights`
3. Make it public or private as desired
4. Create channel

---

### 4. Create .env Configuration File

```bash
cd /Users/shadabshamim/voc-insight-generator/automation

# Copy the example
cp .env.example .env

# Edit .env with your values
nano .env
```

Fill in these values:

```env
ANTHROPIC_API_KEY=sk-ant-YOUR-KEY-HERE

SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK/URL

GMAIL_USER=your.email@gmail.com

GMAIL_CREDENTIALS_PATH=/Users/shadabshamim/voc-insight-generator/automation/credentials.json

GMAIL_TOKEN_PATH=/Users/shadabshamim/voc-insight-generator/automation/token.json

SLACK_CHANNEL_NAME=voc-insights

CRON_HOUR_IST=9
```

**Where to find these values:**
- `ANTHROPIC_API_KEY`: [console.anthropic.com](https://console.anthropic.com) → API Keys
- `SLACK_WEBHOOK_URL`: From step 3b above
- `GMAIL_USER`: Your Gmail address (e.g., your.email@gmail.com)
- `GMAIL_CREDENTIALS_PATH`: Path to credentials.json you downloaded
- `GMAIL_TOKEN_PATH`: Path to token.json created by setup_oauth.py

---

### 5. Test the Bot

#### Test Configuration

```bash
python config.py
```

Expected output:
```
✅ Configuration loaded successfully
  Gmail user: your.email@gmail.com
  Slack channel: #voc-insights
  Cron time (IST): 9:00
  Log directory: /Users/shadabshamim/voc-insight-generator/automation/logs
```

#### Test Slack Connection

```bash
python daily_voc_bot.py --test-slack
```

You should see a test message in Slack within seconds!

#### Test Full Pipeline (Dry Run)

```bash
python daily_voc_bot.py --dry-run
```

This runs the full pipeline without posting to Slack. Good for testing.

---

### 6. Set Up Cron Job for Daily Execution

The bot runs automatically every day at **9 AM IST (3:30 AM UTC)**.

#### Create cron entry:

```bash
# Open crontab editor
crontab -e

# Add this line (adjust path if needed):
30 3 * * * cd /Users/shadabshamim/voc-insight-generator/automation && /Users/shadabshamim/voc-insight-generator/automation/venv/bin/python daily_voc_bot.py >> /Users/shadabshamim/voc-insight-generator/automation/logs/cron.log 2>&1
```

**Time Explanation:**
- `30 3 * * *` = Every day at 3:30 AM UTC
- That's **9:00 AM IST** (UTC+5:30)
- Runs after most overnight calls are processed

#### Verify cron is set:

```bash
crontab -l
```

Should show your entry.

---

### 7. Monitor Logs

```bash
# Watch real-time logs from cron job
tail -f /Users/shadabshamim/voc-insight-generator/automation/logs/cron.log

# Or check application logs
tail -f /Users/shadabshamim/voc-insight-generator/automation/logs/bot.log
```

---

## Troubleshooting

### Problem: "No VOC email found"

**Cause:** Email from `notify@greylabs.ai` hasn't arrived yet

**Solution:**
- Check that emails are actually coming to your inbox
- Verify subject line contains "CS - VOC"
- Manually check filter configuration

### Problem: "OAuth token not found"

**Cause:** Forgot to run `python setup_oauth.py`

**Solution:**
```bash
python setup_oauth.py --credentials credentials.json
```

### Problem: Slack post fails

**Cause:** Invalid webhook URL

**Solution:**
1. Verify webhook URL is correct in `.env`
2. Test with: `python daily_voc_bot.py --test-slack`
3. If still fails, recreate webhook in Slack

### Problem: Cron job not running

**Cause:** Path issues or permissions

**Solution:**
```bash
# Check cron logs (macOS)
log stream --predicate 'process == "cron"' --level debug

# Manually verify the command works
cd /Users/shadabshamim/voc-insight-generator/automation
source venv/bin/activate
python daily_voc_bot.py
```

### Problem: "Configuration error: Missing required environment variables"

**Cause:** Values not set in `.env`

**Solution:**
```bash
# Check .env exists and has all required values
cat .env

# Ensure no typos in variable names
```

---

## File Structure

```
automation/
├── daily_voc_bot.py        ← Main script (run by cron)
├── config.py               ← Configuration management
├── gmail_fetcher.py        ← Gmail API integration
├── data_extractor.py       ← XLSX data processing
├── voc_engine.py           ← Claude API integration
├── slack_poster.py         ← Slack formatting
├── setup_oauth.py          ← OAuth setup (run once)
├── .env                    ← Your config (DO NOT COMMIT)
├── .env.example            ← Template
├── credentials.json        ← From Google Cloud (DO NOT COMMIT)
├── token.json              ← Generated by setup_oauth.py (DO NOT COMMIT)
├── state.json              ← Processed emails cache
├── requirements.txt        ← Python dependencies
├── logs/
│   ├── bot.log            ← Application logs
│   └── cron.log           ← Cron execution logs
└── README_SETUP.md        ← This file
```

---

## Daily Workflow

Each day at 9 AM IST:

1. **Cron triggers** `daily_voc_bot.py`
2. **Bot searches Gmail** for new VOC report from `notify@greylabs.ai`
3. **If found:**
   - Downloads the VOC report ZIP
   - Extracts XLSX files (handles multi-part files)
   - Combines all call data
   - Sends to Claude for analysis
   - Formats rich Slack message
   - Posts to `#voc-insights`
   - Logs success
4. **If not found:**
   - Logs silently, no error
   - Will try again tomorrow

---

## Key Features

✅ **Automatic Daily Execution** — No manual intervention needed
✅ **Multi-Part XLSX Support** — Combines all XLSX part files
✅ **Duplicate Prevention** — Processes each email only once (state.json)
✅ **Error Alerts** — Posts Slack alert if analysis fails
✅ **Dry Run Mode** — Test without posting to Slack
✅ **Detailed Logging** — Full audit trail in logs/
✅ **Rich Slack Format** — Block Kit with metrics, friction points, recordings

---

## Next Steps

1. ✅ Complete all 7 setup steps above
2. ✅ Verify with: `python daily_voc_bot.py --test-slack`
3. ✅ First real run: wait until 9 AM IST or run manually: `python daily_voc_bot.py`
4. ✅ Check logs: `tail -f logs/cron.log`
5. ✅ Customize Slack message in `slack_poster.py` if needed

---

## Support

- **Issues?** Check `logs/bot.log`
- **Questions?** Review this README or the code comments
- **Bugs?** Check GitHub issues

---

**Last Updated:** March 27, 2026
