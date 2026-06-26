using Microsoft.EntityFrameworkCore;
using Voting.Api.Data;
using Voting.Api.Features.Candidates.Queries.GetCandidates;

namespace Voting.Tests.Features.Candidates;

[TestFixture]
internal class GetCandidatesQueryHandlerTests
{
    private VotingDbContext _dbContext = null!;

    private GetCandidatesQueryHandler _handler = null!;

    [SetUp]
    public async Task SetUp()
    {
        _dbContext = new VotingDbContext(
            new DbContextOptionsBuilder<VotingDbContext>()
                .UseInMemoryDatabase(Guid.NewGuid().ToString())
                .Options);

        await CandidatesDatabaseData.InitializeData(_dbContext);

        _handler = new GetCandidatesQueryHandler(_dbContext);
    }

    [Test]
    public async Task Handle_Should_Return_All_Candidates()
    {
        // Arrange
        var expectedCount = await _dbContext.Candidates.CountAsync();

        var query = new GetCandidatesQuery();

        // Act
        var result = await _handler.Handle(
            query,
            CancellationToken.None);

        // Assert
        ResultChecker.CheckSuccessResult(result);

        result.Value.Candidates.Should().HaveCount(expectedCount);
    }
}