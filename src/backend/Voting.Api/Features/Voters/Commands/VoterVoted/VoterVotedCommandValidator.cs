using FluentValidation;

namespace Voting.Api.Features.Voters.Commands.VoterVoted;
internal sealed class VoterVotedCommandValidator
    : AbstractValidator<VoterVotedCommand>
{
    public VoterVotedCommandValidator()
    {
        RuleFor(c => c.CandidateId)
            .NotEmpty();

        RuleFor(c => c.VoterId)
            .NotEmpty();
    }
}
