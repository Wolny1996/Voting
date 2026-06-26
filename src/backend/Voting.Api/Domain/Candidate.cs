using Voting.Api.Abstraction;

namespace Voting.Api.Domain;

public sealed class Candidate(
    string fullName,
    int numberOfVotes = 0) : Entity()
{
    public string FullName { get; private set; } = fullName;

    public int NumberOfVotes { get; private set; } = numberOfVotes;

    public void VoteForCandidate()
    {
        NumberOfVotes++;
    }
}