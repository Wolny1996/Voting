using Voting.Api.CQRS;

namespace Voting.Api.Features.Voters.Queries.GetVoters;
public sealed record GetVotersQuery(
    ) : IQuery<GetVotersResponse>;
