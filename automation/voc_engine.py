"""
VOC Analysis Engine - Groq LLM integration
Requests structured JSON output for Slack formatting
"""

import json
from dataclasses import dataclass
from typing import Optional, List, Dict, Any
from groq import Groq


@dataclass
class FrictionPoint:
    """Structured friction point"""
    name: str
    evidence_pct: float
    root_cause: str
    action: str
    confidence: str


@dataclass
class SentimentFlag:
    """Structured sentiment flag"""
    sentiment_type: str  # e.g., "frustrated", "confused", "positive"
    count: int
    pct: float
    sample_quote: str


@dataclass
class VocResult:
    """Structured VOC analysis result"""
    executive_summary: List[str]  # 5 bullets
    top_friction_points: List[Dict[str, Any]]  # List of friction point dicts
    metrics: Dict[str, Any]  # call_count, objection_rate, avg_duration, sentiment_breakdown
    sentiment_flags: List[Dict[str, Any]]  # List of sentiment flag dicts
    raw_analysis: str  # Full text for fallback


# System prompt for Claude (requests JSON output)
ANALYSIS_SYSTEM_PROMPT = """You are an expert Product Manager specializing in lending, fintech, and AI-powered customer interactions.

Your task: Analyze customer call data and extract HIGH-CONFIDENCE insights.

RESPONSE FORMAT: You MUST respond with valid JSON (no markdown, no extra text) with this exact structure:

{
  "executive_summary": [
    "First key insight bullet",
    "Second key insight bullet",
    "Third key insight bullet",
    "Fourth key insight bullet",
    "Fifth key insight bullet"
  ],
  "top_friction_points": [
    {
      "name": "Friction Point Name",
      "evidence_pct": 47.5,
      "evidence_count": 23,
      "root_cause": "Why this is happening",
      "action": "Specific recommended action",
      "confidence": "HIGH"
    }
  ],
  "metrics": {
    "total_calls": 49,
    "objection_rate_pct": 64.3,
    "avg_call_duration_sec": 78,
    "calls_with_sentiment_flagged": 23
  },
  "sentiment_flags": [
    {
      "sentiment_type": "frustrated",
      "count": 34,
      "pct": 30.1,
      "sample_quote": "Cannot modify terms"
    }
  ]
}

CONSTRAINTS:
✓ Every friction point has: evidence % (from data), root cause, and specific action
✓ High-confidence findings only
✓ Sentiment breakdown realistic (must sum to ~100%)
✓ No generic advice
✓ RESPOND WITH VALID JSON ONLY - no preamble or explanation"""


class VocEngine:
    """Groq LLM wrapper for VOC analysis"""

    def __init__(self, api_key: str):
        """Initialize with API key"""
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.3-70b-versatile"

    def analyze(
        self,
        call_data: str,
        product_name: str = "Lending Product",
        date_range: str = "Today",
        call_count: int = 0
    ) -> Optional[VocResult]:
        """
        Run VOC analysis on call data

        Args:
            call_data: Formatted call data string
            product_name: Name of product being analyzed
            date_range: Date range for analysis context
            call_count: Total number of calls

        Returns:
            VocResult with structured insights or None if failed
        """
        try:
            # Build user prompt
            user_prompt = f"""Analyze this customer call data for {product_name} ({date_range}).

CONTEXT:
- Product: {product_name}
- Date Range: {date_range}
- Total Calls: {call_count}
- Analysis Focus: Identify friction points, customer behavior patterns, and sentiment

CALL DATA:
{call_data}

Extract high-confidence insights about:
1. Top 5 friction points (with % evidence from data)
2. Customer objection patterns
3. Sentiment distribution
4. Recommended actions

Respond ONLY with valid JSON matching the specified schema."""

            print("🔄 Calling Groq API for VOC analysis...")

            # Call Groq API
            message = self.client.chat.completions.create(
                model=self.model,
                max_tokens=4096,
                messages=[
                    {"role": "system", "content": ANALYSIS_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ]
            )

            response_text = message.choices[0].message.content

            # Strip markdown code fences (Groq sometimes wraps JSON in ```json ... ```)
            response_text = response_text.strip()
            if response_text.startswith('```'):
                response_text = response_text.split('```')[1]
                if response_text.startswith('json'):
                    response_text = response_text[4:]
                response_text = response_text.rstrip('```').strip()

            # Parse JSON response
            try:
                data = json.loads(response_text)
            except json.JSONDecodeError:
                print("⚠️  Groq response was not valid JSON, attempting fallback extraction...")
                # Try to extract JSON from response
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    data = json.loads(json_match.group())
                else:
                    print("❌ Could not parse JSON from response")
                    return None

            # Construct VocResult
            metrics = data.get("metrics", {})

            # Ensure total_calls matches the actual data
            if call_count > 0:
                metrics["total_calls"] = call_count

            result = VocResult(
                executive_summary=data.get("executive_summary", []),
                top_friction_points=data.get("top_friction_points", []),
                metrics=metrics,
                sentiment_flags=data.get("sentiment_flags", []),
                raw_analysis=response_text
            )

            print(f"✅ VOC analysis complete (analyzing {call_count} calls)")
            return result

        except Exception as e:
            print(f"❌ VOC analysis failed: {e}")
            return None

    def format_for_debugging(self, result: VocResult) -> str:
        """Format result for debugging/logging"""
        lines = [
            "VOC ANALYSIS RESULT",
            "==================",
            "",
            "EXECUTIVE SUMMARY:",
            "-" * 40,
        ]

        for bullet in result.executive_summary:
            lines.append(f"• {bullet}")

        lines.extend([
            "",
            "TOP FRICTION POINTS:",
            "-" * 40,
        ])

        for fp in result.top_friction_points:
            lines.append(f"• {fp.get('name')} ({fp.get('evidence_pct', 0):.1f}%)")
            lines.append(f"  Root Cause: {fp.get('root_cause')}")
            lines.append(f"  Action: {fp.get('action')}")

        lines.extend([
            "",
            "METRICS:",
            "-" * 40,
            f"Total Calls: {result.metrics.get('total_calls')}",
            f"Objection Rate: {result.metrics.get('objection_rate_pct', 0):.1f}%",
            f"Avg Duration: {result.metrics.get('avg_call_duration_sec')}s",
        ])

        lines.extend([
            "",
            "SENTIMENT FLAGS:",
            "-" * 40,
        ])

        for flag in result.sentiment_flags:
            lines.append(f"• {flag.get('sentiment_type')}: {flag.get('count')} calls ({flag.get('pct', 0):.1f}%)")
            if flag.get('sample_quote'):
                lines.append(f"  Quote: \"{flag['sample_quote']}\"")

        return "\n".join(lines)


if __name__ == "__main__":
    from config import load_config

    try:
        cfg = load_config()
        engine = VocEngine(cfg.groq_api_key)
        print("✅ VOC Engine initialized with Groq API")
    except Exception as e:
        print(f"❌ Error: {e}")
