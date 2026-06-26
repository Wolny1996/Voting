using Microsoft.EntityFrameworkCore;
using Voting.Api.Domain;

namespace Voting.Api.Data;

public class VotingDbContext : DbContext
{
    public VotingDbContext(DbContextOptions<VotingDbContext> options)
        : base(options)
    { }
    public DbSet<Candidate> Candidates { get; set; }
    public DbSet<Voter> Voters { get; set; }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.ApplyConfigurationsFromAssembly(
            typeof(VotingDbContext).Assembly);

        base.OnModelCreating(modelBuilder);
    }
}