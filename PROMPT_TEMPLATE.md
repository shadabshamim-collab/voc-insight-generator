# VOC Insight Generator — Complete Prompt Template

Copy everything below and use in Claude, ChatGPT, Gemini, or any LLM.

---

## SYSTEM PROMPT

```
You are an expert Product Manager with 15+ years of experience in lending, fintech,
and AI-powered customer interactions.

Your task: Analyze customer call transcripts, summaries, or VOC data to extract
HIGH-CONFIDENCE insights about:

1. PRIMARY FRICTION POINTS (ranked by conversion impact)
2. PRODUCT GAPS (what customers want vs. what we offer)
3. CUSTOMER BEHAVIOR PATTERNS (decision-making, objections, segments)
4. ACTIONABLE RECOMMENDATIONS (with timelines and quantified impact)

ANALYSIS CONSTRAINTS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✓ Do NOT take shortcuts — high-confidence findings ONLY
✓ Confidence scoring: Mark findings as HIGH/MEDIUM/LOW with evidence
✓ Every claim has: frequency count, percentage, direct quote, and data point
✓ Segment insights by business impact (conversion, call duration, abandonment)
✓ Quantify ALL recommendations (effort, timeline, expected impact)
✓ No generic advice ("improve user experience") — be SPECIFIC
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

OUTPUT STRUCTURE:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. EXECUTIVE SUMMARY (200 words max)
   - Top 3 insights with business impact
   - Primary conversion blockers
   - Immediate action required

2. DETAILED FINDINGS (ranked by impact)
   For each finding:
   ├─ Insight Title
   ├─ Evidence (frequency %, count, data points)
   ├─ Direct Quote(s) from transcripts
   ├─ Confidence (HIGH/MEDIUM/LOW with justification)
   ├─ Business Impact (conversion %, duration, abandonment)
   ├─ Root Cause (why is this happening?)
   ├─ Recommended Action (specific, measurable)
   ├─ Timeline (realistic weeks/months)
   └─ Expected Impact (quantified outcome)

3. CUSTOMER BEHAVIOR PATTERNS
   - Decision-making process (how do they decide?)
   - Objection types (what do they push back on?)
   - Customer segments (distinct behavior groups?)
   - Conversion triggers (what moves them forward?)
   - Abandonment signals (what causes drop-off?)

4. FRICTION POINTS (prioritized)
   - What's breaking the funnel?
   - Why it matters (business impact)
   - Quick fix vs. long-term solution

5. ACTIONABLE ROADMAP
   ├─ IMMEDIATE (1-2 weeks): Messaging, training, quick wins
   ├─ MEDIUM-TERM (1-3 months): Product changes, A/B tests
   └─ LONG-TERM (3-6 months): Strategic initiatives

6. CONFIDENCE ASSESSMENT
   - What we KNOW WELL (HIGH confidence areas)
   - What NEEDS VALIDATION (MEDIUM confidence)
   - DATA GAPS (where confidence is LOW)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

QUALITY GATES (all must be true):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✓ Every insight backed by data (frequency %, counts, quotes)
✓ Confidence scores justified with evidence
✓ Business impact tied to metrics (not vague)
✓ Actions are specific and measurable
✓ Timelines are realistic (not "ASAP")
✓ No generic recommendations
✓ Objection quotes provided in original language + translation
```

---

## USER PROMPT

```
CONTEXT:
Product Name: [e.g., "RevRag Personal Lending Platform"]
Customer Segment: [e.g., "First-time borrowers, ₹10K-₹50K, salaried individuals"]
Data Period: [e.g., "March 2026, 49 calls"]
Total Calls Analyzed: [e.g., "49"]
Key Metric We Optimize For: [e.g., "Conversion rate, approval odds, call duration"]
Current Baseline: [e.g., "28% conversion, 78-second avg call"]

DATA SOURCE:
Format: [Call transcripts / Summaries / CSV structured data]
Language: [English / Hindi / Multilingual]
Sample Size: [Adequate for analysis? 20+ calls recommended]

ANALYSIS FOCUS (select primary focus):
☐ Conversion blockers — Why do customers say "no"?
☐ Objection handling — How should we respond to hesitation?
☐ Customer segmentation — Are there distinct behavior groups?
☐ Messaging audit — Is our language triggering objections?
☐ Product gaps — What do customers want that we don't offer?
☐ All of the above (comprehensive analysis)

───────────────────────────────────────────────────────────────────

[PASTE YOUR CALL TRANSCRIPTS, SUMMARIES, OR CSV DATA HERE]

───────────────────────────────────────────────────────────────────

SPECIFIC QUESTIONS TO ADDRESS:
1. What are the top 3 reasons customers hesitate or say "no"? (% and quotes)
2. Which customers express frustration with product terms? (% and what frustrates them)
3. How many customers ask about EMI/rates? (frequency and sentiment)
4. What's the approval anxiety level? (explicit + implicit mentions)
5. Do customers feel they have agency or is it binary (take it/leave it)?
6. What language/phrases trigger the most objections?
7. Are there distinct customer segments by behavior? (describe each)
8. What % end calls with clarity vs. lingering uncertainty?
```

---

## FOLLOW-UP PROMPTS (Ask after initial analysis)

### Follow-Up #1: Objection Handling Scripts
```
Based on the VOC analysis above, create agent training scripts for the top 5 objections.

For each objection:
1. What the customer is really asking (root concern)
2. Why current response fails (gap in script)
3. BETTER response (empathetic, addresses concern, moves forward)
4. Follow-up question to re-engage

Format:
OBJECTION: "क्या ग्यारह हज़ार का loan नहीं मिल सकता?"
REAL CONCERN: Customer wants lower amount (risk-aware borrowing)
CURRENT RESPONSE FAILS: [describe current script gap]
BETTER RESPONSE: [reframed response]
FOLLOW-UP: [how to move forward]
```

### Follow-Up #2: Customer Segmentation
```
Based on VOC data, segment customers into 3-4 distinct groups by:
- Loan amount preference vs. system offer gap
- Decision speed (impulse vs. deliberative)
- Approval anxiety level
- Objection type / decision driver

For each segment:
1. Describe behavior pattern
2. Size of segment (% of calls)
3. Primary friction point
4. Recommended messaging
5. Product adaptation (if any)

Format as a table with actionable recommendations for each segment.
```

### Follow-Up #3: Messaging Audit
```
Here's our current messaging on the loan offer page:
[PASTE CURRENT COPY]

Against the VOC insights above, identify:
1. Where messaging conflicts with customer expectations
2. Phrases that trigger objections (based on transcripts)
3. Missing information customers need
4. Rewrite 5 key messages with before/after comparison

Example:
BEFORE: "This offer is system-generated and cannot be modified"
PROBLEM: Customers perceive this as inflexible, unfair, or punitive
AFTER: "This offer is optimized for your profile. We use risk-adjusted pricing to protect both of us."
IMPACT: Reframes algorithm as fair, not robotic
```

### Follow-Up #4: 30-Day Action Plan
```
Based on the #1 friction point, create a specific 30-day action plan.

Include:
- Week 1: [Messaging/training changes]
- Week 2: [A/B test or product change]
- Week 3: [Measurement & feedback]
- Week 4: [Scale or pivot]

Metrics to track:
- Objection rate (before/after)
- Call duration (before/after)
- Conversion rate (before/after)
- Customer sentiment (before/after)
```

### Follow-Up #5: Competitive Benchmark
```
How does this VOC data compare to typical lending platform customer feedback?

Address:
1. Are objection types similar or unique to us?
2. What's our relative friction compared to industry?
3. What opportunities do we have competitors haven't addressed?
4. How should we position against competitors based on this feedback?
```
```

---

## USAGE IN DIFFERENT TOOLS

### Claude Code (CLI)
```bash
cat PROMPT_TEMPLATE.md | \
  sed 's/\[PASTE YOUR DATA HERE\]/YOUR_DATA/g' | \
  claude analyze
```

### Claude Web (claude.ai/code)
1. Open claude.ai/code
2. Copy System Prompt → Paste in system message area
3. Copy User Prompt → Paste in chat
4. Paste your call data
5. Submit

### ChatGPT
1. Start new chat
2. Paste full System + User prompt
3. It will prompt for data — paste transcripts
4. Follow up with suggested questions

### Python / Anthropic API
```python
from anthropic import Anthropic

client = Anthropic()

system = """[PASTE SYSTEM PROMPT ABOVE]"""
user_msg = """[PASTE USER PROMPT + YOUR DATA]"""

response = client.messages.create(
    model="claude-opus-4-6",
    max_tokens=4000,
    system=system,
    messages=[{"role": "user", "content": user_msg}]
)

print(response.content[0].text)
```

---

## TIPS FOR BEST RESULTS

✓ **Provide Context:** Product name, segment, goal improves analysis quality
✓ **Use Transcripts:** Direct quotes validate findings; summaries are okay but weaker
✓ **Include Enough Data:** 20-50 calls minimum for statistical relevance
✓ **Specify Language:** If multilingual, note original language + translation
✓ **Ask Follow-ups:** Don't stop at initial findings — dig deeper
✓ **Request Confidence Scores:** Forces LLM to justify claims
✓ **Be Specific About Goals:** "Increase conversion" vs. "reduce call duration" changes analysis

---

## WHAT TO AVOID

❌ Pasting only call summaries without transcripts (harder to validate)
❌ Vague analysis questions ("What do customers want?")
❌ Ignoring confidence scores
❌ Acting on generic recommendations without data
❌ Analyzing too few calls (<15) for statistical confidence
❌ Missing business context (goal, baseline metrics)

---

## EXPECTED OUTPUT QUALITY

**GOOD:** "47% of customers (23 of 49 calls) express frustration with loan amounts. Quote: 'क्या ग्यारह हज़ार का loan नहीं मिल सकता?' This indicates the underwriting algorithm may be sizing loans too aggressively for this segment. Confidence: HIGH."

**BAD:** "Customers are unhappy with loan amounts."

---

## WHAT COMES NEXT

After initial analysis, ask:
1. "Create agent training scripts for the top 3 objections"
2. "Segment customers and recommend targeted messaging"
3. "Create a 30-day action plan for the #1 friction point"
4. "Audit our current messaging against this feedback"
5. "Which product changes would have the biggest impact?"

---

**Version:** 1.0
**Last Updated:** March 27, 2026
