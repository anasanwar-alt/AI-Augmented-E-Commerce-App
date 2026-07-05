# Prompt — M1-S0: Backend Solution Scaffolding

**Model tier:** 1 (Gemini 3.5 Flash — Low or Medium). Per `docs/02-planning/ModelStrategy.md`.
**Context to attach:** `docs/04-context/M1-S0-Backend-Scaffolding.md`.
**Every command below has been dry-run on a clean machine (.NET 10 SDK) and produces a zero-warning, zero-error build.**

---

## Task

Scaffold the backend .NET solution structure for this project. Follow these steps exactly, in order, from the repository root.

### 1. Create the solution and projects

```
cd backend
dotnet new sln -n ECommerce

dotnet new classlib -n ECommerce.Domain -o src/ECommerce.Domain
dotnet new classlib -n ECommerce.Application -o src/ECommerce.Application
dotnet new classlib -n ECommerce.Infrastructure -o src/ECommerce.Infrastructure
dotnet new webapi -n ECommerce.Api -o src/ECommerce.Api -controllers
```

### 2. Add all four projects to the solution

```
dotnet sln add src/ECommerce.Domain/ECommerce.Domain.csproj src/ECommerce.Application/ECommerce.Application.csproj src/ECommerce.Infrastructure/ECommerce.Infrastructure.csproj src/ECommerce.Api/ECommerce.Api.csproj
```

### 3. Wire up project references — exactly these four, no others

```
dotnet add src/ECommerce.Application reference src/ECommerce.Domain
dotnet add src/ECommerce.Infrastructure reference src/ECommerce.Application
dotnet add src/ECommerce.Api reference src/ECommerce.Application
dotnet add src/ECommerce.Api reference src/ECommerce.Infrastructure
```

`ECommerce.Domain` must end up with **zero** project references. Do not add a reference from `Domain` to any other project, and do not add a direct reference from `Api` to `Domain` — it's already reachable transitively through `Application`.

### 4. Replace the default OpenAPI wiring with Swashbuckle

```
dotnet add src/ECommerce.Api package Swashbuckle.AspNetCore
```

Then edit `src/ECommerce.Api/Program.cs`:
- Remove `builder.Services.AddOpenApi();` and the `app.MapOpenApi();` line inside the `if (app.Environment.IsDevelopment())` block — this project uses Swashbuckle for API docs, not the built-in `Microsoft.AspNetCore.OpenApi`.
- After `builder.Services.AddControllers();`, add:
  ```csharp
  builder.Services.AddEndpointsApiExplorer();
  builder.Services.AddSwaggerGen();
  ```
- Inside the `if (app.Environment.IsDevelopment())` block, add:
  ```csharp
  app.UseSwagger();
  app.UseSwaggerUI();
  ```
  This should be the only content in that block.

### 5. Remove template sample code

Delete these auto-generated files — none of them are part of this project:
- `src/ECommerce.Domain/Class1.cs`
- `src/ECommerce.Application/Class1.cs`
- `src/ECommerce.Infrastructure/Class1.cs`
- `src/ECommerce.Api/WeatherForecast.cs`
- `src/ECommerce.Api/Controllers/WeatherForecastController.cs`

`ECommerce.Domain`, `ECommerce.Application`, and `ECommerce.Infrastructure` should each contain only their `.csproj` file after this step. `ECommerce.Api` should contain only `Program.cs`, `appsettings.json`, `appsettings.Development.json`, `ECommerce.Api.csproj`, and the `Properties/launchSettings.json` the template generates.

### 6. Verify

Run `dotnet build` from the `backend` folder. It must succeed with **0 Warnings** and **0 Errors**. If it doesn't, fix the issue before reporting this stage as done — do not report success on a failing or warning build.

## Boundaries — do not do any of the following in this stage
- Do not add Entity Framework Core or any database/ORM package.
- Do not add any business logic, services, or interfaces beyond what the templates generate.
- Do not add authentication, JWT, or identity packages.
- Do not create any controllers beyond what step 4 leaves in place (none, after step 5's cleanup).

These belong to later stages (`M1-S1` onward).

## Definition of done
- Exactly four projects exist, named and cross-referenced exactly as specified in steps 1–3.
- Swagger UI is wired via Swashbuckle, not the built-in OpenAPI middleware.
- No files exist beyond what these steps produce (plus the standard `bin`/`obj` build output).
- `dotnet build` succeeds with zero warnings and zero errors.
