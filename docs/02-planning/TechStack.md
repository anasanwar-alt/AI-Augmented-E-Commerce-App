# Tech Stack

Concrete, locked choices for every stage prompt to reference — no "or" between versions/libraries, so implementation stays consistent stage to stage.

## Backend
| Concern | Choice | Why |
|---|---|---|
| Runtime | **.NET 10 (LTS)** | Current long-term-support release; longest support window of the available options. |
| Architecture | Clean Architecture — `Domain` / `Application` / `Infrastructure` / `Api` | Per ADR-001. |
| Use-case pattern | **Plain application services** (e.g., `IAuthService.RegisterAsync(...)`), injected directly into controllers | Simpler, more direct call chain than a mediator/CQRS library — fewer files per feature, easier to review in a small stage. |
| Data access | **EF Core**, `DbContext`/`DbSet` used directly in services (or thin per-aggregate repository interfaces only where a service genuinely needs one) | EF Core's `DbSet` already is a repository/unit-of-work abstraction; a generic repository layer on top would be redundant at this scope. |
| Validation | **FluentValidation** | Decouples validation rules from services, independently testable, standard in ASP.NET Core apps. |
| Object mapping | **Manual mapping** (explicit mapping methods/extension methods), no AutoMapper | DTO surface is small at MVP scope; explicit mapping is easier to review correctly than configuring a mapping library. |
| API docs | **Swashbuckle (Swagger/OpenAPI)** | Already assumed in Milestone 1 acceptance criteria. |
| Testing | **xUnit** (+ `Microsoft.AspNetCore.Mvc.Testing` for integration tests) | Standard .NET testing framework. |
| Database | **SQL Server** (LocalDB for local dev) | Per existing ADR/Milestone assumptions. |

### Solution & project naming
- Solution file: `backend/ECommerce.sln`
- Projects: `ECommerce.Domain`, `ECommerce.Application`, `ECommerce.Infrastructure`, `ECommerce.Api` — root namespace matches project name.

## Frontend
| Concern | Choice | Why |
|---|---|---|
| Framework | **Angular 18** | Latest stable major at time of writing. |
| Component style | **Standalone components** (no `NgModule`s) | The current Angular-recommended default; less boilerplate per feature. |
| UI/styling | **Angular Material** | Accessible components out of the box (forms, buttons, tables, snackbars) — less hand-rolled CSS/ARIA per screen than a utility-CSS or no-library approach. |
| State/HTTP | Angular's built-in `HttpClient` + services (`BehaviorSubject`/signals for local state) | No external state library needed at this scope. |
| Testing | **Jasmine + Karma** (Angular CLI default) | Default scaffold, well-trodden path, no extra setup risk. |

### App naming
- App folder: `frontend/ecommerce-client`
- Structure: `src/app/core` (singleton services, interceptors, guards), `src/app/shared` (reusable UI), `src/app/features/<feature-name>` (route-level feature areas) — per Milestone 1 (`M1-S2`).

## Cross-cutting
- **Logging:** Built-in `ILogger<T>` (ASP.NET Core), no external logging library at this scope.
- **Error handling:** Centralized exception-handling middleware in `Api`, returning a consistent JSON error shape.
- **Containerization:** Docker Compose (API + SPA + SQL Server) — deferred until a milestone close to release; not needed for Milestone 1.
