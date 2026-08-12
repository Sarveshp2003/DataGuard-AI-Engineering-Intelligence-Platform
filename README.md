# DataGuard AI

DataGuard AI is a locally hosted engineering platform for data quality, API automation, database migration validation, data pipelines, analytics, and AI-assisted investigation. The repository contains an integrated, production-style stack that runs entirely on a developer machine using Docker Compose.

This README focuses on usage and implementation details required to run, extend, and demonstrate the project.

---

## Contents

- Project overview and goals
- Technology stack
- Running the system (quick start)
- Services and endpoints
- Implementation notes and file layout
- Testing and verification
- Development and deployment checklist
- Contact and license

---

## Project overview

DataGuard AI demonstrates a complete data engineering workflow: ingest data from legacy and API sources, store raw data, validate and quarantine bad records, transform and load clean data into a warehouse, run dbt models and tests, surface analytics, and provide AI-driven root-cause analysis and natural-language SQL.

Key capabilities implemented in this repository:

- REST APIs (Spring Boot) for CRUD and pipeline control
- Automated data pipelines (Airflow) with extraction, validation, transformation, load, dbt, and report tasks
- Data quality engine (schema, nulls, duplicates, business rules)
- Migration validation (MySQL → PostgreSQL)
- dbt transformation layer (11 models) with 21 tests
- Local LLM integration (Ollama qwen2.5:7b) for NL→SQL and root-cause analysis
- Vector search scaffolding (FAISS/LangChain) for RAG use cases
- Containerized deployment for reproducible local demos

---

## Technology stack

Backend and APIs
- Java 17+, Spring Boot, Spring Data JPA, Hibernate, Maven

Data engineering and AI
- Python 3.11+, Apache Airflow, dbt, Pandas/Polars, LangChain (optional), FAISS (optional), Ollama

Databases and storage
- MySQL (source), PostgreSQL (target/analytics), MinIO (object storage)

Deployment and CI
- Docker, Docker Compose, GitHub Actions (CI workflows included, secrets required)

Testing
- JUnit, Mockito (Java), Pytest (Python), dbt tests

---

## Quick start (usage)

Prerequisites: Docker Desktop, Git, Java (for local builds if needed), Python for development tools.

1. Clone and prepare environment:

```bash
git clone https://github.com/Sarveshp2003/DataGuard-AI-Engineering-Intelligence-Platform.git
cd dataguard-ai
cp .env.example .env
```

2. Start services:

```bash
docker compose up -d
```

3. Wait for services to reach healthy state (2–3 minutes). Verify with:

```bash
docker ps
```

4. Verify core services:

- PostgreSQL: port 5432
- MySQL: port 3307
- MinIO: port 9000
- Airflow webserver: port 8080
- Metabase: port 3000
- Ollama: port 11434
- Flask Query Assistant: port 9999 (NL SQL service)

5. Test an endpoint (example):

```bash
curl -s http://localhost:8080/api/v1/customers | jq
curl -s -X POST http://localhost:9999/query -H 'Content-Type: application/json' -d '{"question":"Show all customers"}' | jq
```

---

## Services and important endpoints

Spring Boot REST APIs (default port 8080)
- POST   /api/v1/customers
- GET    /api/v1/customers
- GET    /api/v1/customers/{id}
- PUT    /api/v1/customers/{id}
- DELETE /api/v1/customers/{id}

- POST   /api/v1/products
- GET    /api/v1/products
- POST   /api/v1/orders
- GET    /api/v1/orders

Pipeline and validation
- POST /api/v1/pipelines/{pipelineId}/run
- GET  /api/v1/pipelines/{pipelineId}/status
- POST /api/v1/validation/run
- GET  /api/v1/validation/{runId}

AI services
- POST /api/v1/ai/explain-failure
- POST /api/v1/ai/generate-tests
- POST /api/v1/ai/query-data

Flask Query Assistant (default port 9999)
- GET  /health
- POST /query
- POST /query/preview
- GET  /examples

---

## Implementation notes

Airflow
- DAG: `customer_pipeline` (6 tasks): extract → validate → transform → load → run_dbt → generate_ai_report
- DAG file: `src/main/data-engineering/customer_pipeline_dag.py`
- PythonOperator usage ensures reliable imports within the Airflow container

dbt
- dbt project: `src/main/data-engineering/dbt/`
- The dbt project is copied into a writable location inside the Airflow container during runs to avoid host mount permission issues

NL→SQL and RAG
- Flask service: `src/main/data-engineering/ai/query_assistant_service.py`
- NL→SQL: `src/main/data-engineering/ai/nl_sql_generator.py`
- RAG core: `src/main/data-engineering/ai/rag_system.py` (optional FAISS/LangChain)
- Ollama client: `src/main/data-engineering/ai/ollama_client.py`

Data quality and migration
- Validators: `src/main/data-engineering/validation/`
- Migration artifacts: `database/mysql/seed.sql` (27 sample records), `database/postgres/`

---

## Project structure (selected)

```
src/main/
  java/com/dataguard/         # Spring Boot backend
  data-engineering/           # Python ETL, AI, DAGs, dbt
    ai/                       # RAG, NL→SQL, Flask service
    validation/               # Data quality checks
    dbt/                      # dbt project
database/
  mysql/                      # source schema + seed
  postgres/                   # target schema
.github/workflows/            # CI workflows (secrets required)
```

---

## Testing and verification

- dbt tests: run inside Airflow or with dbt locally (`dbt test`)
- Python unit tests: `pytest` in `src/main/data-engineering/tests`
- Java tests: `mvn test` in `backend`
- End-to-end: trigger Airflow DAG and confirm AI report generation in `src/main/data-engineering/reports/`

A test report is included at `RAG_NL_SQL_TEST_REPORT.md`.

---

## Development checklist (for maintainers)

1. Start Docker Compose and confirm service health
2. Seed MySQL if needed: `database/mysql/seed.sql`
3. Trigger DAG: `docker exec dataguard-airflow airflow dags trigger customer_pipeline` or via UI
4. Inspect Airflow logs for task outputs
5. Use Flask Query Assistant for NL→SQL testing
6. Configure GitHub Actions secrets to enable CI workflows

---

## License and contact

- License: MIT (see LICENSE)
- Repository: https://github.com/Sarveshp2003/DataGuard-AI-Engineering-Intelligence-Platform
- Author: Sarvesh Patel

---

## Project status

All core functionality is implemented and verified. Optional work: Metabase dashboard configuration and CI secrets setup.
