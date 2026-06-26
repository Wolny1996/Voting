using Microsoft.EntityFrameworkCore;
using Voting.Api.Data;
using Voting.Api.Features.Voters.Commands.AddVoter;

namespace Voting.Tests.Features.Voters;

[TestFixture]
internal class AddVoterCommandHandlerTests
{
    private VotingDbContext _dbContext = null!;

    private AddVoterCommandHandler _handler = null!;

    [SetUp]
    public async Task SetUp()
    {
        _dbContext = new VotingDbContext(
            new DbContextOptionsBuilder<VotingDbContext>()
                .UseInMemoryDatabase(Guid.NewGuid().ToString())
                .Options);

        await VotersDatabaseData.InitializeData(_dbContext);

        _handler = new AddVoterCommandHandler(_dbContext);
    }

    [Test]
    public async Task Handle_Should_Add_New_Voter()
    {
        // Arrange
        var initialNumberOfVoters = await _dbContext.Voters.CountAsync();

        var command = new AddVoterCommand(
            "Shakti Dungeon"
        );

        // Act
        var result = await _handler.Handle(
            command,
            CancellationToken.None
        );

        // Assert
        ResultChecker.CheckSuccessResult(result);

        result.Value.Should().BeGreaterThan(0);

        _dbContext.Voters.Should().HaveCount(
            initialNumberOfVoters + 1
        );
    }
}