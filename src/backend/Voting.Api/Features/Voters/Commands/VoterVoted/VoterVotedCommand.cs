using Voting.Api.CQRS;

namespace Voting.Api.Features.Voters.Commands.VoterVoted;
public sealed record VoterVotedCommand(
    int CandidateId,
    int VoterId) : ICommand;
