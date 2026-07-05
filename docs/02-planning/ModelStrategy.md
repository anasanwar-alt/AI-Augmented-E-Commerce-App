# Model Strategy

How coding-agent models (via Antigravity) are assigned to stages and sub-prompts, and when to escalate.

## Why a tiering policy
Not every part of a story needs the same reasoning depth. Boilerplate (DTOs, controller skeletons, CRUD scaffolding) doesn't benefit from a stronger model, while business logic, security-sensitive code, and cross-file integration work does. Splitting a story into sequential sub-prompts by reasoning need — and assigning each sub-prompt the cheapest tier likely to succeed — is both more realistic to the "low-tier model" premise of this project and a more honest test of it than using one model for everything.

Sub-prompts within a story are **strictly sequential, never parallel**, and stay on the same stage branch: the output of sub-prompt 1 (verified, real code) becomes part of the context handed to sub-prompt 2, so the later prompt fills in against a fixed contract instead of guessing one independently.

## Tiers

| Tier | Models | Use for |
|---|---|---|
| **1 — Default** | Gemini 3.5 Flash (Low / Medium) | Scaffolding, DTOs, controller skeletons, CRUD boilerplate, EF Core migrations, Angular Material form markup. High-volume, low-ambiguity, heavily-templated code. |
| **2 — Standard logic** | Gemini 3.1 Pro (Low), GPT-OSS 120B (Medium), Gemini 3.5 Flash (High) | Business logic with real branching: validation composition, service methods, JWT claim mapping, route guard logic, error-response wiring. |
| **3 — Escalation** | Gemini 3.1 Pro (High) | Security-sensitive or integration-critical work: auth middleware ordering, `[Authorize]` wiring, password hashing setup, anything touching multiple already-generated files that must stay mutually consistent. |
| **4 — Circuit breaker (rare)** | Claude Sonnet 4.6 (Thinking) → Claude Opus 4.6 (Thinking) | Only after a stage has failed verification twice at Tier 3. Not part of normal flow — routine use here would undercut the point of the demo. Sonnet before Opus. |

## Escalation rule
1. Run the stage/sub-prompt at its assigned tier.
2. If verification fails, retry **once** at the same tier with corrective context (what was wrong, pointing at the specific AC that failed).
3. If it fails again, escalate exactly one tier up. Do not repeat the same tier indefinitely.
4. Record every escalation in the stage's `docs/05-agent-sessions/<stage-id>-<slug>.md` file: which tier was assigned, what was actually needed, and why the lower tier fell short. This is genuinely useful data for the project showcase.

## Milestone 1 stage-to-tier mapping
| Stage | Sub-prompt | Tier |
|---|---|---|
| `M1-S0` Backend scaffolding | — | 1 |
| `M1-S1` Database schema & seed | — | 1 |
| `M1-S2` Frontend scaffolding | — | 1 |
| `US-1a` Registration API | 1: DTOs + controller skeleton | 1 |
| `US-1a` Registration API | 2: validation + hashing + persistence logic | 2 |
| `US-2a` Login API | 1: DTOs + controller skeleton | 1 |
| `US-2a` Login API | 2: JWT generation/signing logic | 2 |
| `US-3a` Backend route & resource protection | — (middleware + attribute wiring) | 2, escalate to 3 if auth ordering comes out wrong |
| `US-1b` Registration UI | — | 1 |
| `US-2b` Login UI | 1: form + API call | 1 |
| `US-2b` Login UI | 2: token storage wiring (`AuthService`, interceptor) | 2 |
| `US-3b` Frontend route guards | — | 2 |

This mapping is a starting assignment, not a guarantee — the escalation rule above governs what actually happens if a tier underperforms on a given stage.
