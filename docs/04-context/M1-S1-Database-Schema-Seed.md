# Context — M1-S1: Database Schema & Seed Data

## Read first (if the agent has repo access)
- `docs/06-architecture-decisions/ADR-001-Clean-Architecture.md` — `IApplicationDbContext` lives in Application; `ApplicationDbContext` (EF Core) lives in Infrastructure.
- `docs/02-planning/TechStack.md` — EF Core `DbSet`/`DbContext` used directly (no generic repository layer), SQL Server (LocalDB for local dev).
- `docs/02-planning/Milestone1.md` — the `M1-S1` row and its acceptance criteria.
- `docs/01-requirements/UserStories.md` — `US-1a` (registration) and `US-2a` (login) define which fields `User` needs and what a login response returns.

## Entity shape (derived from US-1a / US-2a)

**User:** `Id` (Guid), `Email`, `PasswordHash`, `FirstName`, `LastName`, `RoleId` (FK), `Role` (navigation).
**Role:** `Id` (Guid), `Name`, `Users` (navigation collection).

**One role per user, via a plain FK — no many-to-many join table.** The app only ever has two mutually exclusive roles (Customer, Administrator per `FunctionalRequirements.md`); a join table would be unused flexibility for this MVP. This is why the M1-S1 acceptance criteria says "plus any join table" — conditionally, not as a requirement.

## Two verified gotchas — the prompt already accounts for both, don't second-guess them

1. **`Microsoft.EntityFrameworkCore.Design` must be a package reference on *both* `Infrastructure` (where the `DbContext` lives) and `Api` (the EF Core "startup project" used to build the service provider).** Missing it on `Api` specifically produces: `Your startup project 'ECommerce.Api' doesn't reference Microsoft.EntityFrameworkCore.Design.` — confirmed by testing.
2. **The seeded admin's password hash must be a hardcoded string literal, never computed inline** via `new PasswordHasher<User>().HashPassword(...)` inside `OnModelCreating`/`IEntityTypeConfiguration.Configure`. `PasswordHasher` salts randomly on every call, so a computed value differs each time the model is built, and EF Core throws `PendingModelChangesWarning` as a hard error the moment you try `dotnet ef database update` ("the model for context 'ApplicationDbContext' changes each time it is built") — confirmed by testing. The prompt gives the exact literal to use; it was generated once via `PasswordHasher<User>` and frozen.

## Default seeded admin credentials
`admin@ecommerce.local` / `Admin@12345` — meets the password complexity rule from `US-1a`. This is a known, disclosed default for local/dev use, not a production credential — the app has no separate production deployment configuration yet (that's Milestone 5, per `Roadmap.md`).

## Out of scope for this stage — do not add
- `AuthService`, registration, or login logic — that's `US-1a`/`US-2a`.
- JWT configuration or middleware — that's `US-2a`/`US-3a`.
- Any additional roles, tables, or entities beyond `User`/`Role`.
