using Voting.Api.CQRS;
using Voting.Api.Abstraction;
using Voting.Api.Data;
using Voting.Api.Domain;

namespace Voting.Api.Features.Voters.Commands.AddVoter;

internal sealed class AddVoterCommandHandler(
VotingDbContext dbContext)
: ICommandHandler<AddVoterCommand, int>
{
    private readonly VotingDbContext _dbContext = dbContext
    ?? throw new ArgumentNullException(nameof(dbContext));

    public async Task<Result<int>> Handle(
        AddVoterCommand request,
        CancellationToken cancellationToken)
    {
        var voter = new Voter(request.FullName);

        await _dbContext.Voters.AddAsync(
            voter,
            cancellationToken);

        await _dbContext.SaveChangesAsync(
            cancellationToken);

        return Result.Success(voter.Id);
    }

}