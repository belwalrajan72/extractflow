# ExtractFlow

ExtractFlow is a project I'm building to go deeper into backend engineering, system design, distributed systems, and applied AI by taking one application from an empty folder all the way to production.

The long-term goal is to build a production-oriented platform where a user can provide a publicly accessible URL, describe the data they need in natural language, and receive validated structured results.

The project is intentionally being built in stages. Instead of jumping directly to scraping or AI, I'm starting with the foundations and adding each layer only after understanding why it exists.

## Current Status

The project is in its foundation stage.

Working locally:

- Docker development environment
- Isolated Python environment managed with `uv`
- FastAPI backend
- Uvicorn development server
- Basic health endpoints
- Automatically generated OpenAPI documentation

Current API endpoints:

- `GET /`
- `GET /health/live`
- `GET /health/ready`
- `/docs`
- `/openapi.json`

The extraction pipeline, authentication, database, workers, AI integration, browser automation, and production frontend are **not implemented yet**.

That is intentional.

## What I'm Building Toward

The planned system will gradually introduce:

### Backend Engineering

- FastAPI application architecture
- Request and response validation
- Configuration management
- Standardized API errors
- PostgreSQL
- Database migrations
- transactions and indexing
- authentication and authorization
- rate limiting

### Distributed Systems

- asynchronous jobs
- durable queues
- background workers
- retries and backoff
- idempotency
- transactional outbox patterns
- caching
- concurrency control
- execution budgets

### Extraction Engine

- safe URL handling
- HTTP extraction
- structured-data extraction
- HTML parsing
- table and repeated-record detection
- normalization
- deduplication
- schema validation
- source provenance

### Applied AI

- natural-language extraction planning
- structured model outputs
- AI fallback extraction
- prompt-injection boundaries
- validation of model output
- evaluation
- token and cost tracking

### Browser Action Engine

- isolated browser workers
- controlled browser actions
- page-state observation
- filtering
- pagination
- JavaScript-rendered pages
- access-challenge detection
- bounded execution

The system will detect and stop on access barriers such as CAPTCHAs rather than attempting to bypass them.

### Production Engineering

- structured logging
- metrics
- distributed tracing
- secrets management
- testing
- CI/CD
- containerization
- staging
- production deployment

### Frontend

After the backend architecture is mature, the project will add a production frontend for:

- authentication
- job creation
- job history
- live extraction status
- dynamic structured results
- exports
- usage information

## Current Architecture

At this stage:

```text
ExtractFlow
│
├── apps
│   ├── api
│   └── web
│
├── services
│   └── worker
│
├── packages
│   └── contracts
│
├── database
│   └── migrations
│
├── infrastructure
│   └── docker
│
└── tests
```

This structure will evolve as the project grows.

## Local Backend Development

From the API directory:

```bash
cd apps/api
```

Run the development server:

```bash
uv run fastapi dev app/main.py
```

The API is then available locally at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Health endpoint:

```text
http://127.0.0.1:8000/health/live
```

## Development Philosophy

This repository is also a learning record.

I'm deliberately trying to understand the engineering decisions behind the system rather than just assembling libraries until something works.

For each major layer, the goal is to:

1. understand the problem,
2. design the solution,
3. implement it,
4. test failure cases,
5. document the tradeoffs,
6. be able to explain the design without relying on the code.

Some architectural decisions will probably change as I learn more. Those changes are part of what I want this repository to capture.

## Repository Status

Early development.

This is not yet a production-ready application.

The repository will be updated incrementally as each system is implemented and tested.