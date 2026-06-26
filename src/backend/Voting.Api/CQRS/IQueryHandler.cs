using Voting.Api.Abstraction;
using MediatR;

namespace Voting.Api.CQRS;

public interface IQueryHandler<TQuery, TResponse> : IRequestHandler<TQuery, Result<TResponse>>
    where TQuery : IQuery<TResponse>
{ }