"""
Natural Language to SQL Generator
- Parse natural language queries
- Generate SQL using Ollama LLM + RAG
- Validate and execute queries
"""

import re
import json
import sys
from typing import Dict, List, Tuple
from pathlib import Path

try:
    import psycopg
except ImportError:
    psycopg = None

# Handle both package and direct execution imports
try:
    from .ollama_client import ask_ollama
    from .rag_system import RAGSystem
except ImportError:
    # When run directly, use absolute imports
    from ollama_client import ask_ollama
    from rag_system import RAGSystem


class NLSQLGenerator:
    """Generate SQL from natural language queries"""

    def __init__(self, db_host: str = "localhost", db_name: str = "dataguard", 
                 db_user: str = "dataguard", db_password: str = "dataguard123",
                 rag_system: RAGSystem = None, ollama_host: str = "http://localhost:11434"):
        self.db_host = db_host
        self.db_name = db_name
        self.db_user = db_user
        self.db_password = db_password
        self.ollama_host = ollama_host
        
        self.rag_system = rag_system or RAGSystem()
        self.schema_info = {}
        self.load_schema()

    def load_schema(self):
        """Load database schema information"""
        if not psycopg:
            print("psycopg not available")
            return
        
        try:
            conn = psycopg.connect(
                host=self.db_host,
                port=5432,
                dbname=self.db_name,
                user=self.db_user,
                password=self.db_password
            )
            cursor = conn.cursor()
            
            # Get all tables and columns
            cursor.execute("""
                SELECT table_name, column_name, data_type
                FROM information_schema.columns
                WHERE table_schema = 'public'
                ORDER BY table_name, ordinal_position
            """)
            
            for table_name, col_name, data_type in cursor.fetchall():
                if table_name not in self.schema_info:
                    self.schema_info[table_name] = []
                self.schema_info[table_name].append(col_name)
            
            conn.close()
            print(f"[OK] Loaded schema for {len(self.schema_info)} tables")
        except Exception as e:
            print(f"[ERROR] Failed to load schema: {e}")

    def build_prompt(self, nl_query: str) -> str:
        """Build LLM prompt with context"""
        # Get RAG context
        context = self.rag_system.get_context_for_prompt(nl_query)
        
        # Build schema documentation
        schema_doc = "# Available Tables\n\n"
        for table, columns in self.schema_info.items():
            schema_doc += f"## {table}\n"
            schema_doc += f"Columns: {', '.join(columns)}\n\n"
        
        prompt = f"""You are a PostgreSQL SQL expert. Generate a single SQL query based on the user question.

IMPORTANT RULES:
- Only return the SQL query, nothing else
- Use table and column names exactly as specified
- Use standard PostgreSQL syntax
- Do NOT add explanations or comments
- Return ONLY the SQL query

Database Schema:
{schema_doc}

Retrieved Context:
{context}

User Question: {nl_query}

SQL Query:"""
        
        return prompt

    def generate_sql(self, nl_query: str) -> str:
        """Generate SQL from natural language query"""
        prompt = self.build_prompt(nl_query)
        
        try:
            sql = ask_ollama(prompt)
            # Clean up response
            sql = sql.strip()
            if sql.startswith("```"):
                sql = sql.split("```")[1].strip()
            if sql.startswith("sql"):
                sql = sql[3:].strip()
            return sql
        except Exception as e:
            print(f"[ERROR] Failed to generate SQL: {e}")
            return ""

    def validate_sql(self, sql: str) -> Tuple[bool, str]:
        """Validate SQL query"""
        if not sql:
            return False, "Empty SQL query"
        
        # Basic checks
        sql_upper = sql.upper().strip()
        
        # Only allow SELECT, WITH queries
        if not (sql_upper.startswith("SELECT") or sql_upper.startswith("WITH")):
            return False, "Only SELECT and WITH queries allowed"
        
        # Forbid dangerous commands
        forbidden = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "CREATE", "TRUNCATE"]
        for cmd in forbidden:
            if cmd in sql_upper:
                return False, f"Query contains forbidden command: {cmd}"
        
        # Try parsing with SQLAlchemy
        try:
            from sqlalchemy import text
            text(sql)
            return True, "SQL is valid"
        except Exception as e:
            return False, f"SQL syntax error: {str(e)}"

    def execute_sql(self, sql: str, limit: int = 100) -> Dict:
        """Execute SQL query and return results"""
        if not psycopg:
            return {"error": "psycopg not available", "rows": []}
        
        # Validate
        is_valid, message = self.validate_sql(sql)
        if not is_valid:
            return {"error": message, "rows": []}
        
        try:
            conn = psycopg.connect(
                host=self.db_host,
                port=5432,
                dbname=self.db_name,
                user=self.db_user,
                password=self.db_password
            )
            cursor = conn.cursor()
            
            # Add LIMIT if not present
            if "LIMIT" not in sql.upper():
                sql += f" LIMIT {limit}"
            
            cursor.execute(sql)
            
            # Get column names
            columns = [desc.name for desc in cursor.description] if cursor.description else []
            
            # Fetch results
            rows = cursor.fetchall()
            rows_list = [dict(zip(columns, row)) for row in rows]
            
            conn.close()
            
            return {
                "rows": rows_list,
                "row_count": len(rows_list),
                "columns": columns,
                "error": None
            }
        except Exception as e:
            return {"error": str(e), "rows": []}

    def query(self, nl_query: str) -> Dict:
        """End-to-end: NL → SQL → Execute → Results"""
        print(f"\n[AI] Processing query: {nl_query}")
        
        # Generate SQL
        print("  Generating SQL...")
        sql = self.generate_sql(nl_query)
        if not sql:
            return {
                "nl_query": nl_query,
                "sql": "",
                "error": "Failed to generate SQL",
                "results": []
            }
        
        print(f"  SQL: {sql[:100]}...")
        
        # Validate SQL
        print("  Validating SQL...")
        is_valid, message = self.validate_sql(sql)
        if not is_valid:
            return {
                "nl_query": nl_query,
                "sql": sql,
                "error": f"Validation failed: {message}",
                "results": []
            }
        
        # Execute SQL
        print("  Executing SQL...")
        result = self.execute_sql(sql)
        
        if result.get("error"):
            return {
                "nl_query": nl_query,
                "sql": sql,
                "error": result["error"],
                "results": []
            }
        
        return {
            "nl_query": nl_query,
            "sql": sql,
            "error": None,
            "results": result["rows"],
            "row_count": result["row_count"],
            "columns": result["columns"]
        }


def main():
    """Demo NL SQL generator"""
    print("=" * 60)
    print("DataGuard AI - Natural Language SQL Demo")
    print("=" * 60)
    
    # Initialize RAG
    print("\n[DOCS] Initializing RAG system...")
    rag = RAGSystem()
    if not rag.build_index():
        print("Warning: RAG system not available")
    
    # Initialize generator
    generator = NLSQLGenerator(rag_system=rag)
    
    # Example queries
    queries = [
        "Show me all customers",
        "What is the total revenue from orders?",
        "Which products have been ordered?",
        "Show me top 5 customers by order count",
    ]
    
    print("\n" + "=" * 60)
    print("Testing Query Generation")
    print("=" * 60)
    
    for query in queries:
        result = generator.query(query)
        print(f"\n[OK] Query: {query}")
        print(f"  SQL: {result['sql'][:80]}...")
        if result['error']:
            print(f"  Error: {result['error']}")
        else:
            print(f"  Results: {result['row_count']} rows")
            if result['results']:
                print(f"  Sample: {result['results'][0]}")


if __name__ == "__main__":
    main()
