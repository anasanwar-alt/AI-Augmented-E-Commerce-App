# ADR-001: Clean Architecture Pattern for ASP.NET Core Backend

## Status
Approved

## Context
We need a maintainable, testable backend structure. Traditional n-tier architectures couple business logic to the database implementation, making unit testing harder and complicating future technology swaps (e.g., changing databases or introducing a different persistence mechanism).

## Decision
We adopt the **Clean Architecture** (Onion/Hexagonal) pattern with four projects:

1. **Domain:** Entities, enums, value objects, exceptions, domain interfaces. Zero dependencies on other projects or frameworks.
2. **Application:** Use cases, DTOs, and interface contracts (e.g., `IApplicationDbContext`). Depends only on `Domain`.
3. **Infrastructure:** EF Core, external APIs, identity, file system. Depends on `Application`.
4. **Api (Presentation):** ASP.NET Core Web API — controllers, middleware, DI wiring. Depends on `Application` and `Infrastructure`.

Dependencies flow strictly inward (`Api`/`Infrastructure` → `Application` → `Domain`), so business rules never depend on frameworks or I/O concerns.

### Alternatives Considered
- **3-layer (merge Domain + Application into "Core"):** Fewer projects to maintain, but blurs the line between enterprise business rules and application-specific use cases, which tends to erode over time as a project grows past MVP scope.
- **Single-project, feature-folder style:** Lowest ceremony and fastest to scaffold, but gives up compiler-enforced boundaries — nothing stops a controller from reaching straight into EF Core, which undermines testability as the codebase grows. Rejected in favor of enforced separation of concerns, even at MVP scale.

## Consequences
- **Pros:** Business logic decoupled from frameworks, testable via unit tests without a database, and maintainable as the codebase grows past MVP scope.
- **Cons:** More initial boilerplate and more projects to navigate than a single-project layout. Accepted as a worthwhile trade-off for the testability and separation-of-concerns benefits.
