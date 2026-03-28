# Cron Setup Guide - Step by Step

## The Cron Entry to Add

```
30 3 * * * /usr/bin/python3 daily_voc_bot.py >> /Users/shadabshamim/voc-insight-generator/automation/logs/cron.log 2>&1
```

**What This Means:**
- `30 3` = Run at 3:30 AM UTC (9:00 AM IST)
- `* * *` = Every day, every month, every weekday
- `/usr/bin/python3 daily_voc_bot.py` = Run the bot
- `>> logs/cron.log 2>&1` = Log all output

---

## Manual Setup (macOS/Linux)

### Step 1: Open Crontab Editor
Open your terminal and run:
```bash
crontab -e
```

You'll see an editor open (usually **vim**). It might be empty or have existing cron jobs.

### Step 2: Add the Cron Entry

**If using VIM** (the default editor):

1. Press **`i`** to enter INSERT mode
   - You should see `-- INSERT --` at the bottom

2. Navigate to the end of the file using arrow keys

3. Press Enter to create a new line

4. Copy and paste this line:
   ```
   30 3 * * * /usr/bin/python3 daily_voc_bot.py >> /Users/shadabshamim/voc-insight-generator/automation/logs/cron.log 2>&1
   ```

5. Press **`Esc`** to exit INSERT mode

6. Type **`:wq`** and press **Enter** to save and quit
   - `w` = write
   - `q` = quit

### Step 3: Verify

Run this to see all your cron jobs:
```bash
crontab -l
```

You should see your new entry:
```
30 3 * * * /usr/bin/python3 daily_voc_bot.py >> /Users/shadabshamim/voc-insight-generator/automation/logs/cron.log 2>&1
```

---

## Using NANO Editor (Alternative)

If VIM is confusing, you can use NANO:

1. Run:
   ```bash
   EDITOR=nano crontab -e
   ```

2. Paste the cron entry at the end

3. Press **Ctrl+O**, then **Enter** to save

4. Press **Ctrl+X** to exit

---

## Verify Cron is Running

### Tomorrow Morning (9 AM IST / 3:30 AM UTC)

Check if the bot ran:
```bash
tail -20 /Users/shadabshamim/voc-insight-generator/automation/logs/cron.log
```

You should see:
```
[2026-03-30 03:30:00] [INFO] Daily VOC Bot started
[2026-03-30 03:30:00] [INFO] ✅ Gmail authenticated
[2026-03-30 03:30:00] [INFO] 📧 Searching for VOC report email...
...
[2026-03-30 03:30:XX] [INFO] ✅ Daily VOC Bot completed successfully
```

### Check macOS Cron Logs

```bash
log stream --predicate 'process == "cron"'
```

---

## Remove/Edit Cron Job

### To Remove:
```bash
crontab -r
```

### To Edit Again:
```bash
crontab -e
```

---

## Troubleshooting

### "Permission denied" when saving
- Make sure you've typed `:wq` correctly (not `:wQ` or other variations)
- Try exiting with `:q!` (force quit without saving) and try again

### "crontab: command not found"
- Make sure you're running it from Terminal, not another app
- Try `/usr/bin/crontab -e` with full path

### "No VOC email found" in logs
- Greylabs might not have sent the report yet
- Check if the email exists manually: check your Gmail inbox

### "Gmail auth failed"
- token.json might be expired
- Re-run: `python3 setup_oauth.py --credentials credentials.json`

---

## Done! ✅

Once cron is set up:
- The bot runs **every day at 9 AM IST**
- VOC insights post to **#cx-insights** Slack channel
- Logs track all executions in `logs/cron.log`

No further action needed!
