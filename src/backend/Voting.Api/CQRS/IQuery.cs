using Voting.Api.Abstraction;
using MediatR;

namespace Voting.Api.CQRS;

public interface IQuery<TResponse> : IRequest<Result<TResponse>>
{ }