# Gmail OAuth 2.0 Setup Guide

## Quick Summary

Your `.env` is now configured with:
- ✅ Groq API Key: Active
- ✅ Slack Webhook: Connected to `#cx-insights`
- ✅ Gmail User: `Shadab.shamim@kissht.com`
- ⏳ Gmail OAuth: Needs setup (credentials.json)

## Step-by-Step Setup

### 1. Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Click "Select a Project" → "New Project"
3. Enter project name: `VOC-Insight-Generator`
4. Click "Create"

### 2. Enable Gmail API

1. In the left sidebar, go to **APIs & Services** → **Library**
2. Search for "Gmail API"
3. Click on it → Click **Enable**

### 3. Create OAuth 2.0 Credentials

1. Go to **APIs & Services** → **Credentials**
2. Click **Create Credentials** → **OAuth 2.0 Client ID**
3. If prompted, click **Configure OAuth Consent Screen** first:
   - Choose **External**
   - Fill in: App name = `VOC Insight Generator`
   - Add your email (Shadab.shamim@kissht.com)
   - Skip optional fields
   - Click **Save and Continue** → **Save and Continue** → **Back to Dashboard**

4. Back at Credentials, click **Create Credentials** → **OAuth 2.0 Client ID**
5. Select **Desktop application**
6. Click **Create**
7. Click **Download JSON** button

### 4. Save Credentials File

1. The downloaded file is named `client_secret_*.json`
2. Copy it to: `/Users/shadabshamim/voc-insight-generator/automation/`
3. Rename it to: `credentials.json`

### 5. Generate Token

Run this command:

```bash
cd /Users/shadabshamim/voc-insight-generator/automation
python3 setup_oauth.py --credentials credentials.json
```

This will:
- Open a browser for you to authorize Gmail access
- Create `token.json` automatically
- You only need to do this once!

### 6. Verify Setup

Run:
```bash
python3 config.py
```

Should see:
```
✅ Configuration loaded successfully
  Gmail user: Shadab.shamim@kissht.com
  Slack channel: #cx-insights
  Groq API configured: Yes
  Cron time (IST): 9:00
  Log directory: /Users/shadabshamim/voc-insight-generator/automation/logs
```

## Next Steps

Once OAuth is complete, run:

```bash
python3 daily_voc_bot.py --dry-run
```

This will test the full flow without posting to Slack.

Then to post to Slack:

```bash
python3 daily_voc_bot.py
```

---

**Questions?** Check the logs at: `/automation/logs/cron.log`
