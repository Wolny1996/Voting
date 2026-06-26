using System.Net;
using Voting.Api.Abstraction;

namespace Voting.Api.Candidates;
public static class CandidateErros
{
    public static readonly Error NotFound = new(
        "Candidates.NotFound",
        "Candidate has not been found.",
        HttpStatusCode.NotFound);
}
