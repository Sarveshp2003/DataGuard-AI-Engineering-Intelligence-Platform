# DataGuard AI

**AI-Powered Data Quality, API Automation, Data Migration & Engineering Intelligence Platform**

A locally hosted engineering platform where a Spring Boot backend, an automated test suite, a data pipeline, and a database migration all feed into one AI assistant that explains what broke and why.

---

## Why this is different

Most portfolio projects pick one lane: a CRUD API, a data pipeline, or a chatbot wrapped around an LLM, built in isolation with no real system behind it to reason about.

DataGuard AI is built the other way around. It's one connected system — APIs that produce data, a pipeline that validates and moves that data, a migration between two real databases, and automated tests across all of it — and the AI sits on top as a genuine consumer of that system, not the whole point of it. When the AI explains a pipeline failure, it's reading actual logs and actual validation results from actual runs, not a canned demo.

The result is closer to what engineering teams actually deal with: distributed data flow, real sources of failure, and code that has to keep working as it changes.

## What it does

- Serves customer, product, and order data through a Spring Boot REST API
- Validates that API automatically with Karate — positive, negative, and boundary cases
- Runs data through an Airflow pipeline: ingest, validate, transform, load, model with dbt
- Migrates data from MySQL to PostgreSQL and verifies the migration held up
- Surfaces business and platform metrics in Metabase
- Uses RAG over logs, schemas, and reports so a local LLM can explain failures, generate test cases, and answer plain-language questions about the data

## Stack

Java · Spring Boot · Python · PostgreSQL · MySQL · Airflow · dbt · MinIO · Karate · LangChain · FAISS · Docker · GitHub Actions

## Architecture

```
APIs / Pipeline / Migration  ->  Logs, Reports, Schemas  ->  RAG + Local LLM  ->  Root-cause answers
```

## Data Flow

```mermaid
flowchart TD
    A[MySQL / REST APIs / CSV, JSON] --> B[Ingestion]
    B --> C[Raw Storage - MinIO]
    C --> D{Validation}
    D -- pass --> E[Transformation]
    D -- fail --> F[Quarantine]
    E --> G[PostgreSQL]
    G --> H[dbt Models]
    H --> I[Metabase Dashboard]

    G --> J[Logs, Reports, Schemas]
    J --> K[RAG + FAISS]
    K --> L[Local LLM]
    L --> M[AI Assistant]
```

Full diagrams are in `architecture/`.

## Running it locally

```bash
git clone https://github.com/<your-username>/dataguard-ai.git
cd dataguard-ai
cp .env.example .env
docker compose up -d
```

Requires Docker Desktop, Java 17+, Python 3.11+.

## Structure

```
backend/             Spring Boot REST API
data-engineering/    Python ingestion, validation, transformation, AI service
api-tests/           Karate automation suite
airflow/             Pipeline DAGs
dbt/                 Transformation and analytics models
docs/                Detailed documentation per module
```

---

Built incrementally — each piece works and is testable on its own before the next one is added.
