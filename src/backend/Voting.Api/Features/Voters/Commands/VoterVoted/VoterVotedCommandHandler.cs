using Microsoft.EntityFrameworkCore;
using Voting.Api.CQRS;
using Voting.Api.Abstraction;
using Voting.Api.Data;
using Voting.Api.Domain;
using Voting.Api.Voters;
using Voting.Api.Candidates;

namespace Voting.Api.Features.Voters.Commands.VoterVoted;

internal sealed class VoterVotedCommandHandler(
VotingDbContext dbContext)
: ICommandHandler<VoterVotedCommand>
{
    private readonly VotingDbContext _dbContext = dbContext
    ?? throw new ArgumentNullException(nameof(dbContext));

    public async Task<Result> Handle(
        VoterVotedCommand request,
        CancellationToken cancellationToken)
    {
        Voter? voter = await _dbContext.Voters
            .FirstOrDefaultAsync(
                x => x.Id == request.VoterId,
                cancellationToken);

        if (voter is null)
        {
            return Result.Failure(
                VoterErrors.NotFound,
                $"Incoming parameters: voter id: {request.VoterId}");
        }

        if (voter.HasVoted)
        {
            return Result.Failure(
                VoterErrors.AlreadyCastVote,
                $"Incoming parameters: voter id: {request.VoterId}");
        }

        Candidate? candidate = await _dbContext.Candidates
            .FirstOrDefaultAsync(
                x => x.Id == request.CandidateId,
                cancellationToken);

        if (candidate is null)
        {
            return Result.Failure(
                CandidateErros.NotFound,
                $"Incoming parameters: candidate id: {request.CandidateId}");
        }

        voter.Vote();
        candidate.VoteForCandidate();

        await _dbContext.SaveChangesAsync(cancellationToken);

        return Result.Success();
    }
}