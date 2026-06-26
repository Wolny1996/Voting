using Voting.Api.Abstraction;
using Voting.Api.CQRS;
using Voting.Api.Data;
using Voting.Api.Domain;

namespace Voting.Api.Features.Candidates.Commands.AddCandidate;

internal sealed class AddCandidateCommandHandler(
VotingDbContext dbContext)
: ICommandHandler<AddCandidateCommand, int>
{
    private readonly VotingDbContext _dbContext = dbContext
    ?? throw new ArgumentNullException(nameof(dbContext));

    public async Task<Result<int>> Handle(
        AddCandidateCommand request,
        CancellationToken cancellationToken)
    {
        var candidate = new Candidate(request.FullName);

        await _dbContext.Candidates.AddAsync(
            candidate,
            cancellationToken);

        await _dbContext.SaveChangesAsync(
            cancellationToken);

        return Result.Success(candidate.Id);
    }

}