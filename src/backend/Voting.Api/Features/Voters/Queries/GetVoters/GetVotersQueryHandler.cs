using Microsoft.EntityFrameworkCore;
using Voting.Api.Abstraction;
using Voting.Api.CQRS;
using Voting.Api.Data;

namespace Voting.Api.Features.Voters.Queries.GetVoters;

internal sealed class GetVotersQueryHandler(
VotingDbContext dbContext)
: IQueryHandler<GetVotersQuery, GetVotersResponse>
{
    private readonly VotingDbContext _dbContext = dbContext
        ?? throw new ArgumentNullException(nameof(dbContext));

    public async Task<Result<GetVotersResponse>> Handle(
        GetVotersQuery request,
        CancellationToken cancellationToken)
    {
        var voters = await _dbContext.Voters
            .AsNoTracking()
            .ToArrayAsync(cancellationToken);

        var response = new GetVotersResponse(voters);

        return Result.Success(response);
    }
}
