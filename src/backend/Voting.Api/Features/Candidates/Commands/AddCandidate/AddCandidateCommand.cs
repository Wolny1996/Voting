using Voting.Api.CQRS;

namespace Voting.Api.Features.Candidates.Commands.AddCandidate;
public sealed record AddCandidateCommand(
    string FullName) : ICommand<int>;
