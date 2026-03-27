# VOC Analysis Examples

Real-world examples of VOC analysis output from the skill.

---

## Example 1: RevRag Personal Lending Platform

**Input:**
- 49 call transcripts (March 2026)
- Segment: First-time borrowers, ₹10K-₹50K
- Goal: Increase conversion rate from 28% to 35%

**Output:**

### Finding #1: Loan Amount Mismatch (HIGH CONFIDENCE: 46.9%)

```
Evidence:
- 23 of 49 calls (46.9%)
- Customers request lower amounts than system offers
- Example: Customer asks for ₹11,000, offered ₹17,918-₹18,464

Direct Quote (Original):
"क्या ग्यारह हज़ार का loan नहीं मिल सकता?"

Direct Quote (English):
"Can't I get an 11,000 rupee loan?"

Why It Matters:
- 47% perceive offers as "system-generated and cannot be altered"
- 21% explicitly frustrated they "cannot modify terms"
- 64% overall express objections during calls

Root Cause:
Underwriting algorithm sizes loans aggressively for this customer segment.
Customers are careful, deliberate evaluators—not impulse borrowers.

Business Impact:
- Primary conversion blocker
- Estimated conversion loss: 5-10%

Confidence: HIGH (nearly half of calls, clear pattern, direct quotes in original language)

Recommended Action:
SHORT-TERM (2 weeks):
- Reframe messaging from "system-generated" → "optimized for your profile"
- Train agents on objection response

LONG-TERM (2-3 months):
- Test 1-2 alternative lower-amount tiers
- Review underwriting algorithm (is it too aggressive for this segment?)
- Allow customers to trade amount for rate (e.g., "Accept ₹11K at 18% instead of ₹18K at 12%")

Expected Impact:
- +5-10% conversion rate improvement
- 25-30% reduction in frustration-related objections
```

---

### Finding #2: EMI Transparency (MEDIUM-HIGH: 68% implicit, 25.6% explicit)

```
Evidence:
- 10 customers (25.6%) explicitly ask: "ईएमआई कितनी होगी?" (What's the EMI?)
- 24 additional customers (49%) mention rates/affordability without explicit EMI question
- Total implicit + explicit: 34 of 50 = 68%

Why It Matters:
- Shows financial literacy: customers doing total-cost-of-borrowing math
- Decision accelerator: once they know monthly payment, hesitation often drops
- Critical for affordability perception

Behavioral Pattern:
Customers immediately ask for EMI AFTER learning loan amount.
Sequence: Amount → EMI → "Can I afford this?" → Decision

Business Impact:
- Could reduce call duration by 10-15%
- Fewer objections if EMI is front-and-center
- Builds trust in affordability

Root Cause:
EMI not prominently displayed during offer presentation.
Customers have to ask; system doesn't volunteer.

Confidence: MEDIUM-HIGH (68% mention rate, behavioral pattern consistent)

Recommended Action:
IMMEDIATE (2-4 weeks):
- Highlight monthly payment FIRST in offer UI
- Create affordability calculator (show impact of different loan amounts + tenures)
- Train agents to lead with EMI, not just loan amount

MEDIUM-TERM (1-3 months):
- A/B test: Show EMI first vs. amount first
- Measure: Call duration, hesitation rate, conversion

Expected Impact:
- Shorter calls (10-15% reduction in duration)
- Fewer objections
- Faster decision-making
```

---

### Finding #3: Approval Uncertainty (28% explicit, 92% implicit context)

```
Evidence:
- 11 customers (28.2%) explicitly ask: "क्या approval मिल जाएगा?" (Will I get approval?)
- 36 additional calls (92%) reference approval context implicitly
- Trust gap between preliminary offers and actual approval odds

Customer Quotes:
"Approval mil jaega?" (Will I get approved?)
"Kitne din lag jayege approval ko?" (How long for approval?)
"Kya guaranteed approval hai?" (Is approval guaranteed?)

Why It Matters:
- Trust gap: customers see "offer" and worry it's not real
- Approval probability unknown; creates decision paralysis
- Implicit in nearly ALL conversations (92%)

Root Cause:
Language uses "Available Offers" but doesn't signal approval confidence.
Customers conflate preliminary offers with final approval odds.

Business Impact:
- Decision hesitation
- Lost conversions from customers who "want to think"
- Lower confidence in proceeding

Confidence: MEDIUM-HIGH (explicit: 28%, implicit: 92%; clear pattern)

Recommended Action:
SHORT-TERM (1-2 weeks):
- Reframe language: "Available Offers" → "Pre-Approved Offers"
- Add approval probability % (e.g., "92% approval odds")
- Train agents to say: "Your preliminary approval shows 92% odds of final approval"

MEDIUM-TERM (2-3 weeks):
- Test messaging variants with A/B test
- Measure: Confidence signals, objection rate

Expected Impact:
- Reduces skepticism (5-8% lift in confidence)
- Faster decisions (customers feel "almost approved")
- Higher conversion for customers in approval window
```

---

## Example 2: Customer Behavior Patterns

### Pattern #1: Structured Information-Seekers (NOT Impulse Borrowers)

```
Evidence:
- Average 6-8 customer interaction turns per 78-second call
- Deliberate pace; multiple questions before decision
- Clear progression: Amount → EMI → Approval → Terms → Approval

Implication:
This is NOT a high-velocity sales motion. Customers want details, not pressure.

Recommendation:
- Avoid aggressive sales tactics
- Provide transparency upfront (rates, terms, approval odds)
- Enable self-service exploration (calculators, comparisons)
- Longer calls ≠ bad; means customer is evaluating thoroughly
```

### Pattern #2: High Objection Rate ≠ Abandonment

```
Evidence:
- 64% express explicit concerns ("नहीं" / No, hesitation)
- BUT 41% of those still achieve clarity and are "ready to proceed"
- Objections are part of evaluation process, not disqualification

Implication:
Customers are careful EVALUATORS, not rejecting outright.
Objections = "I want to understand more before committing"

Recommendation:
- Don't interpret objections as "lost deals"
- Develop objection-handling scripts (see training section)
- View objections as engagement signal
- Expected improvement: 10-15% of objectors convert with better scripting
```

### Pattern #3: Customer-Controlled Exit (91.8% user-initiated hangups)

```
Evidence:
- Only 4% technical disconnections
- 91.8% customer initiates end of call
- No evidence of forced holds or pressure

Implication:
POSITIVE: Customers feel empowered and in control
RISK: May indicate lower conversion despite positive interactions

Recommendation:
- Follow-up communication critical (call them back, send SMS with offer)
- Don't rely on single call; use multi-touch approach
- Track post-call conversion separately from call metrics
```

---

## Example 3: Friction Points (Prioritized)

### Friction Point #1: Perceived Inflexibility

**Severity:** HIGH (47% of interactions)

**System Quote:**
```
"यह offer system-generated है... उससे कम या ज़्यादा नहीं किया जा सकता"
Translation: "This offer is system-generated—the amount shown can't be made less or more"
```

**Why It Frustrates:**
In traditional lending, negotiation is expected. Your marketplace presents as binary: take it or leave it.

**Quick Fix (2 weeks):**
Reframe messaging: "system-generated" → "optimized for your profile (risk-adjusted pricing protects both of us)"

**Long-term Fix (2-3 months):**
Test 1-2 alternative amount tiers. Allow customers to accept lower amount at slightly higher rate.

**Expected Impact:** 25-30% reduction in frustration; conversion lift of 3-5%

---

### Friction Point #2: Multiple Lenders = Cognitive Load

**Severity:** MEDIUM (29% of calls)

**Problem:**
Showing 3 lenders with different EMIs confuses customers.
Customers struggle to compare without side-by-side visuals.

**Action:**
Better UI comparison OR improve agent explanation flow.

**Expected Impact:** Shorter decision time; clearer preference; higher conversion confidence

---

### Friction Point #3: Rate Transparency = Table-Stakes

**Severity:** MEDIUM (68% mention)

**Problem:**
Rate competitiveness expected; not a differentiator.
Customers benchmark against others mentally.

**Action:**
Highlight EMI affordability; show competitor benchmarks (if advantageous).

**Expected Impact:** Competitive positioning clarity; faster decisions

---

## Example 4: 30-Day Action Plan (Priority #1: Loan Amount Mismatch)

### Week 1: Messaging & Training

```
Monday:
- Update agent script: Add 3 new responses to "Can I get ₹11K?"
- Response 1: "Your profile shows ₹18K optimized offer. Can we explore that first?"
- Response 2: "If you prefer ₹11K, I can show you alternative options..."
- Response 3: "This amount is calculated to maximize your approval odds while staying affordable"

Wednesday:
- Train 100% of agents on new objection-handling script
- Role-play with top 3 objections from data
- Measure: Agent adoption, script use

Friday:
- Update UI copy: Change "system-generated" → "optimized for you"
- A/B test with 10% of traffic
```

### Week 2: Product Testing

```
Monday:
- Develop lower-amount alternative tiers
- Test: ₹11K at 16% vs. ₹18K at 12% offer
- Technical setup (2 days)

Wednesday:
- Launch A/B test to 20% of segment
- Control: Current offering
- Test: Alternative tier available

Friday:
- Measure early signals: Objection rate, conversion rate
```

### Week 3: Measurement & Feedback

```
Daily:
- Monitor A/B test metrics (conversion, objection rate, call duration)
- Gather agent feedback on new scripts

Friday:
- Analyze: Is alternative tier cannibalizing? Is conversion improving?
- Decision: Scale test, pivot, or abandon
```

### Week 4: Scale or Pivot

```
Based on Week 3 results:
- If successful: Roll out to full segment
- If mixed: Refine messaging or tier structure
- If unsuccessful: Investigate objection theme (different root cause?)
```

### Success Metrics

```
BASELINE (Before):
- Objection rate on loan amount: 46.9%
- Conversion rate: 28%
- Avg call duration: 78 seconds

TARGET (After 30 days):
- Objection rate on loan amount: 25-30% (45% reduction)
- Conversion rate: 31-33% (+3-5%)
- Avg call duration: 70 seconds (more efficient)
- Customer sentiment: +2 points on satisfaction scale
```

---

## Example 5: Customer Segments & Targeted Messaging

### Segment A: "Careful Evaluators" (35% of calls)

```
Profile:
- Request lower amounts than offered
- Ask 6-8 questions before deciding
- High approval anxiety
- Compare rates and terms carefully

Behavior:
- Lengthy calls (90+ seconds)
- Multiple follow-up questions
- Often end with "Let me think"

Conversion Lift Opportunity:
- Messaging: Emphasize "optimized for your profile"
- Product: Allow amount negotiation
- Expected impact: +8-12% conversion

Recommended Actions:
1. Pre-approve lower amounts (reduce anxiety)
2. Show approval probability upfront
3. Provide side-by-side comparisons
```

### Segment B: "Quick Deciders" (25% of calls)

```
Profile:
- Accept offered amount quickly
- Few questions (2-3)
- Fast decision-making
- Trust-based rather than analytical

Behavior:
- Shorter calls (40-50 seconds)
- Minimal objections
- Higher conversion likelihood

Conversion Lift Opportunity:
- Messaging: "Ready to proceed" option
- Product: Fast checkout for quick-deciders
- Expected impact: +2-3% conversion (already high)

Recommended Actions:
1. Streamline checkout for this segment
2. Reduce friction (fewer confirmation steps)
3. Enable instant approval messaging
```

### Segment C: "Rate Shoppers" (40% of calls)

```
Profile:
- Fixate on rate/EMI
- Compare across lenders
- Accept amount once rate is competitive
- Benchmark-focused

Behavior:
- EMI-first questions
- Multiple lender comparisons
- High rate sensitivity

Conversion Lift Opportunity:
- Messaging: Highlight rate competitiveness
- Product: Show competitor comparison
- Expected impact: +5-8% conversion

Recommended Actions:
1. Lead with rate (not amount)
2. Show competitive positioning
3. Highlight affordability (EMI calculator)
```

---

## How to Use These Examples

1. **As a Template:** Follow the structure for your own analysis
2. **As a Quality Standard:** Match this level of detail + confidence scoring
3. **As Proof:** Show leadership the depth of insights possible
4. **As a Training Tool:** Use to train PMs on VOC analysis

---

**Questions?** See [PROMPT_TEMPLATE.md](./PROMPT_TEMPLATE.md) for detailed guidance.
