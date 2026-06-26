using Voting.Api.CQRS;

namespace Voting.Api.Features.Candidates.Queries.GetCandidates;
public sealed record GetCandidatesQuery(
    ) : IQuery<GetCandidatesResponse>;
