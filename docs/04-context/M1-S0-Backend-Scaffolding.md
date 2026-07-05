# Context — M1-S0: Backend Solution Scaffolding

## Read first (if the agent has repo access)
- `docs/06-architecture-decisions/ADR-001-Clean-Architecture.md` — why Clean Architecture, and the exact dependency direction.
- `docs/02-planning/TechStack.md` — locked versions/naming (Backend section).
- `docs/02-planning/Milestone1.md` — the `M1-S0` row and its acceptance criteria.

## Quick-reference summary (in case the above aren't loaded automatically)

**Architecture (ADR-001):** four projects, dependencies flow strictly inward:
`Api` → (`Application` + `Infrastructure`) → `Application` → `Domain`. `Domain` has zero project references.

**Tech stack (TechStack.md):**
- Runtime: .NET 10
- Solution file: `backend/ECommerce.sln`
- Projects: `ECommerce.Domain`, `ECommerce.Application`, `ECommerce.Infrastructure`, `ECommerce.Api`
- API docs: Swashbuckle (interactive Swagger UI) — **not** the built-in `Microsoft.AspNetCore.OpenApi` that the `webapi` template wires up by default. The default must be replaced.

**Acceptance criteria (Milestone1.md, stage `M1-S0`):**
1. Solution contains exactly the four projects named above, referencing each other per the dependency direction above (`Domain` has zero project references).
2. Solution builds with zero errors/warnings on a clean checkout.

**Out of scope for this stage — do not add:** Entity Framework Core or any database/ORM package, business logic, authentication/JWT/identity packages, or any controller beyond what the template generates. Those belong to later stages (`M1-S1` onward).

## Why this context bundle looks the way it does
This is a Tier 1 (fast/cheap model) stage per `docs/02-planning/ModelStrategy.md` — pure scaffolding, no business logic. The accompanying prompt gives an exact, pre-verified command sequence rather than a description of the desired end state, specifically to remove room for the model to improvise a different (but equally "reasonable") project layout.
