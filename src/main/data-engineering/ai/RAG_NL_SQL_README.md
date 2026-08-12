# DataGuard AI - RAG + Natural Language SQL

## Overview

This module implements a powerful **Retrieval-Augmented Generation (RAG)** system combined with **Natural Language to SQL (NL SQL)** generation for the DataGuard AI platform.

**What It Does:**
- 🧠 **RAG System**: Indexes dbt models, PostgreSQL schema, and Airflow logs for context-aware AI responses
- 🤖 **NL SQL Generator**: Converts natural language questions to executable SQL queries
- 🌐 **REST API**: Flask service exposing RAG + NL SQL as HTTP endpoints
- 💻 **Web UI**: Interactive query assistant interface

## Architecture

```
User Question
    ↓
┌─────────────────────────────┐
│  RAG System                 │
│  - FAISS Vector Index       │
│  - Semantic Search          │
│  - Context Retrieval        │
└────────────┬────────────────┘
             ↓
┌─────────────────────────────┐
│  NL SQL Generator           │
│  - Query Understanding      │
│  - SQL Generation (LLM)     │
│  - Validation               │
│  - Execution                │
└────────────┬────────────────┘
             ↓
         Results
```

## Components

### 1. **rag_system.py**
Builds and manages the FAISS vector index.

**Features:**
- Indexes dbt documentation (SQL models, YAML configs)
- Indexes PostgreSQL schema (tables, columns, types)
- Indexes Airflow logs (DAG runs, task failures)
- Semantic search using Ollama embeddings

**Usage:**
```python
from rag_system import RAGSystem

rag = RAGSystem()
rag.build_index()  # Builds FAISS index

# Retrieve relevant documents
results = rag.retrieve("Show me customer data", k=5)

# Get context for LLM prompt
context = rag.get_context_for_prompt("customer orders")
```

### 2. **nl_sql_generator.py**
Generates SQL queries from natural language.

**Features:**
- Loads PostgreSQL schema
- Uses LLM (Ollama qwen2.5:7b) to generate SQL
- Validates SQL safety (no destructive commands)
- Executes queries and returns results

**Usage:**
```python
from nl_sql_generator import NLSQLGenerator

generator = NLSQLGenerator()

# End-to-end: NL → SQL → Execute → Results
result = generator.query("Show top 5 customers by order count")

# Or just generate SQL
sql = generator.generate_sql("What is total revenue?")
```

### 3. **query_assistant_service.py**
Flask REST API exposing RAG + NL SQL.

**Endpoints:**
- `GET /health` - Health check
- `POST /query` - Process natural language query
- `POST /query/preview` - Preview generated SQL
- `POST /rag/retrieve` - RAG retrieval
- `GET /examples` - Get example queries

### 4. **query-assistant.html**
Interactive web UI for query assistant.

**Features:**
- Natural language input
- Example queries
- SQL preview
- Result table display
- Real-time processing

## Installation

### Dependencies

```bash
pip install flask langchain faiss-cpu psycopg2-binary
```

### Ollama Setup

Ensure Ollama is running with the qwen2.5:7b model:

```bash
ollama pull qwen2.5:7b
ollama serve  # Default: http://localhost:11434
```

### Database Setup

Ensure PostgreSQL is running with DataGuard schema:

```bash
docker-compose up postgres
```

## Usage

### Option 1: Start Flask Service

```bash
cd src/main/data-engineering/ai
python query_assistant_service.py --port=9999

# Service starts on http://localhost:9999
# Health check: curl http://localhost:9999/health
```

### Option 2: Use in Python

```python
from nl_sql_generator import NLSQLGenerator
from rag_system import RAGSystem

# Initialize
rag = RAGSystem()
rag.build_index()

generator = NLSQLGenerator(rag_system=rag)

# Query
result = generator.query("Show me top customers")
print(f"SQL: {result['sql']}")
print(f"Results: {result['results']}")
```

### Option 3: REST API

```bash
# Query endpoint
curl -X POST http://localhost:9999/query \
  -H "Content-Type: application/json" \
  -d '{"question": "Show me customers"}'

# Response:
{
  "nl_query": "Show me customers",
  "sql": "SELECT * FROM customers LIMIT 10",
  "error": null,
  "results": [...],
  "row_count": 5,
  "columns": ["id", "first_name", "last_name", "email", ...]
}
```

## Example Queries

The system supports natural language questions like:

```
1. "Show me all customers"
   → SELECT * FROM customers LIMIT 10

2. "What is the total revenue from orders?"
   → SELECT SUM(o.total_amount) as total_revenue FROM orders o

3. "Show me top 5 customers by order count"
   → SELECT c.id, c.first_name, COUNT(o.id) as order_count
     FROM customers c
     JOIN orders o ON c.id = o.customer_id
     GROUP BY c.id
     ORDER BY order_count DESC
     LIMIT 5

4. "Which products have been ordered more than 2 times?"
   → SELECT p.product_name, COUNT(oi.id) as order_count
     FROM products p
     JOIN order_items oi ON p.id = oi.product_id
     GROUP BY p.id
     HAVING COUNT(oi.id) > 2

5. "Show payment trends by month"
   → SELECT DATE_TRUNC('month', p.payment_date) as month,
            SUM(p.amount) as total_payments
     FROM payments p
     GROUP BY DATE_TRUNC('month', p.payment_date)
     ORDER BY month DESC
```

## Architecture Details

### RAG System

1. **Document Extraction**
   - Parses dbt models (SQL files, YAML descriptions)
   - Queries PostgreSQL information_schema
   - Reads Airflow logs

2. **Chunking**
   - Splits documents into 1000-char chunks with 100-char overlap
   - Maintains metadata (source, type, table)

3. **Embedding**
   - Uses Ollama embeddings with qwen2.5:7b model
   - Generates vector representations

4. **Indexing**
   - Stores vectors in FAISS index
   - Supports similarity search

5. **Retrieval**
   - Finds top-k most relevant documents
   - Returns ranked results with scores

### NL SQL Generation

1. **Prompt Building**
   - Includes retrieved RAG context
   - Adds schema documentation
   - Specifies output format

2. **SQL Generation**
   - LLM (Ollama qwen2.5:7b) generates SQL
   - Uses few-shot examples in prompt

3. **Validation**
   - Checks SQL syntax
   - Forbids destructive commands (DROP, DELETE, ALTER, etc.)
   - Verifies table/column existence

4. **Execution**
   - Connects to PostgreSQL
   - Auto-adds LIMIT 100 for safety
   - Returns results as JSON

## Performance

- **RAG Indexing**: ~5-10 seconds (first run)
- **Query Generation**: ~2-5 seconds (Ollama inference)
- **SQL Execution**: <1 second (simple queries)
- **Total E2E**: ~5-10 seconds

## Limitations & Safeguards

⚠️ **Safety Features:**
- Only SELECT and WITH queries allowed
- Destructive commands (DROP, DELETE, UPDATE, ALTER) forbidden
- LIMIT 100 auto-added to prevent large result sets
- SQL syntax validation before execution
- Connection to read-only database user recommended

⚠️ **LLM Limitations:**
- May generate incorrect SQL for complex queries
- Requires well-documented schema for best results
- Cannot infer business logic from table names alone

## Troubleshooting

### Ollama not available
```
Error: Failed to initialize embeddings
Solution: Start Ollama: ollama serve
```

### FAISS build fails
```
Error: FAISS not available
Solution: pip install faiss-cpu
```

### PostgreSQL connection fails
```
Error: Failed to load schema
Solution: Check PostgreSQL is running and connection string is correct
```

### LLM generates incorrect SQL
```
Solution: Improve prompt with better schema documentation or examples
```

## Future Enhancements

- [ ] Support for more complex query patterns
- [ ] Query result caching
- [ ] User feedback loop for SQL quality
- [ ] Integration with dbt test runs for context
- [ ] Multi-step query reasoning
- [ ] Natural language result interpretation

## Resume Value

This implementation demonstrates:

✅ **Vector Databases** - FAISS indexing and similarity search  
✅ **RAG Patterns** - Production-ready retrieval-augmented generation  
✅ **LLM Integration** - Ollama integration and prompt engineering  
✅ **NLP** - Entity extraction and query understanding  
✅ **SQL Generation** - Dynamic query building  
✅ **REST APIs** - Flask service design  
✅ **Full-Stack Integration** - Python + Java/Spring Boot  
✅ **Production Safety** - Validation, error handling, safeguards  

## References

- FAISS: https://github.com/facebookresearch/faiss
- LangChain: https://python.langchain.com/
- Ollama: https://ollama.ai/
- RAG Pattern: https://arxiv.org/abs/2005.11401
