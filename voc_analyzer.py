#!/usr/bin/env python3
"""
VOC Insight Generator - Python Implementation
Analyze customer call transcripts using the Claude API
"""

import os
import json
import argparse
import csv
from pathlib import Path
from anthropic import Anthropic

# System prompt for PM analysis
SYSTEM_PROMPT = """You are an expert Product Manager with 15+ years of experience in lending, fintech,
and AI-powered customer interactions.

Your task: Analyze customer call transcripts, summaries, or VOC data to extract
HIGH-CONFIDENCE insights about:

1. PRIMARY FRICTION POINTS (ranked by conversion impact)
2. PRODUCT GAPS (what customers want vs. what we offer)
3. CUSTOMER BEHAVIOR PATTERNS (decision-making, objections, segments)
4. ACTIONABLE RECOMMENDATIONS (with timelines and quantified impact)

ANALYSIS CONSTRAINTS:
✓ Do NOT take shortcuts — high-confidence findings ONLY
✓ Confidence scoring: Mark findings as HIGH/MEDIUM/LOW with evidence
✓ Every claim has: frequency count, percentage, direct quote, and data point
✓ Segment insights by business impact (conversion, call duration, abandonment)
✓ Quantify ALL recommendations (effort, timeline, expected impact)
✓ No generic advice ("improve user experience") — be SPECIFIC

OUTPUT STRUCTURE:
1. Executive Summary (200 words max)
2. Detailed Findings (ranked by impact)
3. Customer Behavior Patterns
4. Friction Points (prioritized)
5. Actionable Roadmap
6. Confidence Assessment"""


def load_call_data(file_path: str) -> str:
    """Load call data from file (text, CSV, or JSON)"""
    path = Path(file_path)

    if path.suffix == '.txt':
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()

    elif path.suffix == '.csv':
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            data = []
            for row in reader:
                data.append(row)
        return json.dumps(data, indent=2, ensure_ascii=False)

    elif path.suffix == '.json':
        with open(path, 'r', encoding='utf-8') as f:
            return json.dumps(json.load(f), indent=2, ensure_ascii=False)

    else:
        raise ValueError(f"Unsupported file format: {path.suffix}")


def analyze_voc(
    data: str,
    product_name: str = "Lending Product",
    segment: str = "First-time borrowers",
    goal: str = "Increase conversion rate",
    depth: str = "standard"
) -> dict:
    """
    Analyze VOC data using Claude API

    Args:
        data: Call transcripts or structured data
        product_name: Name of the product
        segment: Customer segment being analyzed
        goal: Business goal (conversion, retention, etc.)
        depth: Analysis depth (quick, standard, comprehensive)

    Returns:
        dict with analysis results
    """

    client = Anthropic()

    user_prompt = f"""
CONTEXT:
Product Name: {product_name}
Customer Segment: {segment}
Key Metric We Optimize For: {goal}

ANALYSIS FOCUS: Comprehensive (conversion blockers, objections, segmentation, messaging, product gaps)

───────────────────────────────────────────────────────────────────

CALL DATA:

{data}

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

Please provide high-confidence insights with evidence and confidence scores.
"""

    # Call Claude API with streaming
    full_response = ""

    print(f"\n🔍 Analyzing VOC data for {product_name}...")
    print(f"   Segment: {segment}")
    print(f"   Goal: {goal}")
    print("\n" + "="*70)

    with client.messages.stream(
        model="claude-opus-4-6",
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": user_prompt}
        ]
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
            full_response += text

    print("\n" + "="*70)

    return {
        "product": product_name,
        "segment": segment,
        "goal": goal,
        "analysis": full_response,
        "data_records": len(data.split("\n"))
    }


def interactive_analysis():
    """Interactive VOC analysis conversation"""
    client = Anthropic()
    conversation_history = []

    print("\n🎯 VOC Insight Generator - Interactive Mode")
    print("="*70)
    print("Type 'exit' to quit, 'help' for commands\n")

    # Get initial context
    print("Let's start with context about your data:")
    product = input("Product name: ").strip()
    segment = input("Customer segment: ").strip()
    goal = input("What metric are we optimizing? (e.g., 'conversion rate'): ").strip()

    print("\nNow paste your call data (type 'END' on a new line when done):")
    data_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        data_lines.append(line)

    data = "\n".join(data_lines)

    initial_prompt = f"""
CONTEXT:
Product: {product}
Segment: {segment}
Goal: {goal}

CALL DATA:
{data}

Please analyze this VOC data for friction points, customer behavior patterns, and actionable insights.
Provide high-confidence findings with evidence.
"""

    # First analysis
    print("\n" + "="*70)
    print("📊 Initial Analysis\n")

    with client.messages.stream(
        model="claude-opus-4-6",
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": initial_prompt}]
    ) as stream:
        first_response = ""
        for text in stream.text_stream:
            print(text, end="", flush=True)
            first_response += text

    conversation_history.append({"role": "user", "content": initial_prompt})
    conversation_history.append({"role": "assistant", "content": first_response})

    # Follow-up conversation
    print("\n" + "="*70)
    print("\n💬 Ask follow-up questions:")
    print("   - 'Create objection scripts' → Agent training scripts")
    print("   - 'Segment customers' → Behavioral segmentation")
    print("   - 'Messaging audit' → Review current copy")
    print("   - 'Action plan' → 30-day roadmap")
    print("   - 'exit' → Quit")
    print()

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("\n✅ Analysis complete. Thank you!")
            break

        if not user_input:
            continue

        conversation_history.append({"role": "user", "content": user_input})

        with client.messages.stream(
            model="claude-opus-4-6",
            max_tokens=2048,
            system=SYSTEM_PROMPT,
            messages=conversation_history
        ) as stream:
            response = ""
            print("\nAssistant: ", end="")
            for text in stream.text_stream:
                print(text, end="", flush=True)
                response += text
            print()

        conversation_history.append({"role": "assistant", "content": response})


def main():
    parser = argparse.ArgumentParser(
        description="VOC Insight Generator - Analyze customer call transcripts"
    )
    parser.add_argument("--data", type=str, help="Path to call data file (txt, csv, json)")
    parser.add_argument("--product", type=str, default="Lending Product", help="Product name")
    parser.add_argument("--segment", type=str, default="First-time borrowers", help="Customer segment")
    parser.add_argument("--goal", type=str, default="Increase conversion rate", help="Business goal")
    parser.add_argument("--depth", choices=["quick", "standard", "comprehensive"],
                       default="standard", help="Analysis depth")
    parser.add_argument("--interactive", "-i", action="store_true", help="Interactive mode")
    parser.add_argument("--output", "-o", type=str, help="Save analysis to file")

    args = parser.parse_args()

    # Check API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ Error: ANTHROPIC_API_KEY environment variable not set")
        print("   Set it with: export ANTHROPIC_API_KEY='your-key-here'")
        return

    # Interactive mode
    if args.interactive or not args.data:
        interactive_analysis()
        return

    # File mode
    try:
        data = load_call_data(args.data)
        result = analyze_voc(
            data=data,
            product_name=args.product,
            segment=args.segment,
            goal=args.goal,
            depth=args.depth
        )

        # Save to file if requested
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(result["analysis"])
            print(f"\n✅ Analysis saved to {args.output}")

    except FileNotFoundError:
        print(f"❌ Error: File not found: {args.data}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
