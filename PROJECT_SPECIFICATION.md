# DataGuard AI

## AI-Powered Data Quality, API Automation, Data Migration & Engineering Intelligence Platform

> A locally hosted, production-style engineering platform combining Java, Spring Boot, REST APIs, Karate automation, Python data engineering, database migration validation, Airflow, dbt, RAG, local LLMs, Docker, and CI/CD.

---

# 1. Project Overview

DataGuard AI is an end-to-end engineering platform designed to demonstrate practical skills across:

- Software Engineering
- Backend Development
- Java
- Spring Boot
- REST API Development
- API Automation
- Database Engineering
- Data Engineering
- Data Quality
- Data Migration
- Python
- SQL
- AI/ML
- Generative AI
- Retrieval-Augmented Generation
- AI Agents
- Automated Testing
- CI/CD
- Docker
- Data Analytics

The entire platform is designed to run locally.

No cloud account is required for the core project.

---

# 2. Problem Statement

Modern software systems generate data through APIs, databases, files, and automated processes.

However, engineering teams frequently face problems such as:

- Invalid API data
- Broken API contracts
- Database migration issues
- Missing values
- Duplicate records
- Schema mismatches
- Referential integrity failures
- Failed data pipelines
- Difficult-to-debug pipeline failures
- Lack of automated validation
- Manual test-case creation
- Difficulty understanding large amounts of engineering logs

DataGuard AI addresses these problems through a single platform.

---

# 3. Project Goals

The project should demonstrate the ability to:

1. Build production-style REST APIs.
2. Design relational databases.
3. Automate API testing.
4. Validate database migrations.
5. Build reusable data-quality checks.
6. Build scheduled and orchestrated data pipelines.
7. Transform data using SQL and dbt.
8. Store raw data using local object storage.
9. Build analytics models.
10. Create engineering dashboards.
11. Build an AI-powered engineering assistant.
12. Use RAG for engineering documentation and logs.
13. Generate API test cases using AI.
14. Perform natural-language data exploration.
15. Containerize the system using Docker.
16. Automate testing using GitHub Actions.
17. Document the complete engineering system.

---

# 4. Project Vision

The final system should connect:

```text
                DATA SOURCES
                     |
       +-------------+-------------+
       |             |             |
       v             v             v
     MySQL         REST API      CSV/JSON
       |             |             |
       +-------------+-------------+
                     |
                     v
              DATA INGESTION
                     |
                     v
                   MINIO
                     |
                     v
                 AIRFLOW
                     |
                     v
              DATA VALIDATION
                     |
             +-------+-------+
             |               |
            PASS            FAIL
             |               |
             v               v
       TRANSFORMATION     QUARANTINE
             |
             v
         POSTGRESQL
             |
             v
            DBT
             |
             v
       ANALYTICS LAYER
             |
             v
          METABASE

At the same time:

             SPRING BOOT
                  |
                  v
              REST APIs
                  |
                  v
             POSTGRESQL
                  |
                  v
              KARATE
                  |
                  v
             API TESTS

And:

       LOGS / REPORTS / SCHEMAS
                  |
                  v
             DOCUMENTATION
                  |
                  v
                RAG
                  |
                  v
                FAISS
                  |
                  v
             LOCAL LLM
                  |
                  v
          DATAGUARD AI
                  |
        +---------+---------+
        |         |         |
        v         v         v
   Root Cause   Test      SQL/Data
    Analysis  Generation  Exploration
```

5. High-Level Architecture
```text
┌──────────────────────────────────────────────────────────────────────┐
│                          DATAGUARD AI                                │
└──────────────────────────────────────────────────────────────────────┘

                              USERS
                                |
                +---------------+---------------+
                |                               |
                v                               v
        REST API / Swagger                AI Assistant
                |                               |
                v                               v
        ┌───────────────┐              ┌────────────────┐
        │ Spring Boot   │              │ Python AI      │
        │ Backend       │              │ Service        │
        └───────┬───────┘              └───────┬────────┘
                |                              |
       +--------+--------+              +------+------+
       |        |        |              |             |
       v        v        v              v             v
   Customer  Product   Order          RAG           Tools
      API      API      API             |             |
       |        |        |              v             v
       +--------+--------+            FAISS       SQL Engine
                |                       |
                v                       v
          PostgreSQL                Local LLM
                ^
                |
       +--------+--------+
       |                 |
       |                 |
       v                 v
   Data Pipeline     Migration
       |              Validation
       v                 ^
     Airflow             |
       |                 |
       v                 |
     MinIO               |
       |                 |
       v                 |
    Python ETL           |
       |                 |
       v                 |
      dbt                |
       |                 |
       +--------+--------+
                |
                v
           Analytics
                |
                v
            Metabase


Karate
   |
   v
Spring Boot APIs
   |
   v
Test Results


MySQL
   |
   v
Migration Process
   |
   v
PostgreSQL
   |
   v
Migration Validation
```

6. Technology Stack
6.1 Backend
Java 17 or Java 21
Spring Boot
Spring Web
Spring Data JPA
Hibernate
Bean Validation
Maven
6.2 API
REST
JSON
HTTP
OpenAPI
Swagger
6.3 API Automation
Karate Framework
JUnit
6.4 Databases
MySQL
PostgreSQL
6.5 Database Migration
Flyway
SQL
Python
6.6 Data Engineering
Python
Pandas
Polars
Apache Airflow
dbt
MinIO
6.7 AI
Python
LangChain
RAG
FAISS
Local LLM
Prompt Engineering
AI Agents
6.8 Testing
JUnit
Mockito
Pytest
Karate
6.9 Analytics
PostgreSQL
Metabase
6.10 Infrastructure
Docker
Docker Compose
6.11 CI/CD
GitHub Actions
6.12 Version Control
Git
GitHub
7. Technology Responsibilities
Technology	Purpose
Java	Backend development
Spring Boot	REST API backend
Spring Data JPA	Database access
PostgreSQL	Main target/analytics database
MySQL	Legacy/source database
Flyway	Database migrations
Karate	API automation
JUnit	Java testing
Mockito	Unit testing
Python	Data engineering and AI
Pandas/Polars	Data processing
Airflow	Pipeline orchestration
MinIO	Local object storage
dbt	SQL transformation and data testing
LangChain	RAG/AI orchestration
FAISS	Vector search
Local LLM	AI reasoning
Metabase	Analytics dashboard
Docker	Containerization
GitHub Actions	CI/CD
Git	Version control

8. Core Modules
The project is divided into six major modules.

1. Backend REST API
2. API Automation
3. Data Quality Engine
4. Data Migration Validation
5. Data Engineering Pipeline
6. AI Engineering Assistant

9. Module 1 — Backend REST API
The backend will be implemented using Java and Spring Boot.

The backend should follow a layered architecture.

Controller
    |
    v
Service
    |
    v
Repository
    |
    v
Database

10. Backend Architecture
                    CLIENT
                      |
                      v
                REST CONTROLLER
                      |
                      v
                  DTO LAYER
                      |
                      v
                SERVICE LAYER
                      |
                      v
              VALIDATION LAYER
                      |
                      v
              REPOSITORY LAYER
                      |
                      v
                POSTGRESQL

11. REST APIs
Customer API
POST   /api/v1/customers
GET    /api/v1/customers
GET    /api/v1/customers/{id}
PUT    /api/v1/customers/{id}
DELETE /api/v1/customers/{id}

Product API
POST   /api/v1/products
GET    /api/v1/products
GET    /api/v1/products/{id}
PUT    /api/v1/products/{id}
DELETE /api/v1/products/{id}

Order API
POST   /api/v1/orders
GET    /api/v1/orders
GET    /api/v1/orders/{id}
PUT    /api/v1/orders/{id}
DELETE /api/v1/orders/{id}

Validation API
POST /api/v1/validation/run
GET  /api/v1/validation/{runId}
GET  /api/v1/validation/{runId}/errors

Migration API
POST /api/v1/migration/validate
GET  /api/v1/migration/{runId}
GET  /api/v1/migration/{runId}/report

Pipeline API
POST /api/v1/pipelines/{pipelineId}/run
GET  /api/v1/pipelines/{pipelineId}/status
GET  /api/v1/pipelines/{pipelineId}/history

AI API
POST /api/v1/ai/explain-failure
POST /api/v1/ai/generate-tests
POST /api/v1/ai/query-data

12. Example Customer Request
{
  "firstName": "John",
  "lastName": "Doe",
  "email": "john.doe@example.com",
  "phone": "9876543210",
  "city": "Nagpur",
  "state": "Maharashtra",
  "country": "India"
}

13. Example Customer Response
{
  "id": 1001,
  "firstName": "John",
  "lastName": "Doe",
  "email": "john.doe@example.com",
  "phone": "9876543210",
  "city": "Nagpur",
  "state": "Maharashtra",
  "country": "India",
  "createdAt": "2026-08-08T10:30:00"
}

14. API Error Response
All APIs should use a consistent error format.

{
  "timestamp": "2026-08-08T10:30:00",
  "status": 400,
  "error": "VALIDATION_ERROR",
  "message": "Invalid customer data",
  "path": "/api/v1/customers",
  "details": [
    {
      "field": "email",
      "message": "Invalid email format"
    }
  ]
}

15. Database Architecture
The project uses two relational databases.

                 SOURCE SYSTEM
                      |
                      v
                   MySQL
                      |
                      |
                MIGRATION FLOW
                      |
                      v
                 PostgreSQL
                      |
             +--------+--------+
             |                 |
             v                 v
       Operational       Analytics
          Data              Data

16. MySQL Tables
customers
products
orders
order_items
payments

17. PostgreSQL Tables
customers
products
orders
order_items
payments

validation_runs
validation_results

migration_runs
migration_results

pipeline_runs
pipeline_logs

api_test_runs
api_test_results

18. Entity Relationship
CUSTOMERS
    |
    | 1
    |
    | N
    v
 ORDERS
    |
    | 1
    |
    | N
    v
ORDER_ITEMS
    |
    | N
    |
    | 1
    v
PRODUCTS

ORDERS
    |
    | 1
    |
    | N
    v
PAYMENTS

19. Customers Table
CREATE TABLE customers (
    id BIGSERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(30),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(100),
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP
);

20. Products Table
CREATE TABLE products (
    id BIGSERIAL PRIMARY KEY,
    product_name VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    price DECIMAL(12,2) NOT NULL,
    stock_quantity INTEGER NOT NULL,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP
);

21. Orders Table
CREATE TABLE orders (
    id BIGSERIAL PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    order_date TIMESTAMP NOT NULL,
    status VARCHAR(50) NOT NULL,
    total_amount DECIMAL(12,2) NOT NULL,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP
);

22. Order Items Table
CREATE TABLE order_items (
    id BIGSERIAL PRIMARY KEY,
    order_id BIGINT NOT NULL,
    product_id BIGINT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,
    total_price DECIMAL(12,2) NOT NULL
);

23. Payments Table
CREATE TABLE payments (
    id BIGSERIAL PRIMARY KEY,
    order_id BIGINT NOT NULL,
    payment_method VARCHAR(50),
    payment_status VARCHAR(50),
    amount DECIMAL(12,2),
    transaction_date TIMESTAMP
);

24. Module 2 — API Automation
Karate Framework will be used to automate API testing.

The API automation suite should cover:

Positive scenarios
Negative scenarios
Boundary scenarios
Schema validation
Business rules
Error handling
Authentication if added later
Database-backed validation
25. API Test Scenarios
Positive Tests
Create valid customer
Retrieve customer
Update customer
Delete customer

Create valid product
Retrieve product
Update product

Create valid order
Retrieve order
Update order

Negative Tests
Missing first name
Missing last name
Missing email
Invalid email
Invalid phone
Duplicate email
Invalid customer ID
Invalid product ID
Negative product price
Negative quantity
Invalid order status
Invalid payment status
Empty request
NULL request

Boundary Tests
Maximum field length
Minimum field length
Empty string
NULL value
Zero quantity
Zero price
Large numeric values
Large request payload

26. Karate Structure
api-tests/
│
├── pom.xml
│
└── src/
    └── test/
        │
        ├── java/
        │   └── runners/
        │       └── TestRunner.java
        │
        └── resources/
            └── features/
                │
                ├── customers/
                │   ├── create-customer.feature
                │   ├── get-customer.feature
                │   ├── update-customer.feature
                │   └── delete-customer.feature
                │
                ├── products/
                │   ├── create-product.feature
                │   └── get-product.feature
                │
                ├── orders/
                │   ├── create-order.feature
                │   └── get-order.feature
                │
                ├── validation/
                │   ├── schema-validation.feature
                │   ├── required-fields.feature
                │   └── business-rules.feature
                │
                └── migration/
                    └── migration-validation.feature

27. Module 3 — Data Quality Engine
The Data Quality Engine validates data before it enters the analytics layer.

The engine should be reusable.

Dataset
   |
   v
Schema Validation
   |
   v
NULL Validation
   |
   v
Duplicate Validation
   |
   v
Data Type Validation
   |
   v
Primary Key Validation
   |
   v
Foreign Key Validation
   |
   v
Business Rules
   |
   v
Quality Score
   |
   v
Validation Report

28. Data Quality Checks
The engine should support:

1. Schema validation
2. NULL validation
3. Duplicate detection
4. Data type validation
5. Primary key validation
6. Foreign key validation
7. Range validation
8. Business rule validation
9. Referential integrity
10. Record count validation
11. Format validation
12. Uniqueness validation

29. Customer Data Rules
first_name must not be NULL

last_name must not be NULL

email must not be NULL

email must have a valid format

customer ID must be unique

phone should follow a valid format

30. Product Data Rules
product_name must not be NULL

price must be >= 0

stock_quantity must be >= 0

product ID must be unique

31. Order Data Rules
customer_id must exist

order status must be valid

total_amount must be >= 0

order date must be valid

Valid statuses:

PENDING
CONFIRMED
SHIPPED
DELIVERED
CANCELLED

32. Data Quality Score
The system should calculate a quality score.

Example:

Total Records:       100000
Valid Records:        99811
Invalid Records:        189

Quality Score:
96.8%

Status:
FAILED

33. Example Data Quality Report
========================================
DATA QUALITY REPORT
========================================

Dataset:
customers

Total Records:
100000

Valid Records:
99811

Invalid Records:
189

----------------------------------------

Schema Validation:
PASS

NULL Validation:
FAIL

Duplicate Detection:
PASS

Data Type Validation:
PASS

Primary Key Validation:
PASS

Foreign Key Validation:
PASS

Business Rules:
PASS

----------------------------------------

Issues:

NULL email:
132 records

Duplicate phone:
57 records

----------------------------------------

Quality Score:
96.8%

Overall Status:
FAILED

========================================

34. Module 4 — Data Migration Validation
The migration component simulates a real-world database migration.

LEGACY DATABASE
      |
      v
     MySQL
      |
      v
MIGRATION PROCESS
      |
      v
  PostgreSQL
      |
      v
VALIDATION ENGINE
      |
      v
MIGRATION REPORT

35. Migration Validation Checks
The migration validator should compare:

Record Count
Column Count
Column Names
Column Order
Column Data Types
Primary Keys
Foreign Keys
NULL Values
Duplicate Records
Aggregate Values
Checksums
Business Rules

36. Migration Validation Strategy
For every table:

1. Read source metadata.
2. Read target metadata.
3. Compare schemas.
4. Compare record counts.
5. Compare primary keys.
6. Compare foreign keys.
7. Compare NULL values.
8. Detect duplicates.
9. Compare aggregates.
10. Compare sample records.
11. Calculate validation status.
12. Generate report.

37. Migration Report Example
========================================
DATA MIGRATION VALIDATION REPORT
========================================

Table:
customers

Source:
MySQL

Target:
PostgreSQL

----------------------------------------

Source Records:
100000

Target Records:
100000

Record Count:
PASS

Column Count:
PASS

Schema:
PASS

Primary Key:
PASS

Foreign Key:
PASS

Duplicates:
PASS

NULL Validation:
FAIL

Business Rules:
FAIL

----------------------------------------

Source NULL Emails:
132

Target NULL Emails:
137

----------------------------------------

Migration Status:
FAILED

========================================

38. Module 5 — Data Engineering Pipeline
The data engineering pipeline is:

               SOURCE
                 |
      +----------+----------+
      |          |          |
      v          v          v
    MySQL      REST       CSV/JSON
      |          |          |
      +----------+----------+
                 |
                 v
          Python Ingestion
                 |
                 v
               MinIO
                 |
                 v
              Airflow
                 |
                 v
          Data Validation
                 |
                 v
           Transformation
                 |
                 v
            PostgreSQL
                 |
                 v
                dbt
                 |
                 v
          Analytics Tables
                 |
                 v
             Metabase

39. Data Pipeline Stages
Stage 1 — Extract
Sources:

MySQL
REST APIs
CSV
JSON

Stage 2 — Raw Storage
Store original data in MinIO.

MinIO
  |
  +-- raw/
  |    +-- customers/
  |    +-- products/
  |    +-- orders/
  |
  +-- processed/
  |
  +-- quarantine/

Stage 3 — Validation
Run:

Schema Validation
Data Quality
Duplicate Detection
NULL Detection
Business Rules

Stage 4 — Transformation
Transform data using:

Python
SQL
dbt
Stage 5 — Load
Load clean data into PostgreSQL.

Stage 6 — Analytics
Build analytics models using dbt.

Stage 7 — Visualization
Use Metabase.

40. Airflow DAG
DAG name:

customer_data_pipeline

Flow:

extract_data
      |
      v
validate_schema
      |
      v
validate_data_quality
      |
      v
store_raw_data
      |
      v
transform_data
      |
      v
load_postgres
      |
      v
run_dbt
      |
      v
run_quality_tests
      |
      v
generate_report

41. Airflow Project Structure
airflow/
│
├── dags/
│   ├── customer_pipeline.py
│   ├── order_pipeline.py
│   └── full_data_pipeline.py
│
├── plugins/
│
├── logs/
│
└── config/

42. dbt Architecture
RAW DATA
   |
   v
STAGING
   |
   v
INTERMEDIATE
   |
   v
MARTS
   |
   v
ANALYTICS

43. dbt Structure
dbt/
│
├── dbt_project.yml
│
├── models/
│   │
│   ├── staging/
│   │   ├── stg_customers.sql
│   │   ├── stg_products.sql
│   │   └── stg_orders.sql
│   │
│   ├── intermediate/
│   │   ├── int_customer_orders.sql
│   │   └── int_product_sales.sql
│   │
│   └── marts/
│       ├── customer_analytics.sql
│       ├── product_analytics.sql
│       └── sales_analytics.sql
│
├── tests/
│
└── macros/

44. Analytics Layer
The analytics layer should provide:

Total Revenue
Total Orders
Average Order Value
Customer Lifetime Value
Top Customers
Top Products
Daily Revenue
Monthly Revenue
Order Cancellation Rate
Payment Failure Rate
Customer Retention
Product Performance

45. Metabase Dashboard
Dashboard:

DataGuard AI — Data Platform Health

Platform KPIs
Total Records
Data Quality Score
Migration Accuracy
Pipeline Success Rate
API Test Pass Rate

Business KPIs
Total Revenue
Total Orders
Total Customers
Total Products
Average Order Value

Data Quality
NULL Violations
Duplicate Records
Schema Violations
Business Rule Violations
Failed Validations

Pipeline
Successful Pipelines
Failed Pipelines
Average Runtime
Latest Pipeline Run

46. Module 6 — AI Engineering Assistant
The AI component will provide engineering assistance.

The AI should have access to:

API Documentation
Database Schema
Validation Rules
Pipeline Logs
Migration Reports
API Test Results
Data Quality Reports
Project Documentation

47. AI Architecture
                  DOCUMENTS
                     |
                     v
                  Chunking
                     |
                     v
                Embeddings
                     |
                     v
                   FAISS
                     |
                     v
                 Retriever
                     |
                     v
                 Context
                     |
                     v
                 Local LLM
                     |
                     v
             AI Response

48. AI Use Case 1 — Root Cause Analysis
User:

Why did today's customer pipeline fail?

System:

1. Identify pipeline.
2. Read pipeline logs.
3. Read validation results.
4. Read relevant database schema.
5. Search project documentation.
6. Retrieve relevant context.
7. Send context to local LLM.
8. Generate root-cause analysis.
9. Provide recommended actions.

Example response:

Pipeline:
customer_data_pipeline

Status:
FAILED

Primary Issue:
137 customer records contain NULL email values.

Expected Rule:
Customer email must not be NULL.

Likely Cause:
The source API returned records without email values.

Recommended Actions:

1. Add API-level validation.
2. Reject invalid records.
3. Store invalid records in quarantine storage.
4. Add a regression test.
5. Re-run the affected pipeline partition.

49. AI Use Case 2 — API Test Generation
User:

Generate API test cases for:

POST /api/v1/customers

Expected output:

1. Create customer with valid data
2. Missing first_name
3. Missing last_name
4. Missing email
5. Invalid email
6. Duplicate email
7. Invalid phone
8. Empty request
9. NULL request
10. Maximum field length
11. Invalid data type
12. Unexpected field

The system should eventually generate a Karate .feature file.

50. AI Use Case 3 — Natural Language SQL
User:

Which customers generated the highest revenue last month?

The AI should:

1. Understand database schema.
2. Identify relevant tables.
3. Generate SQL.
4. Validate SQL.
5. Execute SQL.
6. Return results.
7. Explain the result.

Example:

Top Customers Last Month

Customer 10023 — ₹182,430
Customer 10291 — ₹174,210
Customer 10821 — ₹161,880
Customer 10921 — ₹154,210
Customer 11128 — ₹149,320

51. AI Use Case 4 — Data Quality Explanation
User:

Why is the customer data quality score below 100%?

AI should inspect:

Validation Results
|
+-- NULL errors
+-- Duplicate errors
+-- Schema errors
+-- Business-rule errors

Then generate a human-readable explanation.

52. AI Agent
The final AI component will be an engineering investigation agent.

Pipeline Failure
       |
       v
Read Logs
       |
       v
Read Validation Results
       |
       v
Read Database Schema
       |
       v
Search Documentation
       |
       v
Identify Root Cause
       |
       v
Generate Recommendation
       |
       v
Generate Regression Test

Initially, the agent must be read-only.

Do not allow automatic production modifications.

53. Python Project Structure
data-engineering/
│
├── ingestion/
│   ├── mysql_ingestion.py
│   ├── csv_ingestion.py
│   └── api_ingestion.py
│
├── validation/
│   ├── schema_validator.py
│   ├── null_validator.py
│   ├── duplicate_validator.py
│   ├── business_rules.py
│   └── migration_validator.py
│
├── transformation/
│   └── transformations.py
│
├── ai/
│   ├── embeddings.py
│   ├── rag.py
│   ├── retriever.py
│   ├── root_cause.py
│   └── test_generator.py
│
├── api/
│   └── main.py
│
└── tests/
    ├── test_validation.py
    ├── test_migration.py
    └── test_transformation.py

54. Java Project Structure
backend/
│
├── pom.xml
│
└── src/
    │
    ├── main/
    │   │
    │   ├── java/
    │   │   └── com/
    │   │       └── dataguard/
    │   │           │
    │   │           ├── DataGuardApplication.java
    │   │           │
    │   │           ├── controller/
    │   │           │   ├── CustomerController.java
    │   │           │   ├── ProductController.java
    │   │           │   ├── OrderController.java
    │   │           │   ├── ValidationController.java
    │   │           │   ├── MigrationController.java
    │   │           │   ├── PipelineController.java
    │   │           │   └── AIController.java
    │   │           │
    │   │           ├── service/
    │   │           │
    │   │           ├── repository/
    │   │           │
    │   │           ├── entity/
    │   │           │
    │   │           ├── dto/
    │   │           │
    │   │           ├── exception/
    │   │           │
    │   │           ├── validation/
    │   │           │
    │   │           └── config/
    │   │
    │   └── resources/
    │       ├── application.yml
    │       └── db/
    │           └── migration/
    │
    └── test/

55. Final Repository Structure
dataguard-ai/
│
├── README.md
├── PROJECT_SPECIFICATION.md
├── LICENSE
├── .gitignore
├── .env.example
├── docker-compose.yml
├── Makefile
│
├── architecture/
│   ├── architecture.png
│   ├── data-flow.png
│   ├── database-erd.png
│   └── sequence-diagram.png
│
├── backend/
│   ├── pom.xml
│   └── src/
│
├── data-engineering/
│   ├── ingestion/
│   ├── validation/
│   ├── transformation/
│   ├── ai/
│   ├── api/
│   └── tests/
│
├── api-tests/
│   ├── pom.xml
│   └── src/
│
├── airflow/
│   ├── dags/
│   ├── plugins/
│   └── config/
│
├── dbt/
│   ├── models/
│   ├── tests/
│   ├── macros/
│   └── dbt_project.yml
│
├── ai/
│   ├── documents/
│   ├── embeddings/
│   ├── prompts/
│   └── evaluation/
│
├── database/
│   ├── mysql/
│   │   ├── schema.sql
│   │   └── seed.sql
│   │
│   └── postgres/
│       ├── schema.sql
│       └── seed.sql
│
├── dashboard/
│   ├── screenshots/
│   └── documentation/
│
├── docs/
│   ├── architecture.md
│   ├── api.md
│   ├── database.md
│   ├── data-quality.md
│   ├── migration.md
│   ├── data-pipeline.md
│   ├── ai.md
│   └── testing.md
│
├── tests/
│   ├── integration/
│   └── performance/
│
└── .github/
    └── workflows/
        ├── ci.yml
        └── code-quality.yml

56. Docker Architecture
The final local environment should contain:

Docker Compose
│
├── PostgreSQL
├── MySQL
├── MinIO
├── Airflow
├── Metabase
├── Spring Boot Backend
└── Python AI/Data Service

57. Docker Compose Services
Initial service design:

services:

  postgres:
    image: postgres

  mysql:
    image: mysql

  minio:
    image: minio/minio

  airflow:
    image: apache/airflow

  metabase:
    image: metabase/metabase

  backend:
    build: ./backend

  data-service:
    build: ./data-engineering

The final Docker Compose configuration should be implemented based on the actual services and dependencies.

58. Local Requirements
Required Software
Git
Docker Desktop
Java 17+
Maven
Python 3.11+
IDE / VS Code

Optional
Node.js

Node.js is only required if a separate frontend is added.

59. Local Development Architecture
Developer Machine
        |
        v
Docker Desktop
        |
        +----------------------+
        |                      |
        v                      v
Spring Boot              Python Service
        |                      |
        v                      v
PostgreSQL                 AI / Data
        ^                      |
        |                      v
        |                    MinIO
        |                      |
        |                      v
        |                   Airflow
        |                      |
        |                      v
        +-------------------- dbt
                               |
                               v
                           Metabase

60. Testing Architecture
Testing should exist at multiple levels.

                         TESTING
                            |
          +-----------------+-----------------+
          |                 |                 |
          v                 v                 v
     Unit Tests       Integration Tests    API Tests
          |                 |                 |
          v                 v                 v
       JUnit             Database           Karate
       Mockito             Tests
          |
          +------------------+
                             |
                             v
                    Data Quality Tests
                             |
                             v
                         dbt Tests

61. Testing Strategy
Unit Testing
Test:

Service logic
Validation logic
Business rules
Utility classes
Transformation logic

Integration Testing
Test:

Database
Repositories
API + Database
Migration
Pipeline components

API Testing
Test:

Status codes
Request validation
Response schema
Business rules
Error handling

Data Testing
Test:

Schema
NULL values
Duplicates
Primary keys
Foreign keys
Business rules
Record counts

62. CI/CD Pipeline
GitHub Actions should eventually run:

Git Push
    |
    v
Checkout
    |
    v
Build Java
    |
    v
Java Unit Tests
    |
    v
Python Tests
    |
    v
API Tests
    |
    v
Data Quality Tests
    |
    v
dbt Tests
    |
    v
Docker Build
    |
    v
CI Result

63. GitHub Actions Example
name: DataGuard CI

on:

  push:
    branches:
      - main
      - develop

  pull_request:
    branches:
      - main

jobs:

  build:

    runs-on: ubuntu-latest

    steps:

      - name: Checkout
        uses: actions/checkout@v4

      - name: Setup Java
        uses: actions/setup-java@v4

      - name: Setup Python
        uses: actions/setup-python@v5

      - name: Build Backend
        run: |
          cd backend
          mvn clean install

      - name: Run Java Tests
        run: |
          cd backend
          mvn test

      - name: Run Python Tests
        run: |
          pytest

      - name: Build Docker Images
        run: |
          docker compose build

This workflow should be expanded as the project develops.

64. Security
The project should follow basic security practices.

Never commit
.env
Passwords
API Keys
Private Keys
Database Credentials
Cloud Credentials
LLM Credentials
Certificates

Use
.env
.env.example
Environment Variables
Secret Management
Input Validation
Parameterized Queries

65. Performance Considerations
The project should demonstrate awareness of:

Database indexing
Pagination
Connection pooling
Batch processing
Bulk inserts
Incremental processing
Query optimization
Efficient joins
Caching where appropriate

66. Observability
A future observability layer can include:

Application Logs
Pipeline Logs
API Request Logs
Validation Logs
Migration Logs
AI Request Logs
Execution Time
Failure Counts

Future technologies:

Prometheus
Grafana
OpenTelemetry

These should be added only after the core system works.

67. Development Roadmap
The project should be implemented incrementally.

Phase 1 — Backend Foundation
Technologies
Java
Spring Boot
PostgreSQL
JPA
Hibernate
Flyway
Swagger
JUnit
Mockito

Build
Customer API
Product API
Order API
Database schema
DTOs
Validation
Exception handling
Swagger
Unit tests

Phase 2 — API Automation
Technologies
Karate
JUnit

Build
Positive tests
Negative tests
Boundary tests
Schema validation
Business-rule tests
Error handling

Phase 3 — Database Migration
Technologies
MySQL
PostgreSQL
Python
SQL

Build
Source database
Target database
Migration process
Schema comparison
Record comparison
Data validation
Migration report

Phase 4 — Data Engineering
Technologies
Python
MinIO
Airflow
PostgreSQL
dbt

Build
Data ingestion
Raw storage
Validation
Transformation
Loading
dbt models
Data tests
Pipeline monitoring

Phase 5 — Analytics
Technologies
PostgreSQL
dbt
Metabase

Build
Customer analytics
Product analytics
Sales analytics
Data-quality dashboard
Pipeline dashboard

Phase 6 — RAG
Technologies
Python
LangChain
FAISS
Local LLM

Build
Document ingestion
Chunking
Embeddings
Vector storage
Retriever
Prompt construction
LLM response

Phase 7 — AI Assistant
Features
Root-cause analysis
API test generation
Data-quality explanation
Natural-language SQL
Pipeline failure analysis

Phase 8 — AI Agent
Features
Read logs
Read validation results
Read schemas
Search documentation
Identify root cause
Generate recommendations
Generate regression tests

Phase 9 — CI/CD
Technologies
GitHub Actions
Docker
Maven
Pytest
Karate
dbt

Build
Automated build
Automated tests
Docker build
Quality checks

68. Recommended Build Order
Follow this exact order.

1. Java
   |
   v
2. Spring Boot
   |
   v
3. PostgreSQL
   |
   v
4. REST APIs
   |
   v
5. JPA
   |
   v
6. Flyway
   |
   v
7. Swagger
   |
   v
8. JUnit / Mockito
   |
   v
9. Karate
   |
   v
10. MySQL
   |
   v
11. Migration Validation
   |
   v
12. Python
   |
   v
13. Data Quality Engine
   |
   v
14. MinIO
   |
   v
15. Airflow
   |
   v
16. dbt
   |
   v
17. Metabase
   |
   v
18. LangChain
   |
   v
19. FAISS
   |
   v
20. Local LLM
   |
   v
21. RAG
   |
   v
22. AI Assistant
   |
   v
23. AI Agent
   |
   v
24. GitHub Actions
   |
   v
25. Documentation

69. Do Not Build Everything at Once
The project is intentionally large.

Do NOT immediately install and configure:

Kafka
Spark
Kubernetes
Terraform
Redis
Elasticsearch
MLflow
Prometheus
Grafana
Multiple LLMs

First build a working system.

Then add technologies only when there is a genuine engineering reason.

70. GitHub Documentation
The GitHub repository should contain:

README.md
PROJECT_SPECIFICATION.md
docs/
architecture/

The README should be recruiter-friendly.

The detailed technical information should live in the docs/ directory.

71. README Structure
The final README should contain:

# DataGuard AI

## Overview

## Problem Statement

## Features

## Architecture

## Technology Stack

## Data Flow

## API Documentation

## Database Design

## Data Quality

## Migration Validation

## Data Engineering Pipeline

## AI Assistant

## Testing

## CI/CD

## Screenshots

## Demo

## Local Setup

## Project Structure

## Future Improvements

72. Architecture Diagrams to Create
Create at least four diagrams.

Diagram 1 — System Architecture
Shows:

Spring Boot
Python
PostgreSQL
MySQL
Airflow
MinIO
dbt
Metabase
RAG
FAISS
LLM

Diagram 2 — Data Flow
Shows:

Source
  |
  v
Ingestion
  |
  v
Raw Storage
  |
  v
Validation
  |
  v
Transformation
  |
  v
Warehouse
  |
  v
Analytics

Diagram 3 — Database ER Diagram
Shows:

Customer
   |
Order
   |
Order Item
   |
Product

Order
   |
Payment

Diagram 4 — AI Flow
Shows:

Documents
   |
Chunking
   |
Embeddings
   |
FAISS
   |
Retriever
   |
Local LLM
   |
AI Response

73. GitHub Screenshots
The repository should eventually contain screenshots of:

[ ] Swagger UI
[ ] API response
[ ] Karate report
[ ] Data quality report
[ ] Migration report
[ ] Airflow DAG
[ ] Airflow successful run
[ ] dbt models
[ ] Metabase dashboard
[ ] AI assistant
[ ] GitHub Actions
[ ] Docker containers

74. Demo Video
Create a short demo video.

Recommended duration:

5–8 minutes

Suggested flow:

00:00 - Project introduction
00:30 - Architecture
01:00 - Spring Boot APIs
02:00 - Karate automation
03:00 - Database migration validation
04:00 - Data pipeline
05:00 - Metabase dashboard
06:00 - AI assistant
07:00 - CI/CD

75. GitHub Commit Strategy
Use meaningful commits.

Examples:

feat: initialize spring boot backend

feat: add customer api

feat: add product api

feat: add order api

feat: add postgres integration

test: add customer service unit tests

test: add karate customer tests

feat: add mysql migration module

feat: add data quality engine

feat: add airflow customer pipeline

feat: add dbt staging models

feat: add metabase analytics documentation

feat: add rag document ingestion

feat: add ai root cause analysis

ci: add github actions pipeline

docs: add architecture documentation

Avoid:

update
changes
final
final2
latest
done
test

76. GitHub Repository Description
Use:

AI-powered data engineering platform for REST API automation, data quality, database migration validation, pipelines, RAG-based root-cause analysis, and CI/CD.

77. GitHub Topics
Recommended topics:

java
spring-boot
python
data-engineering
data-quality
data-migration
api-automation
karate
postgresql
mysql
airflow
dbt
docker
rag
langchain
faiss
generative-ai
llm
ai-agents
github-actions

78. Resume Project Entry
After the project is genuinely implemented, use:

DataGuard AI — AI-Powered Data Quality & Migration Validation Platform
• Designed and developed a locally hosted engineering platform using Java, Spring Boot, Python, PostgreSQL, MySQL, Airflow, dbt, and Docker for REST API validation, data-quality monitoring, and database migration verification.

• Implemented automated source-to-target validation for schema, record counts, duplicates, NULL constraints, referential integrity, data types, and business rules across database migrations.

• Developed automated REST API validation using Karate Framework covering positive, negative, boundary, schema, and business-rule scenarios.

• Built an AI-assisted engineering workflow using RAG, FAISS, and a local LLM to analyze pipeline failures, explain data-quality issues, generate API test scenarios, and assist with SQL-based data exploration.

• Integrated unit, API, data-quality, transformation, and CI/CD testing using JUnit, Pytest, Karate, dbt, Docker, and GitHub Actions.

Only use statements that are actually implemented.

79. Skills Demonstrated
This project can demonstrate:

Java
Spring Boot
REST APIs
Backend Development
Python
SQL
PostgreSQL
MySQL
Database Design
Database Migration
Data Quality
Data Validation
Data Engineering
Airflow
dbt
MinIO
Docker
GitHub Actions
Karate
JUnit
Mockito
Pytest
LangChain
RAG
FAISS
Generative AI
LLM Applications
AI Agents
API Automation
CI/CD
Analytics
Metabase

80. Interview Topics Covered
This project should prepare you to discuss:

Java
OOP
Collections
Exception Handling
Streams
Interfaces
Dependency Injection
Design Patterns

Spring Boot
REST APIs
Controllers
Services
Repositories
DTOs
Validation
Exception Handling
JPA
Hibernate

Databases
Primary Keys
Foreign Keys
Indexes
Joins
Transactions
Normalization
Query Optimization

Data Engineering
ETL
ELT
Data Quality
Data Validation
Batch Processing
Pipeline Orchestration
Data Warehousing
Dimensional Modeling

API Automation
API Testing
Contract Testing
Schema Validation
Negative Testing
Boundary Testing
Karate

AI
Embeddings
Vector Databases
RAG
Chunking
Retrieval
Prompt Engineering
LLMs
AI Agents
Tool Calling

DevOps
Docker
CI/CD
GitHub Actions
Environment Variables
Testing Pipelines

81. Definition of Done
The project should not be considered complete until the following work:

Backend
 REST APIs implemented
 DTOs implemented
 Validation implemented
 Exception handling implemented
 Database integration implemented
 Swagger documentation available
 Unit tests available
API Automation
 Positive tests
 Negative tests
 Boundary tests
 Schema validation
 Business-rule tests
 Test report
Data Quality
 Schema validation
 NULL validation
 Duplicate validation
 Type validation
 Referential integrity
 Business rules
 Quality score
Migration
 MySQL source
 PostgreSQL target
 Schema comparison
 Record comparison
 Data validation
 Migration report
Data Engineering
 Python ingestion
 MinIO storage
 Airflow DAG
 Data validation
 PostgreSQL loading
 dbt models
 dbt tests
Analytics
 Revenue dashboard
 Customer dashboard
 Product dashboard
 Data quality dashboard
 Pipeline dashboard
AI
 Document ingestion
 Embeddings
 FAISS
 RAG
 Local LLM
 Root-cause analysis
 Test generation
 Natural-language SQL
DevOps
 Docker Compose
 GitHub Actions
 Automated tests
 Docker build
 Environment configuration
Documentation
 README
 Architecture diagram
 ER diagram
 Data-flow diagram
 API documentation
 Setup documentation
 Screenshots
 Demo video
82. Final Project Vision
The completed platform should demonstrate:

                    DATAGUARD AI

                         |
        +----------------+----------------+
        |                                 |
        v                                 v
   SOFTWARE ENGINEERING             DATA ENGINEERING
        |                                 |
        v                                 v
 Java / Spring Boot                 Python
 REST APIs                          Airflow
 JPA                                dbt
 Testing                            MinIO
 Karate                             PostgreSQL
        |                                 |
        +----------------+----------------+
                         |
                         v
                  DATA VALIDATION
                         |
                         v
                 MIGRATION VALIDATION
                         |
                         v
                     ANALYTICS
                         |
                         v
                    METABASE
                         |
                         v
                   AI ENGINE
                         |
                         v
                  RAG + FAISS
                         |
                         v
                    LOCAL LLM
                         |
                         v
                 AI ENGINEERING
                    ASSISTANT
                         |
        +----------------+----------------+
        |                |                |
        v                v                v
   Root Cause       Test Generation    SQL Analysis

83. Final Objective
The project should allow a recruiter or interviewer to see that the developer can:

Build APIs
    +
Design databases
    +
Write Java
    +
Write Python
    +
Automate APIs
    +
Validate data
    +
Validate migrations
    +
Build data pipelines
    +
Transform data
    +
Build analytics
    +
Test software
    +
Use AI meaningfully
    +
Build RAG systems
    +
Build AI agents
    +
Containerize applications
    +
Implement CI/CD
    +
Document engineering systems

The goal is NOT to demonstrate the largest possible number of technologies.

The goal is to demonstrate the ability to design and build a:

complete + reliable + testable + data-driven + AI-assisted engineering platform.

84. Recommended First Milestone
Do not start with Airflow, dbt, RAG, FAISS, or AI agents.

Start with:

Java
   |
   v
Spring Boot
   |
   v
PostgreSQL
   |
   v
Customer API
   |
   v
JUnit
   |
   v
Swagger

Once this works:

Spring Boot
      |
      v
Karate
      |
      v
API Automation

Then:

MySQL
   |
   v
Migration
   |
   v
PostgreSQL
   |
   v
Migration Validation

Then:

Python
   |
   v
Data Quality
   |
   v
Airflow
   |
   v
MinIO
   |
   v
dbt
   |
   v
Metabase

Finally:

Logs
+
Schemas
+
Reports
+
Documentation
      |
      v
     RAG
      |
      v
    FAISS
      |
      v
  Local LLM
      |
      v
DataGuard AI

This incremental approach ensures that every component is understandable, testable, and explainable during interviews.

85. Project Success Criteria
The project is successful when a recruiter can open the GitHub repository and understand within a few minutes:

What problem the project solves.
Why the architecture was designed this way.
How data moves through the system.
How APIs are developed.
How APIs are tested.
How migration is validated.
How data quality is measured.
How pipelines are orchestrated.
How analytics are generated.
How AI assists engineers.
How everything is tested.
How everything runs locally.
How CI/CD validates the project.
The project should look like an engineering system rather than a collection of unrelated tutorials.

86. Project Name
DataGuard AI
Full Name
DataGuard AI — AI-Powered Data Quality, API Automation, Data Migration & Engineering Intelligence Platform

Short Description
A locally hosted platform for API automation, data quality, database migration validation, data engineering pipelines, analytics, and AI-powered engineering assistance.

Repository Name
dataguard-ai

Recommended GitHub Description
AI-powered data engineering platform for REST API automation, data quality, database migration validation, pipelines, RAG-based root-cause analysis, analytics, and CI/CD.
