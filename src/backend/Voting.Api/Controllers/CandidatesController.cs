using MediatR;
using Microsoft.AspNetCore.Mvc;
using Voting.Api.Features.Candidates.Commands.AddCandidate;
using Voting.Api.Features.Candidates.Queries.GetCandidates;

namespace Voting.Api.Controllers;
[ApiController]
[Route("api/[controller]")]
public class CandidatesController(
    ISender sender) : ApiController(sender)
{
    [HttpGet]
    [Route("get-candidates")]
    public async Task<IActionResult> GetCandidates()
    {
        var query = new GetCandidatesQuery();

        var result = await _sender.Send(query);
        return result.IsSuccess
            ? Ok(result.Value.Candidates)
            : HandleFailure(result);
    }

    [HttpPost]
    [Route("add-candidate")]
    public async Task<IActionResult> AddCandidate(AddCandidateRequest request)
    {
        var command = new AddCandidateCommand(request.FullName);

        var result = await _sender.Send(command);
        return result.IsSuccess
            ? Ok(result.Value)
            : HandleFailure(result);
    }
}
