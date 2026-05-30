"""
Cost Report Utility
===================

Queries LiteLLM proxy for spend data and generates cost reports.

Usage:
    python tools/cost_report.py              # Today's costs
    python tools/cost_report.py --last 5     # Last 5 requests
    python tools/cost_report.py --session    # Current session (last 10 min)
"""

import argparse
import json
import urllib.request
from datetime import datetime, timedelta, timezone

LITELLM_URL = "http://localhost:4000"
LITELLM_KEY = "sk-local"


def get_spend_logs():
    """Fetch spend logs from LiteLLM proxy."""
    req = urllib.request.Request(
        f"{LITELLM_URL}/spend/logs",
        headers={"Authorization": f"Bearer {LITELLM_KEY}"}
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            return json.loads(response.read())
    except Exception as e:
        print(f"Error connecting to LiteLLM: {e}")
        print("Make sure LiteLLM proxy is running: cd ../litellm-proxy && docker compose up -d")
        return []


def filter_logs(logs, last_n=None, session_minutes=None, date_str=None):
    """Filter logs by various criteria."""
    if last_n:
        return logs[-last_n:]

    if session_minutes:
        cutoff = datetime.now(timezone.utc) - timedelta(minutes=session_minutes)
        cutoff_str = cutoff.strftime("%Y-%m-%dT%H:%M:%S")
        return [r for r in logs if r.get('startTime', '') >= cutoff_str]

    if date_str:
        return [r for r in logs if r.get('startTime', '').startswith(date_str)]

    # Default: today
    today = datetime.now().strftime('%Y-%m-%d')
    return [r for r in logs if r.get('startTime', '').startswith(today)]


def generate_report(logs, title="Cost Report"):
    """Generate a formatted cost report."""
    if not logs:
        print(f"=== {title} ===")
        print("No requests found.")
        return

    total_spend = sum(r.get('spend', 0) for r in logs)
    total_input = sum(r.get('prompt_tokens', 0) for r in logs)
    total_output = sum(r.get('completion_tokens', 0) for r in logs)

    print(f"=== {title} ===")
    print(f"Requests: {len(logs)}")
    print(f"Tokens:   {total_input + total_output:,} (in: {total_input:,}, out: {total_output:,})")
    print(f"Cost:     ${total_spend:.6f}")
    print()

    # By model
    by_model = {}
    for r in logs:
        m = r.get('model', 'unknown')
        if m not in by_model:
            by_model[m] = {'count': 0, 'spend': 0, 'in': 0, 'out': 0}
        by_model[m]['count'] += 1
        by_model[m]['spend'] += r.get('spend', 0)
        by_model[m]['in'] += r.get('prompt_tokens', 0)
        by_model[m]['out'] += r.get('completion_tokens', 0)

    print("By Model:")
    for m, s in sorted(by_model.items(), key=lambda x: -x[1]['spend']):
        print(f"  {m}: {s['count']} calls, {s['in']+s['out']:,} tokens, ${s['spend']:.6f}")


def main():
    parser = argparse.ArgumentParser(description="LiteLLM Cost Report")
    parser.add_argument("--last", type=int, help="Show last N requests")
    parser.add_argument("--session", action="store_true", help="Show last 10 minutes")
    parser.add_argument("--date", type=str, help="Show specific date (YYYY-MM-DD)")
    args = parser.parse_args()

    logs = get_spend_logs()
    if not logs:
        return 1

    if args.last:
        filtered = filter_logs(logs, last_n=args.last)
        title = f"Last {args.last} Requests"
    elif args.session:
        filtered = filter_logs(logs, session_minutes=10)
        title = "Current Session (last 10 min)"
    elif args.date:
        filtered = filter_logs(logs, date_str=args.date)
        title = f"Cost Report ({args.date})"
    else:
        today = datetime.now().strftime('%Y-%m-%d')
        filtered = filter_logs(logs, date_str=today)
        title = f"Cost Report ({today})"

    generate_report(filtered, title)
    return 0


if __name__ == "__main__":
    exit(main())
