using Voting.Api.Data;
using Voting.Api.Domain;

namespace Voting.Tests.Features.Voters;
internal static class VotersDatabaseData
{
    internal static async Task InitializeData(VotingDbContext dbContext)
    {
        Voter[] voters =
        [
            new("Christian Castle"),
            new("Luna Conflux", true),
        ];

        dbContext.Voters.AddRange(voters);

        Candidate[] candidates =
        [
            new("Drakon Fortress"),
            new("Josephine Tower", 2),
        ];

        dbContext.Candidates.AddRange(candidates);

        await dbContext.SaveChangesAsync();
    }
}
