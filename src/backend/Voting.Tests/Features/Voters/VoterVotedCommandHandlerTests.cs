using Microsoft.EntityFrameworkCore;
using Voting.Api.Candidates;
using Voting.Api.Data;
using Voting.Api.Features.Voters.Commands.VoterVoted;
using Voting.Api.Voters;

namespace Voting.Tests.Features.Voters;

[TestFixture]
internal class VoterVotedCommandHandlerTests
{
    private VotingDbContext _dbContext = null!;

    private VoterVotedCommandHandler _handler = null!;

    [SetUp]
    public async Task SetUp()
    {
        _dbContext = new VotingDbContext(
            new DbContextOptionsBuilder<VotingDbContext>()
                .UseInMemoryDatabase(Guid.NewGuid().ToString())
                .Options);

        await VotersDatabaseData.InitializeData(_dbContext);

        _handler = new VoterVotedCommandHandler(_dbContext);
    }

    [Test]
    public async Task Handle_Should_Mark_Voter_As_Voted_And_Increment_Candidate_Votes()
    {
        // Arrange
        var voter = await _dbContext.Voters.FirstAsync();
        var candidate = await _dbContext.Candidates.FirstAsync();

        var initialHasVoted = voter.HasVoted;
        var initialVotes = candidate.NumberOfVotes;

        var command = new VoterVotedCommand(
            candidate.Id,
            voter.Id);

        // Act
        var result = await _handler.Handle(
            command,
            CancellationToken.None);

        // Assert
        ResultChecker.CheckSuccessResult(result);

        var updatedVoter = await _dbContext.Voters
            .SingleAsync(v => v.Id == voter.Id);

        updatedVoter.HasVoted.Should().BeTrue();
        updatedVoter.HasVoted.Should().NotBe(initialHasVoted);

        var updatedCandidate = await _dbContext.Candidates
            .SingleAsync(c => c.Id == candidate.Id);

        updatedCandidate.NumberOfVotes.Should().Be(
            initialVotes + 1);
    }

    [Test]
    public async Task Handle_Should_Return_NotFound_When_Voter_Does_Not_Exist()
    {
        // Arrange
        var candidate = await _dbContext.Candidates.FirstAsync();

        var command = new VoterVotedCommand(
            candidate.Id,
            0);

        // Act
        var result = await _handler.Handle(
            command,
            CancellationToken.None);

        // Assert
        ResultChecker.CheckFailureResult(
            result,
            VoterErrors.NotFound);
    }

    [Test]
    public async Task Handle_Should_Return_AlreadyCastVote_When_Voter_Has_Already_Voted()
    {
        // Arrange
        var voter = await _dbContext.Voters
            .FirstAsync(v => v.HasVoted);

        var candidate = await _dbContext.Candidates.FirstAsync();

        var command = new VoterVotedCommand(
            candidate.Id,
            voter.Id);

        // Act
        var result = await _handler.Handle(
            command,
            CancellationToken.None);

        // Assert
        ResultChecker.CheckFailureResult(
            result,
            VoterErrors.AlreadyCastVote);
    }

    [Test]
    public async Task Handle_Should_Return_NotFound_When_Candidate_Does_Not_Exist()
    {
        // Arrange
        var voter = await _dbContext.Voters.FirstAsync();

        var command = new VoterVotedCommand(
            0,
            voter.Id);

        // Act
        var result = await _handler.Handle(
            command,
            CancellationToken.None);

        // Assert
        ResultChecker.CheckFailureResult(
            result,
            CandidateErros.NotFound);
    }
}