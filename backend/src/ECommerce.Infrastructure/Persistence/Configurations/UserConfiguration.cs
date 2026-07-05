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
