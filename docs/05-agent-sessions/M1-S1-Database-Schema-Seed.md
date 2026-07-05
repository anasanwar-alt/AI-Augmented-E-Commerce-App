# Session — M1-S1: Database Schema & Seed Data

**Stage:** `M1-S1` (Database schema & seed data)
**Model used:** Gemini 3.5 Flash (Low) — Tier 1 per `docs/02-planning/ModelStrategy.md`. Tier assignment held; no escalation needed.
**Outcome:** Passed on the first attempt — **zero manual fixes**, the first stage to pass fully clean.

## What happened
Antigravity produced `implementation_plan.md`, `task.md`, and `walkthrough.md` in a fresh chat session (not a continuation of `M1-S0`'s), and reported the full flow succeeding: build, migration generation, and `dotnet ef database update`.

## Independent verification (per the stage workflow — never merge on faith)
- File listing matches the prompt exactly: `User.cs`, `Role.cs`, `IApplicationDbContext.cs`, `SeedIds.cs`, `RoleConfiguration.cs`, `UserConfiguration.cs`, `ApplicationDbContext.cs`, plus the generated migration files.
- Every file's content checked directly against the prompt's exact snippets — byte-for-byte match, including the frozen password-hash literal (correctly *not* recomputed inline).
- `Program.cs` and `appsettings.json` wired exactly as specified; both `.csproj` files carry the right packages, including `Microsoft.EntityFrameworkCore.Design` on `Api` (the gotcha from the dry run).
- `dotnet build`: independently re-run, 0 warnings, 0 errors.
- **Database independently queried via `sqlcmd`** (not the walkthrough's word): `ECommerceDb` exists; exactly 2 roles (`Customer`, `Administrator`); exactly 1 admin user, correctly linked to the `Administrator` role, password hash 84 characters (matches the frozen literal).
- No out-of-scope code (`grep` for JWT/Authentication/Authorize/AuthService across `backend/` — nothing found).

## Why this one passed clean where M1-S0 needed a fix
`M1-S0`'s gap was a prompt omission (forgot to say "remove the now-unused package reference"). For `M1-S1`, the dry run was more thorough — I built the entire feature end-to-end in scratch first (not just the CLI commands), including actually applying the migration to a real database and querying it back out, which surfaced two real bugs *before* they ever reached the prompt (see `notes/M1-S1-Verification-Walkthrough.md` for the full story, personal/non-showcase):
1. `Microsoft.EntityFrameworkCore.Design` must be referenced by the startup project (`Api`), not just `Infrastructure`.
2. The seeded password hash must be a hardcoded literal — `PasswordHasher` salts randomly, so computing it inline makes the model "change" on every build, which EF Core treats as a hard error when applying migrations.

Both were fixed in the prompt itself, so Antigravity never had a chance to hit them.

## Notable finding: quota didn't drop with the Low switch
Weekly Gemini quota went 77% → 53% (24 points) — *slightly more* than `M1-S0`'s Medium run (23 points), despite the tier-default change to Low. Not a clean comparison (this stage was bigger: 7 new files and real DB commands vs. pure scaffolding), but it suggests **task size drives quota consumption more than the Low/Medium dial**, at least for prompts this fully-specified. 47% of the weekly Gemini pool is gone after 2 of 9 Milestone 1 stages. In response, `ModelStrategy.md`'s Tier 2 now defaults to GPT-OSS 120B (the still-untouched "Claude and GPT" pool) instead of Gemini 3.1 Pro, to spread load across both pools rather than exhausting one. Full numbers in `docs/10-metrics/Cost.md`.

## Result
Verified against `M1-S1`'s acceptance criteria (Milestone1.md) and merged to `main`.
