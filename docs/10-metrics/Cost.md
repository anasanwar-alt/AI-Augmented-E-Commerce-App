# Cost & Token Usage

Running log of what it actually costs (in tokens/dollars) to build this application with AI assistance — part of the showcase, not just internal bookkeeping. Entries are added at natural checkpoints (end of a planning phase, end of a milestone) rather than continuously.

## Methodology

**Claude (planning/docs work):** computed directly from the local Claude Code session transcript (`~/.claude/projects/<project>/<session-id>.jsonl`) using `docs/10-metrics/scripts/token_usage.py`. The script sums `usage.input_tokens`, `usage.output_tokens`, and the cache read/write breakdown across every assistant turn in the transcript, then estimates cost from a pricing table in the script. It never uploads the transcript anywhere — everything runs locally.

**Pricing model** (per 1M tokens, USD): a model has a base input price and output price. Cache writes cost a multiple of the input price (1.25× for a 5-minute TTL entry, 2× for a 1-hour TTL entry); cache reads cost 0.1× the input price. Anthropic sometimes offers time-bound introductory pricing below the standard rate — check current pricing before reusing a stale multiplier past its stated expiry.

**Antigravity (code-generation stages):** not yet resolved — see Known Gap below.

## Log

| Date | Phase | Model | Turns | Input | Cache Read | Cache Write | Output | Est. Cost (USD) |
|---|---|---|---|---|---|---|---|---|
| 2026-07-05 | Milestone 1 planning (requirements, ADRs, tech stack, roadmap, model strategy) | Claude Sonnet 5 | 107 | 214 | 11,585,197 | 1,148,434 (1h TTL) | 231,381 | **~$9.23** (intro pricing: input $2.00/output $10.00 per MTok, in effect through 2026-08-31) — ~$13.84 at standard post-intro pricing ($3.00/$15.00), same token counts |

To reproduce or extend this: `python docs/10-metrics/scripts/token_usage.py <path-to-session.jsonl>`.

## Known Gap: Antigravity Cost Tracking

Not yet solved. Antigravity (used for the actual code-generation stages, per `docs/02-planning/ModelStrategy.md`) doesn't have a confirmed equivalent to the Claude Code JSONL transcript this script relies on. Before `M1-S0` produces real cost data, figure out:
- Whether Antigravity surfaces per-request token counts or cost anywhere in its UI.
- If not, whether it's feasible to log estimated tokens manually per stage (model tier + rough input/output size) as a fallback.

Revisit this the first time a stage actually runs.
