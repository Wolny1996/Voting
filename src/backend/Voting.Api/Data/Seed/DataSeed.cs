using Voting.Api.Domain;

namespace Voting.Api.Data.Seed;

public static class DataSeed
{
    public static void Seed(VotingDbContext context)
    {
        context.Candidates.AddRange(
            new Candidate("Kyrre Bastion"),
            new Candidate("Fiona Inferno"),
            new Candidate("Solmyr Tower")
        );

        context.Voters.AddRange(
            new Voter("Bron Fortress"),
            new Voter("Crag Hack Stronghold"),
            new Voter("Vidomina Necropolis"),
            new Voter("Luna Conflux")
        );

        context.SaveChanges();
    }
}