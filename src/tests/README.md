# Voting Test Automation Framework

## Purpose

Framework automatycznych testów dla aplikacji Voting.

Aktualny zakres biznesowy:

Candidates → Voting → Results

Moduł Voters nie jest obecnie rozwijany jako osobny obszar testowy i występuje jedynie jako element wspierający proces głosowania.

---

# Technology Stack

## Application

### Backend

| Technology                  | Version | Purpose              |
| --------------------------- | ------- | -------------------- |
| ASP.NET Core Web API        | .NET 10 | Backend API          |
| PostgreSQL                  | 17      | Database             |
| EF Core                     | 10      | ORM                  |
| MediatR                     | Latest  | CQRS                 |
| FluentValidation            | Latest  | Validation           |
| Vertical Slice Architecture | -       | Feature organization |

### Frontend

| Technology       | Purpose              |
| ---------------- | -------------------- |
| Angular          | Frontend application |
| Signals          | State management     |
| Reactive Forms   | Forms and validation |
| Angular Material | UI components        |

---

## Test Framework

| Technology        | Version | Purpose                            |
| ----------------- | ------- | ---------------------------------- |
| Python            | 3.12    | Test language                      |
| pytest            | 9.1.1   | Test runner                        |
| requests          | Latest  | API communication                  |
| Playwright        | Latest  | UI automation                      |
| pytest-playwright | 0.8.0   | Playwright integration with pytest |

---

# How Components Work Together

## API Layer

API Clients communicate directly with Voting API using HTTP requests.

```
Tests
  ↓
CandidatesClient
  ↓
ApiClient
  ↓
Voting API
```

API is used primarily for:

* creating candidates
* creating voters
* preparing test data

This approach avoids dependencies on seeded database data.

---

## UI Layer

Playwright automates browser interactions.

Communication uses `data-testid` selectors exclusively.

```
Test
 ↓
HomePage
 ↓
Playwright
 ↓
Angular UI
```

Benefits:

* stable selectors
* readable tests
* independence from UI styling

---

## Domain Models

API responses are mapped into Python objects.

```
JSON Response
      ↓
Candidate.from_dict(...)
      ↓
Candidate object
```

Benefits:

* readable code
* strong typing
* reusable models

---

# Project Structure

```
src/tests
│
├── api/
├── business/
├── clients/
├── e2e/
├── fixtures/
├── models/
├── pages/
├── performance/
├── smoke/
├── unit/
├── utils/
├── validation/
│
├── requirements.txt
├── entrypoint.sh
├── conftest.py
├── pytest.ini
└── __init__.py
```

---

# Folder Responsibilities

## api

API-level tests.

Verifies:

* endpoint behavior
* request/response correctness
* API contracts

---

## business

Business process tests.

Examples:

* vote can be cast
* vote count increases
* voter becomes unavailable
* vote results are counted correctly

---

## clients

HTTP communication layer.

Contains:

* ApiClient
* CandidatesClient
* VotersClient

Responsibilities:

* sending requests
* receiving responses
* no assertions
* no business logic

---

## e2e

Complete business scenarios.

```
Candidate
     ↓
Vote
     ↓
Results
```

---

## fixtures

Shared pytest fixtures.

Provides:

* API clients
* dynamic test data
* shared objects

---

## models

Domain models mapped from API responses.

Current model:

* Candidate

---

## pages

Page Object layer.

Current pages:

* HomePage
* AddElectionParticipantDialog

Responsibilities:

* encapsulate UI operations
* isolate selectors
* reduce duplication

---

## performance

Performance-oriented tests.

Verifies:

* API responsiveness
* candidate creation performance
* voting performance

---

## smoke

Basic health checks.

Executed first in CI/CD.

Examples:

* page loads
* voting form visible
* candidate visible

---

## unit

Pure unit tests.

No API.

No UI.

Current coverage:

* Candidate.from_dict()

---

## utils

Shared utilities.

Contains:

### constants.py

Environment configuration.

### test_data.py

Dynamic test data generation.

---

## validation

Validation-focused UI tests.

Verifies:

* required validation
* minimum length
* maximum length
* valid input

---

# Special Framework Files

## requirements.txt

Defines Python dependencies required by the framework.

Installed automatically during Docker image build.

Contains packages such as:

* pytest
* requests
* playwright
* pytest-playwright

Ensures identical environments locally and in Docker.

---

## Dockerfile

Builds the Playwright test environment.

Responsibilities:

* create test container
* install Python dependencies
* copy framework files
* configure container startup

---

## entrypoint.sh

Container startup script.

Responsibilities:

* wait until API is ready
* wait until Angular UI is ready
* execute pytest

Ensures stable execution in Docker and CI/CD environments.

---

## conftest.py

Global pytest configuration.

Provides:

* fixtures
* browser configuration
* API clients
* environment configuration

---

## pytest.ini

Main pytest configuration.

Responsibilities:

* marker registration
* pytest configuration
* test discovery

Current markers:

* api
* business
* smoke
* validation
* e2e
* performance

---

## **init**.py

Marks directory as a Python package.

Enables:

* imports
* package discovery
* clean project structure

---

# Environment Configuration

Central configuration:

```
utils/constants.py
```

Contains:

* FRONTEND_URL
* BACKEND_URL
* REQUEST_TIMEOUT_SECONDS

Provides a single source of truth for all environments.

---

# Test Data Strategy

Framework does not depend on seeded data.

Data is generated dynamically.

Example:

```
generate_unique_name("Candidate")
```

Generated names combine:

* timestamp
* UUID fragment

Benefits:

* repeatable execution
* CI/CD stability
* parallel execution safety

---

# Docker Architecture

```
        PostgreSQL
             │
             ▼
      ASP.NET API
             │
             ▼
       Angular UI
             ▲
             │
 Playwright Test Framework
```

---

# Test Execution Order

Recommended execution order:

1. Unit
2. API
3. Smoke
4. Validation
5. Business
6. End-to-End
7. Performance

---

# Naming Convention

Test names follow:

```
test_should_<expected_behavior>
```

Examples:

* test_should_add_candidate
* test_should_increment_vote_count
* test_should_display_required_validation

---

# Page Object Rules

Each Page Object:

* hides UI implementation
* exposes business operations
* uses only `data-testid`
* contains no business assertions

---

# API Client Rules

Each API Client:

* sends HTTP requests
* contains no assertions
* contains no business logic
* returns Response objects or mapped models

---

# Test Independence

Every test:

* prepares its own data
* does not depend on other tests
* can run individually
* supports parallel execution

---

# CI/CD Readiness

Framework is prepared for CI/CD.

Features:

* Docker Compose support
* dynamic test data
* environment variables
* startup synchronization
* no dependency on seeded data

---

# Covered Test Scenarios

## Unit

* Candidate.from_dict()

---

## API

* Add candidate
* Retrieve candidates
* Verify unique IDs
* Verify initial vote count

---

## Smoke

* Home page loads
* Add candidate
* Candidate visible
* Zero votes displayed
* Voting form visible
* Candidate available for voting

---

## Validation

* Required field
* Minimum length
* Maximum length
* Valid input enables Save

---

## Business

* Cast vote
* Increment vote count
* Display updated results
* Remove voter after voting
* Multiple votes
* Multiple candidates

---

## End-to-End

Complete voting flow:

```
Create Candidate
        ↓
Create Voter
        ↓
Cast Vote
        ↓
Verify Results
        ↓
Verify Vote Lock
```

---

## Performance

* Add 100 candidates
* Retrieve candidates
* Process 100 votes
* Verify voting throughput

---

# Design Principles

The framework follows:

* API-first test preparation
* dynamic test data
* Page Object Model
* separation of concerns
* data-testid selectors
* reusable fixtures
* reusable clients
* strongly typed models
* CI/CD friendly architecture
* business-value focused testing
* incremental evolution without overengineering

---

# Running Tests

Run all tests:

```bash
pytest
```

Run tests marked as `business`:

```bash
pytest -m business -v
```

Run End-to-End and Smoke tests:

```bash
pytest -m "e2e or smoke" -v
```

Run all tests except Performance:

```bash
pytest -m "not performance" -v
```

Run Smoke tests excluding Performance:

```bash
pytest -m "smoke and not performance" -v
```

Run a single test by name:

```bash
pytest -k "test_should_increment_candidate_vote_count" -v
```

Using the `-v` option displays the name and result of every executed test.
