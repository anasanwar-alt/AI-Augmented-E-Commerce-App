# Milestone 1: Solution Initialization & Secure Authentication

This document defines the ordered stages for Milestone 1, the workflow used to run each stage through the coding agent safely, and the acceptance criteria for the milestone as a whole.

## Objective
Establish the technical foundation of both backend and frontend applications, stand up the database schema, and implement registration/login with JWT-based, role-protected access — per `docs/01-requirements/UserStories.md` (Authentication & Registration epic) and ADR-001/ADR-002.

## Stage Workflow (the fail-safe mechanism)

Each stage below is built independently, in order, following this loop:

1. **Branch:** Create `stage/<stage-id>` off `main`.
2. **Prompt:** Draft the stage's prompt and supporting context together (see below), save them to `docs/03-prompts/<stage-id>-<slug>.md` and `docs/04-context/<stage-id>-<slug>.md` *before* running the agent.
3. **Run:** Feed the prompt + context to the coding agent on that branch.
4. **Verify:** Check the result against the stage's acceptance criteria — build/compile, run it, check behavior matches. Never merge on faith.
5. **Record:** Write the outcome to `docs/05-agent-sessions/<stage-id>-<slug>.md` — pass/fail, any deviations from the prompt, number of retries, anything worth noting for the showcase.
6. **Merge or discard:**
   - **Verified:** merge `stage/<stage-id>` into `main`, mark the story `Done` in `UserStories.md`.
   - **Failed:** fix manually and re-verify, or delete the branch and retry the prompt. **Nothing reaches `main` unverified** — this is what replaces "delete everything and start over."

All three of `docs/03-prompts`, `docs/04-context`, and `docs/05-agent-sessions` share the same `<stage-id>-<slug>.md` filename per stage, so the three files for a given stage are trivial to find side by side.

## Stages

| Stage ID | Deliverable | Layer | Depends On | Status |
|---|---|---|---|---|
| `M1-S0` | Backend solution scaffolding: `Domain`, `Application`, `Infrastructure`, `Api` projects per ADR-001 | Backend (infra) | — | Done |
| `M1-S1` | Database schema & seed data: EF Core + SQL Server, `Users`/`Roles` migrations, seed `Customer`/`Administrator` roles and a default admin user | Backend (infra) | `M1-S0` | Not Started |
| `M1-S2` | Frontend app scaffolding: Angular app with Core/Shared/Feature folder structure | Frontend (infra) | — | Not Started |
| `US-1a` | Registration API endpoint | Backend | `M1-S1` | Not Started |
| `US-2a` | Login API endpoint (JWT issuance) | Backend | `M1-S1` | Not Started |
| `US-3a` | Backend route & resource protection (role-based `[Authorize]`) | Backend | `US-2a` | Not Started |
| `US-1b` | Registration UI | Frontend | `M1-S2`, `US-1a` | Not Started |
| `US-2b` | Login UI (JWT storage per ADR-002) | Frontend | `M1-S2`, `US-2a` | Not Started |
| `US-3b` | Frontend route guards (`authGuard`, `adminGuard`) | Frontend | `US-2b`, `US-3a` | Not Started |

Story-driven stages (`US-*`) carry their acceptance criteria in `UserStories.md`; infra stages (`M1-S*`) are scaffolding steps with no independent user-facing behavior, so their acceptance criteria live only here.

### `M1-S0` Acceptance Criteria
1. Solution contains exactly the four projects named above, referencing each other per ADR-001's dependency direction (`Domain` has zero project references).
2. Solution builds with zero errors/warnings on a clean checkout.

### `M1-S1` Acceptance Criteria
1. EF Core migrations create `Users` and `Roles` tables (plus any join table) reflecting the fields used in `US-1a`/`US-2a`.
2. Running migrations against a clean database seeds exactly two roles (`Customer`, `Administrator`) and one default Administrator user.
3. Connection string is read from configuration, not hardcoded.

### `M1-S2` Acceptance Criteria
1. Angular app builds and serves with zero errors.
2. Folder structure has `Core` (singletons: auth service, interceptors), `Shared` (reusable UI), and `Features` (route-level feature modules) directories, ready for `US-1b`/`US-2b`/`US-3b` to slot into.

## Milestone Acceptance Criteria
- All 9 stages above are `Done` and merged to `main`.
- Backend and frontend both compile/build with zero errors.
- All API endpoints from `US-1a`/`US-2a`/`US-3a` are testable via Swagger and behave per their acceptance criteria.
- Frontend guards from `US-3b` correctly block unauthorized navigation, verified manually in the browser.
- Every stage has a corresponding prompt, context, and session record committed under `docs/03-prompts`, `docs/04-context`, and `docs/05-agent-sessions`.
