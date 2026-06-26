using Voting.Api.Abstraction;
using MediatR;

namespace Voting.Api.CQRS;

public interface ICommand : IRequest<Result>
{ }

public interface ICommand<TResponse> : IRequest<Result<TResponse>>
{ }
