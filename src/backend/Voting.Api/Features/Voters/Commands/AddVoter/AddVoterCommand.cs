using Voting.Api.CQRS;

namespace Voting.Api.Features.Voters.Commands.AddVoter;
public sealed record AddVoterCommand(
    string FullName) : ICommand<int>;
