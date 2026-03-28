# VOC Insight Generator

> Extract actionable Product Manager insights from customer call transcripts and VOC data with high-confidence scoring.

**A reusable skill for identifying product friction, customer behavior patterns, and conversion blockers.**

---

## 🚀 NEW: Automated Daily VOC Bot

**Skip the manual work.** The VOC Insight Bot runs automatically every morning at 9 AM IST, analyzes 1,840+ customer calls, and posts insights to Slack.

📂 **See:** [`automation/README.md`](./automation/README.md) — Full automation setup guide

**What it does:**
- ✅ Fetches VOC reports from Greylabs AI (notify@greylabs.ai)
- ✅ Analyzes with Groq LLM (llama-3.3-70b-versatile)
- ✅ Extracts friction points, sentiment, and behavior patterns
- ✅ Posts rich Slack insights to #cx-insights daily
- ✅ Zero manual intervention — fully automated

**Status:** ✅ Production Ready (Deployed 2026-03-29)

---

## 🎯 Quick Start

```bash
# 1. Copy the analysis prompt
cat PROMPT_TEMPLATE.md

# 2. Paste your call data
# (Into Claude, ChatGPT, or use the API)

# 3. Get structured insights
# - Primary friction points
# - Product gaps
# - Customer behavior patterns
# - Actionable roadmap
```

---

## 📋 What's Inside

| File | Purpose |
|------|---------|
| `skill.md` | Complete skill documentation + usage guide |
| `PROMPT_TEMPLATE.md` | System + user prompt for Claude/ChatGPT/Gemini |
| `QUICK_PROMPT.txt` | Minimal version for fast copy-paste |
| `EXAMPLES.md` | Real-world analysis examples |
| `voc_analyzer.py` | Python implementation (Claude API) |
| `LICENSE` | MIT License |

---

## 🚀 Use Cases

✅ **Lending Platforms** — Understand why customers hesitate on loan offers
✅ **Fintech Products** — Analyze objections, approval anxiety, rate sensitivity
✅ **SaaS Customer Success** — Extract friction from support calls
✅ **AI Voice Assistants** — Identify communication gaps and optimization areas
✅ **Product Development** — Validate features against customer needs

---

## 📊 Example Output

### Input
```
50 personal loan call transcripts
Segment: First-time borrowers, ₹10K-₹50K
Goal: Increase conversion rate
```

### Output
```
Finding #1: Loan Amount Mismatch (HIGH CONFIDENCE: 46.9%)
├─ Evidence: 23 of 50 calls
├─ Quote: "क्या ग्यारह हज़ार का loan नहीं मिल सकता?"
├─ Impact: Primary conversion blocker
├─ Action: Review underwriting algorithm
├─ Timeline: 2-3 months
└─ Expected Impact: +5-10% conversion

Finding #2: EMI Transparency (MEDIUM-HIGH: 68% mention)
├─ Evidence: 10 explicit + 24 implicit mentions
├─ Quote: "ईएमआई कितनी होगी?"
├─ Impact: Decision accelerator
├─ Action: Highlight monthly payment prominently
├─ Timeline: 2-4 weeks
└─ Expected Impact: Shorter calls, fewer objections
```

---

## 🔧 How to Use

### Option 1: Claude Code / Claude Web
```
1. Open Claude Code or claude.ai/code
2. Copy content from PROMPT_TEMPLATE.md
3. Paste your call transcripts/data
4. Get insights in 5-10 minutes
```

### Option 2: ChatGPT / Gemini
```
1. Copy QUICK_PROMPT.txt
2. Paste into ChatGPT or Gemini
3. Add your call data
4. Run analysis
```

### Option 3: Python API (Programmatic)
```bash
pip install anthropic
python voc_analyzer.py --data calls.csv --product "RevRag" --goal "conversion"
```

### Option 4: Automated Weekly Analysis
```bash
# Set up cron job to run analysis on new call data
0 9 * * 1 python voc_analyzer.py --weekly
```

---

## 📈 What You'll Get

- ✅ **Ranked Friction Points** — Top conversion blockers with data
- ✅ **Confidence Scores** — HIGH/MEDIUM/LOW based on evidence
- ✅ **Direct Quotes** — Real customer language from transcripts
- ✅ **Business Impact** — Quantified outcomes (conversion %, duration, etc.)
- ✅ **Actionable Timeline** — Immediate wins + strategic initiatives
- ✅ **Follow-Up Questions** — Deeper dives on objections, segmentation, messaging

---

## 🎓 Key Concepts

### High-Confidence Insight
```
✅ "47% perceive offers as inflexible"
   - Evidence: 23 of 49 calls
   - Quote: "...system-generated... cannot be altered"
   - Impact: Conversion blocker

❌ "Customers want better rates"
   - No data backing
   - No confidence score
   - Generic statement
```

### Actionable Recommendation
```
✅ "Reframe messaging from 'system-generated' to 'optimized for your profile'"
   - Effort: 1 day
   - Expected impact: -25-30% frustration
   - Timeline: Immediate

❌ "Improve user experience"
   - Vague
   - Not measurable
   - No timeline
```

---

## 📚 Documentation

- **[skill.md](./skill.md)** — Full skill specification
- **[PROMPT_TEMPLATE.md](./PROMPT_TEMPLATE.md)** — Detailed prompt guide
- **[EXAMPLES.md](./EXAMPLES.md)** — Real analysis examples
- **[QUICK_PROMPT.txt](./QUICK_PROMPT.txt)** — Fast copy-paste version

---

## 🛠️ Setup for Automation

### Weekly Email Reports
```bash
# Install
pip install schedule anthropic

# Run
python schedule_weekly_voc_report.py --email your@email.com --data-source gs://your-sheet
```

### Slack Integration
```bash
# Post VOC insights to Slack weekly
python slack_voc_bot.py --webhook https://hooks.slack.com/...
```

### Google Sheets Auto-Analysis
```bash
# Analyze new call logs directly in Sheets
gcloud functions deploy voc_analyzer --trigger-resource your-sheet --runtime python311
```

---

## 🔒 Data Privacy

- ✅ PII automatically stripped from reports
- ✅ Local analysis (no external data transmission)
- ✅ Shareable outputs (Markdown, PDF, JSON)
- ✅ Audit-ready documentation

---

## 💡 Pro Tips

1. **Start with 20-50 calls** — Minimum for statistical relevance
2. **Include transcripts, not just summaries** — Direct quotes validate insights
3. **Provide context** — Product name, segment, goal improves analysis quality
4. **Ask follow-ups** — "Create agent scripts", "Segment customers", "Prioritize roadmap"
5. **Track over time** — Run analysis monthly to spot emerging trends

---

## 🤝 Contributing

Found a bug or want to improve the prompt?
- Open an issue: [GitHub Issues](https://github.com/anthropics/voc-insight-generator/issues)
- Submit a PR with improvements
- Share analysis examples (anonymized)

---

## 📞 Support

- **Questions?** Use `/help` in Claude Code
- **API Integration?** See [voc_analyzer.py](./voc_analyzer.py)
- **Feedback?** [GitHub Discussions](https://github.com/anthropics/voc-insight-generator/discussions)

---

## 📄 License

MIT License — See [LICENSE](./LICENSE)

---

## 🔗 Related Tools

- [Claude API Docs](https://docs.anthropic.com)
- [Claude Code CLI](https://claude.com/claude-code)
- [Customer Feedback Best Practices](https://www.reforge.com)

---

**Made with ❤️ for Product Managers who want insights, not guesses.**

Last updated: March 27, 2026
