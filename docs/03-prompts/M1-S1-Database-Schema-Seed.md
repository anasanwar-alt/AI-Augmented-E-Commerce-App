# Prompt — M1-S1: Database Schema & Seed Data

**Model tier:** 1 (Gemini 3.5 Flash — **Low first**, escalate to Medium only if Low fails verification). Per `docs/02-planning/ModelStrategy.md`.
**Context to attach:** `docs/04-context/M1-S1-Database-Schema-Seed.md`.
**Every command and code snippet below has been dry-run end-to-end on this machine** — packages installed, migration generated, applied against a real SQL Server LocalDB instance, and the seeded rows independently queried back out. Follow it exactly; two of the steps below exist specifically to avoid mistakes that were caught during that dry run (flagged inline).

---

## Task

Add the database schema and seed data for `User`/`Role` to the existing backend solution (from `M1-S0`). Follow these steps exactly, in order, from the repository root.

### 1. Install packages

```
dotnet add backend/src/ECommerce.Application package Microsoft.EntityFrameworkCore
dotnet add backend/src/ECommerce.Infrastructure package Microsoft.EntityFrameworkCore.SqlServer
dotnet add backend/src/ECommerce.Infrastructure package Microsoft.EntityFrameworkCore.Design
dotnet add backend/src/ECommerce.Api package Microsoft.EntityFrameworkCore.Design
```

**Do not skip the last line.** `Microsoft.EntityFrameworkCore.Design` is needed on `ECommerce.Api` too, because it's the EF Core CLI's "startup project" — without it, `dotnet ef migrations add` fails with `Your startup project 'ECommerce.Api' doesn't reference Microsoft.EntityFrameworkCore.Design.`

If `dotnet ef` isn't recognized as a command, install the tool first: `dotnet tool install --global dotnet-ef`.

### 2. Create the Domain entities

`backend/src/ECommerce.Domain/Entities/Role.cs`:
```csharp
namespace ECommerce.Domain.Entities;

public class Role
{
    public Guid Id { get; set; }
    public string Name { get; set; } = string.Empty;

    public ICollection<User> Users { get; set; } = new List<User>();
}
```

`backend/src/ECommerce.Domain/Entities/User.cs`:
```csharp
namespace ECommerce.Domain.Entities;

public class User
{
    public Guid Id { get; set; }
    public string Email { get; set; } = string.Empty;
    public string PasswordHash { get; set; } = string.Empty;
    public string FirstName { get; set; } = string.Empty;
    public string LastName { get; set; } = string.Empty;

    public Guid RoleId { get; set; }
    public Role Role { get; set; } = null!;
}
```

### 3. Create the Application interface

`backend/src/ECommerce.Application/Common/Interfaces/IApplicationDbContext.cs`:
```csharp
using ECommerce.Domain.Entities;
using Microsoft.EntityFrameworkCore;

namespace ECommerce.Application.Common.Interfaces;

public interface IApplicationDbContext
{
    DbSet<User> Users { get; }
    DbSet<Role> Roles { get; }

    Task<int> SaveChangesAsync(CancellationToken cancellationToken = default);
}
```

### 4. Create the seed ID constants

`backend/src/ECommerce.Infrastructure/Persistence/Seed/SeedIds.cs`:
```csharp
namespace ECommerce.Infrastructure.Persistence.Seed;

internal static class SeedIds
{
    public static readonly Guid CustomerRoleId = Guid.Parse("11111111-1111-1111-1111-111111111111");
    public static readonly Guid AdministratorRoleId = Guid.Parse("22222222-2222-2222-2222-222222222222");
    public static readonly Guid DefaultAdminUserId = Guid.Parse("33333333-3333-3333-3333-333333333333");
}
```

### 5. Create the EF Core entity configurations (with seed data)

`backend/src/ECommerce.Infrastructure/Persistence/Configurations/RoleConfiguration.cs`:
```csharp
using ECommerce.Domain.Entities;
using ECommerce.Infrastructure.Persistence.Seed;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace ECommerce.Infrastructure.Persistence.Configurations;

public class RoleConfiguration : IEntityTypeConfiguration<Role>
{
    public void Configure(EntityTypeBuilder<Role> builder)
    {
        builder.HasKey(r => r.Id);
        builder.Property(r => r.Name).IsRequired().HasMaxLength(50);
        builder.HasIndex(r => r.Name).IsUnique();

        builder.HasData(
            new { Id = SeedIds.CustomerRoleId, Name = "Customer" },
            new { Id = SeedIds.AdministratorRoleId, Name = "Administrator" }
        );
    }
}
```

`backend/src/ECommerce.Infrastructure/Persistence/Configurations/UserConfiguration.cs`:
```csharp
using ECommerce.Domain.Entities;
using ECommerce.Infrastructure.Persistence.Seed;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace ECommerce.Infrastructure.Persistence.Configurations;

public class UserConfiguration : IEntityTypeConfiguration<User>
{
    // Default seeded admin credentials, for local/dev use only.
    // Email: admin@ecommerce.local  Password: Admin@12345
    //
    // IMPORTANT: this hash MUST stay a hardcoded literal, not computed at
    // configuration time via `new PasswordHasher<User>().HashPassword(...)`.
    // PasswordHasher salts every call, so a computed value differs on every
    // model build and EF Core throws PendingModelChangesWarning as an error
    // when applying migrations ("the model changes each time it is built").
    // This literal was generated once via PasswordHasher<User> and frozen.
    private const string DefaultAdminPasswordHash =
        "AQAAAAIAAYagAAAAEAOUB7IByF//P3fmx/TF6Buh9CHs9NJ3cehPuON/WcSrcSYu80dDONtBXogJQ+96fQ==";

    public void Configure(EntityTypeBuilder<User> builder)
    {
        builder.HasKey(u => u.Id);
        builder.Property(u => u.Email).IsRequired().HasMaxLength(256);
        builder.HasIndex(u => u.Email).IsUnique();
        builder.Property(u => u.PasswordHash).IsRequired();
        builder.Property(u => u.FirstName).IsRequired().HasMaxLength(100);
        builder.Property(u => u.LastName).IsRequired().HasMaxLength(100);

        builder.HasOne(u => u.Role)
            .WithMany(r => r.Users)
            .HasForeignKey(u => u.RoleId)
            .OnDelete(DeleteBehavior.Restrict);

        builder.HasData(new User
        {
            Id = SeedIds.DefaultAdminUserId,
            Email = "admin@ecommerce.local",
            PasswordHash = DefaultAdminPasswordHash,
            FirstName = "System",
            LastName = "Administrator",
            RoleId = SeedIds.AdministratorRoleId,
        });
    }
}
```

**Do not write your own password hash for the seed and do not call `PasswordHasher` inline.** Use the exact literal above — see the "IMPORTANT" comment for why.

### 6. Create the DbContext

`backend/src/ECommerce.Infrastructure/Persistence/ApplicationDbContext.cs`:
```csharp
using System.Reflection;
using ECommerce.Application.Common.Interfaces;
using ECommerce.Domain.Entities;
using Microsoft.EntityFrameworkCore;

namespace ECommerce.Infrastructure.Persistence;

public class ApplicationDbContext : DbContext, IApplicationDbContext
{
    public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options) : base(options)
    {
    }

    public DbSet<User> Users => Set<User>();
    public DbSet<Role> Roles => Set<Role>();

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.ApplyConfigurationsFromAssembly(Assembly.GetExecutingAssembly());
        base.OnModelCreating(modelBuilder);
    }
}
```

### 7. Add the connection string

In `backend/src/ECommerce.Api/appsettings.json`, add a `ConnectionStrings` section as the first property in the root object:
```json
"ConnectionStrings": {
  "DefaultConnection": "Server=(localdb)\\mssqllocaldb;Database=ECommerceDb;Trusted_Connection=True;MultipleActiveResultSets=true"
},
```

### 8. Wire up dependency injection

In `backend/src/ECommerce.Api/Program.cs`, add these `using` statements at the top:
```csharp
using ECommerce.Application.Common.Interfaces;
using ECommerce.Infrastructure.Persistence;
using Microsoft.EntityFrameworkCore;
```

And add these two lines after `builder.Services.AddSwaggerGen();`:
```csharp
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlServer(builder.Configuration.GetConnectionString("DefaultConnection")));
builder.Services.AddScoped<IApplicationDbContext>(provider => provider.GetRequiredService<ApplicationDbContext>());
```

### 9. Generate and apply the migration

```
dotnet ef migrations add InitialCreate --project backend/src/ECommerce.Infrastructure --startup-project backend/src/ECommerce.Api --output-dir Persistence/Migrations
dotnet ef database update --project backend/src/ECommerce.Infrastructure --startup-project backend/src/ECommerce.Api
```

### 10. Verify

1. `dotnet build` from `backend/` — must succeed with **0 Warnings** and **0 Errors**.
2. Open the generated migration file (`backend/src/ECommerce.Infrastructure/Persistence/Migrations/*_InitialCreate.cs`) and confirm its `Up()` method contains exactly two `InsertData` calls: one inserting two rows into `Roles` (`Customer`, `Administrator`), one inserting one row into `Users` (the admin).
3. Confirm `dotnet ef database update` completed with `Done.` and no errors.

If any step fails, fix it before reporting this stage as done — do not report success on a failing build, a failed migration, or a failed database update.

## Boundaries — do not do any of the following in this stage
- Do not implement `AuthService`, registration, or login logic.
- Do not add JWT configuration, middleware, or packages.
- Do not add any entity, table, or role beyond `User`/`Role` and the two seeded roles.
- Do not compute the seeded password hash at runtime — use the literal given in step 5.

These belong to later stages (`US-1a` onward).

## Definition of done
- `User` and `Role` entities exist in `Domain`, exactly as specified.
- `IApplicationDbContext` exists in `Application`; `ApplicationDbContext` in `Infrastructure` implements it.
- A migration exists that creates `Users` and `Roles` tables with the correct columns, FK, and unique indexes on `Role.Name` and `User.Email`.
- That migration's seed data inserts exactly two roles and one admin user, matching the literal values given above.
- The connection string is read from configuration (`appsettings.json`), not hardcoded in `Program.cs` or the `DbContext`.
- `dotnet build` succeeds with zero warnings/errors, and `dotnet ef database update` completes successfully against local SQL Server.
