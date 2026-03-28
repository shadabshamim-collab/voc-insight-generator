#!/bin/bash
# Setup cron job for VOC Insight Bot

AUTOMATION_DIR="/Users/shadabshamim/voc-insight-generator/automation"
CRON_ENTRY="30 3 * * * /usr/bin/python3 $AUTOMATION_DIR/daily_voc_bot.py >> $AUTOMATION_DIR/logs/cron.log 2>&1"

echo "📋 VOC Insight Bot - Cron Setup"
echo "================================"
echo ""
echo "Open crontab with: crontab -e"
echo ""
echo "Then paste this line:"
echo ""
echo "$CRON_ENTRY"
echo ""
echo "This will run the bot daily at 3:30 AM UTC (9:00 AM IST)"
echo ""
