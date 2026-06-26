using Microsoft.EntityFrameworkCore;
using Voting.Api.Data;
using Voting.Api.Features.Candidates.Commands.AddCandidate;

namespace Voting.Tests.Features.Candidates;

[TestFixture]
internal class AddCandidateCommandHandlerTests
{
    private VotingDbContext _dbContext = null!;

    private AddCandidateCommandHandler _handler = null!;

    [SetUp]
    public async Task SetUp()
    {
        _dbContext = new VotingDbContext(
            new DbContextOptionsBuilder<VotingDbContext>()
                .UseInMemoryDatabase(Guid.NewGuid().ToString())
                .Options);

        await CandidatesDatabaseData.InitializeData(_dbContext);

        _handler = new AddCandidateCommandHandler(_dbContext);
    }

    [Test]
    public async Task Handle_Should_Add_New_Candidate()
    {
        // Arrange
        var initialNumberOfCandidates = await _dbContext.Candidates.CountAsync();

        var command = new AddCandidateCommand(
            "Sandro Necropolis"
        );

        // Act
        var result = await _handler.Handle(
            command,
            CancellationToken.None
        );

        // Assert
        ResultChecker.CheckSuccessResult(result);

        result.Value.Should().BeGreaterThan(0);

        _dbContext.Candidates.Should().HaveCount(
            initialNumberOfCandidates + 1
        );
    }
}