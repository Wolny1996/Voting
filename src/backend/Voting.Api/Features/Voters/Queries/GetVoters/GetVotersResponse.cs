using Voting.Api.Domain;

namespace Voting.Api.Features.Voters.Queries.GetVoters;

public sealed record GetVotersResponse(
    Voter[] Voters);
