using Microsoft.EntityFrameworkCore;
using Voting.Api.Data;
using Voting.Api.Features.Voters.Queries.GetVoters;

namespace Voting.Tests.Features.Voters;

[TestFixture]
internal class GetVotersQueryHandlerTests
{
    private VotingDbContext _dbContext = null!;

    private GetVotersQueryHandler _handler = null!;

    [SetUp]
    public async Task SetUp()
    {
        _dbContext = new VotingDbContext(
            new DbContextOptionsBuilder<VotingDbContext>()
                .UseInMemoryDatabase(Guid.NewGuid().ToString())
                .Options);

        await VotersDatabaseData.InitializeData(_dbContext);

        _handler = new GetVotersQueryHandler(_dbContext);
    }

    [Test]
    public async Task Handle_Should_Return_All_Voters()
    {
        // Arrange
        var expectedCount = await _dbContext.Voters.CountAsync();

        var query = new GetVotersQuery();

        // Act
        var result = await _handler.Handle(
            query,
            CancellationToken.None);

        // Assert
        ResultChecker.CheckSuccessResult(result);

        result.Value.Voters.Should().HaveCount(expectedCount);
    }
}