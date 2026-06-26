using Voting.Api.CQRS;
using Voting.Api.Abstraction;
using Voting.Api.Data;
using Microsoft.EntityFrameworkCore;

namespace Voting.Api.Features.Candidates.Queries.GetCandidates;
internal sealed class GetCandidatesQueryHandler(
VotingDbContext dbContext)
: IQueryHandler<GetCandidatesQuery, GetCandidatesResponse>
{
    private readonly VotingDbContext _dbContext = dbContext
        ?? throw new ArgumentNullException(nameof(dbContext));

    public async Task<Result<GetCandidatesResponse>> Handle(
    GetCandidatesQuery request,
        CancellationToken cancellationToken)
    {
        var candidates = await _dbContext.Candidates
            .AsNoTracking()
            .ToArrayAsync(cancellationToken);

        var response = new GetCandidatesResponse(candidates);
        return Result.Success(response);
    }
}