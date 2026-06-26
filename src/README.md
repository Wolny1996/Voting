# Voting

> Full-stack voting application built with **ASP.NET Core (.NET 10)**, **Angular** and **PostgreSQL**, demonstrating modern backend architecture, CQRS, automated testing and Docker-based development.

---

## Overview

Voting is a sample full-stack application implementing a simple election workflow.

Current business flow:

```
Candidate
    ↓
Vote
    ↓
Results
```

The project focuses on software architecture, automated testing and developer experience rather than business complexity.

---

# Features

- Create election candidates
- Cast votes
- Display voting results
- REST API with Swagger
- Angular frontend
- PostgreSQL database
- Automatic EF Core migrations
- Automatic database seeding
- Docker Compose support
- Comprehensive automated testing

---

# Technology Stack

## Backend

- ASP.NET Core Web API (.NET 10)
- Entity Framework Core
- PostgreSQL
- MediatR (CQRS)
- FluentValidation
- Vertical Slice Architecture
- NUnit
- NetArchTest

## Frontend

- Angular
- Angular Signals
- Reactive Forms
- Angular Material

## Test Automation

- Python
- pytest
- requests
- Playwright
- pytest-playwright

---

# Architecture

```text
                Angular UI
                     │
                     ▼
          ASP.NET Core Web API
                     │
          ┌──────────┴──────────┐
          │                     │
      CQRS Pipeline      Vertical Slices
                     │
                     ▼
                PostgreSQL

          ▲
          │
Python Automation Framework
(API • UI • Business • E2E • Performance)
```

---

# Repository Structure

```
src
│
├── backend
│   ├── Voting.Api
│   └── Voting.Tests
│
├── frontend
│
├── tests
│
└── docker-compose.yml
```

## Backend

Contains the ASP.NET Core Web API implementation together with backend unit and architecture tests.

### Voting.Api

- REST API
- CQRS
- Vertical Slice Architecture
- EF Core
- Database migrations
- Seed data

### Voting.Tests

Contains:

- Unit Tests
- Architecture Tests

---

## Frontend

Angular application providing the user interface for the voting system.

---

## Tests

Python-based automation framework covering multiple testing levels.

See:

```
src/tests/README.md
```

for detailed documentation.

---

# Quick Start

## Prerequisites

Install:

- Docker Desktop

No local installation of .NET, Angular or PostgreSQL is required.

---

## Clone repository

```bash
git clone <repository-url>
cd Voting/src
```

---

## Start application

```bash
docker compose up -d postgres api ui
```

Docker Compose automatically:

- builds the backend
- builds the frontend
- starts PostgreSQL
- applies database migrations
- seeds the database
- starts the API
- starts the Angular application

---

# Application URLs

| Service | URL |
|----------|-----|
| Angular | http://localhost:4200 |
| API | http://localhost:5287 |
| Swagger | http://localhost:5287/swagger |

---

# Running Tests

## Backend Tests

Execute all backend tests.

```bash
cd src/backend
dotnet test
```

Includes:

- Unit Tests
- Architecture Tests

---

## Python Automation Tests

Execute all automated tests.

```bash
cd src/tests
pytest
```

Examples:

Run API tests

```bash
pytest -m api
```

Run UI tests

```bash
pytest -m ui
```

Run Business tests

```bash
pytest -m business
```

Run Smoke tests

```bash
pytest -m smoke
```

Run End-to-End tests

```bash
pytest -m e2e
```

Run Performance tests

```bash
pytest -m performance
```

For complete documentation see:

```
src/tests/README.md
```

---

# Backend Testing

The backend includes two independent test suites.

## Unit Tests

Verify command handlers, query handlers and business logic.

## Architecture Tests

Architecture rules are verified using NetArchTest.

Examples include:

- CQRS conventions
- project dependencies
- feature organization

---

# Test Strategy

The project applies multiple testing levels.

| Layer | Technology |
|--------|------------|
| Backend Unit Tests | NUnit |
| Architecture Tests | NetArchTest |
| Python Unit Tests | pytest |
| API Tests | requests |
| UI Tests | Playwright |
| Business Tests | pytest |
| End-to-End Tests | Playwright |
| Smoke Tests | pytest |
| Validation Tests | Playwright |
| Performance Tests | pytest |

---

# API Documentation

Swagger is available after starting the application.

```
http://localhost:5287/swagger
```

---

# Development Principles

The project demonstrates:

- CQRS
- Vertical Slice Architecture
- Separation of Concerns
- Clean API design
- Automated database migrations
- Automatic seed data
- Docker-based development
- Automated testing
- Architecture validation

---

# CI/CD

The project is prepared for continuous integration.

Typical pipeline includes:

- Build
- Backend Tests
- Architecture Tests
- Frontend Build
- Python Automation Tests
- Docker Image Build

---

# Future Improvements

Possible future enhancements:

- Authentication & Authorization
- Multiple elections
- Election management
- Real-time updates
- Kubernetes deployment
- GitHub Actions deployment pipeline
- Code coverage reporting

---

# Documentation

| Document | Description |
|----------|-------------|
| README.md | Project overview |
| src/tests/README.md | Automation framework |

---

# License

This project is licensed under the MIT License.