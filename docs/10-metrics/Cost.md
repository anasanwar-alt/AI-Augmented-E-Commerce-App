# Cost & Token Usage

Running log of what it actually costs (in tokens/dollars) to build this application with AI assistance — part of the showcase, not just internal bookkeeping. Entries are added at natural checkpoints (end of a planning phase, end of a milestone) rather than continuously.

## Methodology

**Claude (planning/docs work):** computed directly from the local Claude Code session transcript (`~/.claude/projects/<project>/<session-id>.jsonl`) using `docs/10-metrics/scripts/token_usage.py`. The script sums `usage.input_tokens`, `usage.output_tokens`, and the cache read/write breakdown across every assistant turn in the transcript, then estimates cost from a pricing table in the script. It never uploads the transcript anywhere — everything runs locally.

**Pricing model** (per 1M tokens, USD): a model has a base input price and output price. Cache writes cost a multiple of the input price (1.25× for a 5-minute TTL entry, 2× for a 1-hour TTL entry); cache reads cost 0.1× the input price. Anthropic sometimes offers time-bound introductory pricing below the standard rate — check current pricing before reusing a stale multiplier past its stated expiry.

**Antigravity (code-generation stages):** no per-request token or dollar figure is exposed. What *is* available (Settings → Models) is a **weekly quota percentage per model group** — "Gemini Models" and "Claude and GPT models" share a pooled weekly limit each, consumed proportionally to token cost. That's the only signal the Starter plan gives us, so the proxy metric is the quota-percentage delta (before → after) for each stage. It resets weekly. This isn't token- or dollar-precise, but it's honest, available data — see the Antigravity Log below.

## Claude Log (planning/docs work)

| Date | Phase | Model | Turns | Input | Cache Read | Cache Write | Output | Est. Cost (USD) |
|---|---|---|---|---|---|---|---|---|
| 2026-07-05 | Milestone 1 planning (requirements, ADRs, tech stack, roadmap, model strategy) | Claude Sonnet 5 | 107 | 214 | 11,585,197 | 1,148,434 (1h TTL) | 231,381 | **~$9.23** (intro pricing: input $2.00/output $10.00 per MTok, in effect through 2026-08-31) — ~$13.84 at standard post-intro pricing ($3.00/$15.00), same token counts |
| 2026-07-06 | `M1-S0` + `M1-S1`: prompt drafting, dry-run verification (backend scaffolding + EF Core/DB work), independent result-checking | Claude Sonnet 5 | 264 | 528 | 136,822,333 | 1,742,875 (1h TTL) | 278,263 | **~$37.11** (intro pricing) — ~$55.67 at standard pricing. Cumulative total to date: **~$46.34** (intro) / ~$69.51 (standard) |

To reproduce or extend this: `python docs/10-metrics/scripts/token_usage.py <path-to-session.jsonl>` (numbers above are deltas between snapshots — the script itself always reports the session's running cumulative total, not a delta).

## Antigravity Log (code-generation stages)

| Date | Stage | Model | Weekly quota before → after | Notes |
|---|---|---|---|---|
| 2026-07-06 | `M1-S0` (backend scaffolding) | Gemini 3.5 Flash (Medium) | ~100% → 77% (Gemini pool) | First real data point. **23 percentage points of the shared weekly Gemini quota consumed by one simple, mechanical scaffolding stage** — at that rate, roughly 4 similar stages fit in a week on the Starter plan before the pool resets. Worth pacing the remaining 8 Milestone 1 stages around this rather than assuming unlimited runway. Claude/GPT pool was untouched (100%) since this stage used a Gemini model. |
| 2026-07-06 | `M1-S1` (database schema + seed) | Gemini 3.5 Flash (Low) | 77% → 53% (Gemini pool) | **24 percentage points** — essentially the same as `M1-S0`'s Medium run, despite the switch to Low. Not a controlled comparison (`M1-S1` was a meaningfully bigger task: 7 new files, real EF Core code, migration + DB commands), but it's evidence that **task size/output volume drives quota consumption more than the Low/Medium dial does**, at least for prompts this fully-specified (little open-ended "thinking" for the dial to economize on). 47% of the weekly Gemini pool is gone after 2 of 9 Milestone 1 stages — at this rate the pool will likely run out before the milestone finishes. Claude/GPT pool still untouched (100%), which is why Tier 2 now defaults to GPT-OSS 120B — see `ModelStrategy.md`. |

**How to log a new Antigravity row:** check Settings → Models in Antigravity immediately before and after running a stage, note the percentage for whichever pool the assigned model draws from (Gemini, or Claude/GPT), and record the delta.

## Resolved: Antigravity Cost Tracking

Previously an open gap (no confirmed way to see Antigravity's usage). Resolved once `M1-S0` actually ran: there's no token/dollar granularity, but the weekly quota percentage per model group is a real, checkable number. `M1-S1` added a second data point that revised the initial read of it — see the Antigravity Log above and `ModelStrategy.md`'s Quota note for how the strategy adapted (Tier 2 now defaults to GPT-OSS 120B, on the still-idle Claude/GPT pool, rather than Gemini 3.1 Pro).
