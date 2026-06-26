using MediatR;
using Microsoft.AspNetCore.Mvc;
using Voting.Api.Features.Voters.Commands.AddVoter;
using Voting.Api.Features.Voters.Commands.VoterVoted;
using Voting.Api.Features.Voters.Queries.GetVoters;

namespace Voting.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class VotersController(
    ISender sender) : ApiController(sender)
{
    [HttpGet]
    [Route("get-voters")]
    public async Task<IActionResult> GetVoters()
    {
        var query = new GetVotersQuery();

        var result = await _sender.Send(query);
        return result.IsSuccess
            ? Ok(result.Value.Voters)
            : HandleFailure(result);

    }

    [HttpPost]
    [Route("add-voter")]
    public async Task<IActionResult> AddVoter(AddVoterRequest request)
    {
        var command = new AddVoterCommand(request.FullName);

        var result = await _sender.Send(command);
        return result.IsSuccess
            ? Ok(result.Value)
            : HandleFailure(result);
    }

    [HttpPut]
    [Route("voter-voted")]
    public async Task<IActionResult> VoterVoted(VoterVotedRequest request)
    {
        var command = new VoterVotedCommand(
            request.CandidateId,
            request.VoterId);

        var result = await _sender.Send(command);
        return result.IsSuccess
            ? Ok()
            : HandleFailure(result);
    }
}
