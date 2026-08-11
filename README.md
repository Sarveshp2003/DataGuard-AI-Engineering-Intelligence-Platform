# DataGuard AI

**AI-Powered Data Quality, API Automation, Data Migration & Engineering Intelligence Platform**

An integrated engineering platform that combines a Spring Boot REST API, automated test suite, data pipeline, and database migration with an AI-powered analytics layer. The system provides root-cause analysis and actionable insights into data quality failures and pipeline execution.

## Platform Overview

DataGuard AI is an end-to-end data engineering and analytics platform designed to address real-world challenges in data quality, validation, and intelligent monitoring. Unlike isolated proof-of-concept implementations, DataGuard AI presents a fully integrated system where data flows through multiple processing stages, each producing validation results and operational logs that feed into an AI-driven analysis engine.

The platform captures actual pipeline execution data, validates data quality constraints, and leverages a locally hosted LLM (Large Language Model) to generate accurate root-cause analyses based on real evidence rather than simulated scenarios. This approach reflects the complexity and requirements of production data engineering environments.

## Capabilities

The platform provides the following core capabilities:

- REST API Implementation: Spring Boot service exposing customer, product, and order data endpoints
- API Validation: Comprehensive automated test coverage using Karate framework, including positive, negative, and boundary test cases
- Data Pipeline: Multi-stage Airflow orchestration covering ingestion, validation, transformation, and loading operations
- Data Transformation: dbt-based transformation layer with analytics models and data quality tests
- Database Migration: Validated data migration from MySQL to PostgreSQL with reconciliation reporting
- Business Analytics: Metabase integration for dashboard and metric visualization
- Intelligent Analysis: Local LLM integration with Retrieval-Augmented Generation (RAG) over operational logs, schemas, and reports for root-cause analysis

## Technology Stack

- **Backend**: Java, Spring Boot
- **Data Processing**: Python, Apache Airflow, dbt
- **Databases**: PostgreSQL, MySQL
- **Object Storage**: MinIO
- **API Testing**: Karate
- **Analytics**: LangChain, FAISS
- **Infrastructure**: Docker, GitHub Actions

## System Architecture

```
Data Sources -> Ingestion -> Validation -> Transformation -> Analytics -> Reporting
                                                                  |
                                                                  v
                                                        Operational Logs & Reports
                                                                  |
                                                                  v
                                                        RAG Index + Vector Store
                                                                  |
                                                                  v
                                                       Local LLM Analysis Engine
                                                                  |
                                                                  v
                                                      Root-Cause Analysis Reports
```

## Data Processing Pipeline

```mermaid
flowchart TD
    A["Data Sources:<br/>MySQL, REST APIs, CSV/JSON"] --> B["Ingestion Layer"]
    B --> C["Raw Storage - MinIO"]
    C --> D{"Data Validation"}
    D -->|Pass| E["Transformation & Enrichment"]
    D -->|Fail| F["Quarantine & Logging"]
    E --> G["PostgreSQL Data Warehouse"]
    G --> H["dbt Analytics Models"]
    H --> I["Metabase Dashboards"]
    
    G --> J["Operational Logs & Reports"]
    J --> K["Vector Embeddings - FAISS"]
    K --> L["Local LLM Engine"]
    L --> M["Failure Analysis & Insights"]
    
    F -.-> L
```

Detailed architecture documentation is provided in the `architecture/` directory.

## Installation and Setup

### Prerequisites

- Docker Desktop 4.0+
- Java Development Kit (JDK) 17 or higher
- Python 3.11 or higher
- Git

### Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/<organization>/dataguard-ai.git
   cd dataguard-ai
   ```

2. Configure environment variables:
   ```bash
   cp .env.example .env
   ```

3. Launch all services using Docker Compose:
   ```bash
   docker compose up -d
   ```

Detailed setup instructions and troubleshooting guidance are available in `docs/SETUP.md`.

## Project Structure

```
backend/                 Spring Boot REST API and service layer
data-engineering/        Python modules for ingestion, validation, transformation, and AI analysis
api-tests/              Karate-based automated test suite
airflow/                Apache Airflow DAG definitions
dbt/                    dbt transformation and analytics models
docs/                   Comprehensive documentation per module
architecture/           System design diagrams and technical specifications
```

## Development Workflow

Each component is designed to function independently with minimal dependencies, enabling isolated testing and development cycles:

1. Backend API changes are tested via the Karate automated test suite
2. Data pipeline modifications are validated through dbt test execution
3. Schema changes are propagated through migration validators
4. Pipeline execution results feed into the AI analysis layer for root-cause determination
