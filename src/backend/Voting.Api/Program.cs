using FluentValidation;
using MediatR;
using Microsoft.EntityFrameworkCore;
using Voting.Api.Data;
using Voting.Api.Data.Seed;
using Voting.Application.Behaviors;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDbContext<VotingDbContext>(options =>
    options.UseNpgsql(
        builder.Configuration.GetConnectionString("DefaultConnection")));

// CORS dla Angulara
builder.Services.AddCors(options =>
{
    options.AddPolicy("AngularPolicy", policy =>
    {
        policy
            .WithOrigins("http://localhost:4200")
            .AllowAnyHeader()
            .AllowAnyMethod();
    });
});

// Controllers
builder.Services.AddControllers();

// Health Checks
builder.Services.AddHealthChecks();

// OpenAPI (.NET 10)
builder.Services.AddOpenApi();

// Swagger UI
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

// MediatR
builder.Services.AddMediatR(config =>
{
    config.RegisterServicesFromAssembly(typeof(Program).Assembly);
});

// FluentValidation
builder.Services.AddScoped(
    typeof(IPipelineBehavior<,>),
    typeof(ValidationPipelineBehavior<,>)
);

builder.Services.AddValidatorsFromAssembly(typeof(Program).Assembly);

var app = builder.Build();

// DB reset + seed
using (var scope = app.Services.CreateScope())
{
    var context =
        scope.ServiceProvider.GetRequiredService<VotingDbContext>();

    context.Database.EnsureDeleted();
    context.Database.Migrate();

    DataSeed.Seed(context);
}

if (app.Environment.IsDevelopment())
{
    app.MapOpenApi();

    app.UseSwagger();
    app.UseSwaggerUI();
}

app.UseHttpsRedirection();

app.UseCors("AngularPolicy");

app.UseAuthorization();

app.MapControllers();
app.MapHealthChecks("/health");

app.Run();