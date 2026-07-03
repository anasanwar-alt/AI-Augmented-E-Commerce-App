# ADR-001: Clean Architecture Pattern for ASP.NET Core Backend

## Status
Approved

## Context
We need a robust, maintainable, and testable codebase structure. Traditional n-tier architectures couple business logic to database implementation, making unit testing difficult and complicating future technology transitions (e.g., swapping databases or UI frameworks).

## Decision
We adopt the **Clean Architecture** (or Onion/Hexagonal) pattern.

The solution will be organized into four layers:
1. **Domain:** Enterprise core. Contains entities, enums, values, exceptions, and interfaces representing domain concepts. Zero dependencies on external libraries or other projects.
2. **Application:** Application logic. Implements business use cases, orchestrates DTO conversion, and defines interface contracts (e.g., `IApplicationDbContext`). Depends only on `Domain`.
3. **Infrastructure:** Frameworks and drivers. Implements database access (EF Core), external APIs, identity management, and file systems. Depends on `Application`.
4. **Api (Presentation):** ASP.NET Core Web API. Serves as the HTTP entry point. Handles controllers, middleware, and dependency injection setup. Depends on `Application` and `Infrastructure`.

## Consequences
- **Pros:** Business logic is decoupled from frameworks, highly testable via unit tests, and easily maintainable.
- **Cons:** Slightly more initial boilerplate and complex folder structure compared to a simple single-project Web API.
