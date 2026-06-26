using Voting.Api.Domain;

namespace Voting.Api.Features.Candidates.Queries.GetCandidates;

public sealed record GetCandidatesResponse(
    Candidate[] Candidates);
