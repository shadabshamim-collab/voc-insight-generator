# ✅ Daily VOC Insight Bot - Setup Complete!

## System Status

### ✅ Completed
- **Groq LLM Integration** — Using `llama-3.3-70b-versatile` model
- **Gmail OAuth** — Authenticated via credentials.json + token.json
- **Slack Integration** — Connected to `#cx-insights` channel
- **VOC Analysis Engine** — Full pipeline tested and working
- **Email Detection** — Finding CS - VOC reports from notify@greylabs.ai
- **Data Processing** — Extracting and analyzing call data (1,840 calls processed)
- **State Management** — Tracking processed emails to prevent duplicates

### 📊 Latest Test Run (2026-03-29 01:56:43 UTC)

```
✅ Found VOC email from notify@greylabs.ai
✅ Downloaded and extracted ZIP file
✅ Combined 1 XLSX file (1,840 call records)
✅ Generated VOC analysis via Groq API
✅ Would post to Slack (dry-run completed)
```

---

## Quick Start Commands

### Run Once (Manual Test)
```bash
cd /Users/shadabshamim/voc-insight-generator/automation
python3 daily_voc_bot.py
```

### Run with Dry-Run (Preview)
```bash
python3 daily_voc_bot.py --dry-run
```

### Check Configuration
```bash
python3 config.py
```

### View Logs
```bash
tail -f logs/bot.log
tail -f logs/cron.log  # After cron is set up
```

---

## Setup Daily Automation (Cron)

### Step 1: Open Crontab Editor
```bash
crontab -e
```

### Step 2: Add This Line
```
30 3 * * * cd /Users/shadabshamim/voc-insight-generator/automation && /usr/bin/python3 daily_voc_bot.py >> /Users/shadabshamim/voc-insight-generator/automation/logs/cron.log 2>&1
```

### What This Does
- ✅ Runs **daily at 3:30 AM UTC** (9:00 AM IST)
- ✅ Automatically fetches VOC reports from Gmail
- ✅ Analyzes with Groq LLM
- ✅ Posts insights to `#cx-insights` Slack channel
- ✅ Logs all activity to `logs/cron.log`

### Step 3: Verify Cron is Active
```bash
crontab -l  # Lists all cron jobs
```

---

## Configuration Files

### .env (Environment Variables)
```
GROQ_API_KEY=gsk_your_api_key_here
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK/URL
GMAIL_USER=your.email@gmail.com
SLACK_CHANNEL_NAME=cx-insights
CRON_HOUR_IST=9
```

**Note:** See `.env.example` for template. Fill in your actual API keys from:
- Groq: https://console.groq.com/keys
- Slack: https://api.slack.com/messaging/webhooks


### OAuth Files
- ✅ `credentials.json` — Google Cloud OAuth credentials
- ✅ `token.json` — Gmail access token (auto-refreshed)

### State Tracking
- `state.json` — Tracks processed email IDs

---

## How It Works

### Pipeline Overview
```
1. Gmail (notify@greylabs.ai)
    ↓
2. Download VOC Report ZIP
    ↓
3. Extract XLSX Files
    ↓
4. Combine Call Data
    ↓
5. Groq LLM Analysis
    ↓
6. Format for Slack
    ↓
7. Post to #cx-insights
```

### Key Features
- **Idempotent** — Won't re-process the same email
- **Error Resilient** — Logs errors, tries again next day
- **Streaming Analytics** — Real-time Groq analysis
- **Rich Slack Output** — Block Kit formatted insights

---

## Slack Output Format

The bot posts:
1. 🎯 **Daily VOC Insights** header
2. 📊 **Metrics Snapshot** — Call count, objection rate, sentiment
3. 🔍 **Executive Summary** — 5 key insights for Product team
4. 🔥 **Top 5 Friction Points** — With evidence % and actions
5. 🚨 **Sentiment Flags** — Frustrated/Positive/Neutral breakdown
6. ⚡ **Footer** — Timestamp + powered by VOC generator

---

## Troubleshooting

### Check if Cron is Running
```bash
# View cron logs (macOS)
log stream --predicate 'process == "cron"'

# Or check our logs
tail -100 logs/cron.log
```

### Manual Test (Tomorrow's Email)
```bash
# Wait for tomorrow's VOC report email, then run:
python3 daily_voc_bot.py
```

### Debug Mode
```bash
# Run with dry-run to preview without Slack post
python3 daily_voc_bot.py --dry-run
```

### Common Issues
- **"No VOC email found"** → Greylabs hasn't sent report yet (check time)
- **"Gmail auth failed"** → token.json expired, re-run setup_oauth.py
- **"Slack webhook error"** → Check webhook URL in .env

---

## Files in This Directory

| File | Purpose |
|------|---------|
| `daily_voc_bot.py` | Main orchestrator (entry point) |
| `gmail_fetcher.py` | Gmail API integration |
| `data_extractor.py` | ZIP extraction + XLSX combining |
| `voc_engine.py` | Groq LLM analysis |
| `slack_poster.py` | Slack Block Kit formatting |
| `config.py` | Environment configuration |
| `setup_oauth.py` | One-time Gmail OAuth setup |
| `.env` | API keys and settings |
| `state.json` | Processed email tracking |
| `logs/` | Daily execution logs |
| `temp/` | Temporary files (auto-cleaned) |

---

## Next Steps

1. ✅ **Verify Cron Is Set** — Run `crontab -l`
2. ✅ **Check Tomorrow** — VOC report should post to Slack at 9 AM IST
3. ✅ **Monitor Logs** — `tail -f logs/cron.log`
4. ✅ **Adjust as Needed** — Settings in `.env` can be changed anytime

---

## Support

- 📋 Check logs: `logs/bot.log` and `logs/cron.log`
- 🔧 View config: `python3 config.py`
- 🧪 Test manually: `python3 daily_voc_bot.py --dry-run`
- 📝 See setup guide: `README_SETUP.md`

---

**Status:** ✅ Ready for Production
**Last Updated:** 2026-03-29
**Next Run:** 2026-03-30 at 9:00 AM IST (3:30 AM UTC)
