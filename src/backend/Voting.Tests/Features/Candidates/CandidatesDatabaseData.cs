using Voting.Api.Data;
using Voting.Api.Domain;

namespace Voting.Tests.Features.Candidates;
internal static class CandidatesDatabaseData
{
    internal static async Task InitializeData(VotingDbContext dbContext)
    {
        Candidate[] candidates =
        [
            new("Drakon Fortress"),
            new("Josephine Tower", 2),
        ];

        dbContext.Candidates.AddRange(candidates);

        await dbContext.SaveChangesAsync();
    }
}
