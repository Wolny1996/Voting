using FluentValidation;

namespace Voting.Api.Features.Candidates.Commands.AddCandidate;
internal sealed class AddCandidateCommandValidator
    : AbstractValidator<AddCandidateCommand>
{
    public AddCandidateCommandValidator()
    {
        RuleFor(c => c.FullName)
            .NotEmpty()
            .MaximumLength(200);
    }
}
