"""
Aggregates Claude Code token usage from a session's .jsonl transcript and
estimates cost. Only reads the transcript locally — never uploads it anywhere.

Usage:
    python token_usage.py <path-to-session.jsonl>

Find the transcript path under:
    C:\\Users\\<you>\\.claude\\projects\\<project-dir>\\<session-id>.jsonl
"""

import json
import sys
from collections import defaultdict
from typing import Optional

# Per-model pricing, USD per 1M tokens. Cache write/read costs are expressed
# as multipliers of that model's input price (standard across Claude models).
# NOTE: introductory prices are time-bound — check current pricing before
# reusing this after the noted expiry, or for a model not listed here.
PRICING = {
    "claude-sonnet-5": {
        "input_per_mtok": 2.00,   # intro price through 2026-08-31; $3.00 standard after
        "output_per_mtok": 10.00,  # intro price through 2026-08-31; $15.00 standard after
        "cache_write_5m_multiplier": 1.25,
        "cache_write_1h_multiplier": 2.0,
        "cache_read_multiplier": 0.1,
    },
}


def aggregate(path: str) -> dict:
    totals = defaultdict(lambda: {
        "turns": 0,
        "input_tokens": 0,
        "cache_read_input_tokens": 0,
        "cache_creation_5m": 0,
        "cache_creation_1h": 0,
        "output_tokens": 0,
    })

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if obj.get("type") != "assistant":
                continue
            msg = obj.get("message") or {}
            usage = msg.get("usage")
            if not usage:
                continue
            model = msg.get("model", "unknown")
            t = totals[model]
            t["turns"] += 1
            t["input_tokens"] += usage.get("input_tokens", 0) or 0
            t["cache_read_input_tokens"] += usage.get("cache_read_input_tokens", 0) or 0
            cc = usage.get("cache_creation") or {}
            t["cache_creation_5m"] += cc.get("ephemeral_5m_input_tokens", 0) or 0
            t["cache_creation_1h"] += cc.get("ephemeral_1h_input_tokens", 0) or 0
            t["output_tokens"] += usage.get("output_tokens", 0) or 0

    return totals


def estimate_cost(model: str, t: dict) -> Optional[float]:
    price = PRICING.get(model)
    if not price:
        return None
    cost = 0.0
    cost += t["input_tokens"] / 1_000_000 * price["input_per_mtok"]
    cost += t["output_tokens"] / 1_000_000 * price["output_per_mtok"]
    cost += (t["cache_creation_5m"] / 1_000_000
             * price["input_per_mtok"] * price["cache_write_5m_multiplier"])
    cost += (t["cache_creation_1h"] / 1_000_000
             * price["input_per_mtok"] * price["cache_write_1h_multiplier"])
    cost += (t["cache_read_input_tokens"] / 1_000_000
             * price["input_per_mtok"] * price["cache_read_multiplier"])
    return cost


def main() -> None:
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)

    totals = aggregate(sys.argv[1])
    for model, t in totals.items():
        print(f"=== Model: {model} ===")
        for k, v in t.items():
            print(f"{k}: {v}")
        cost = estimate_cost(model, t)
        if cost is not None:
            print(f"estimated_cost_usd: {cost:.2f}")
        else:
            print("estimated_cost_usd: (no pricing entry for this model — add one to PRICING)")
        print()


if __name__ == "__main__":
    main()
