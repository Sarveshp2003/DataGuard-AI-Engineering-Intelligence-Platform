"""
RAG System for DataGuard AI
- Index dbt documentation, PostgreSQL schema, and Airflow logs
- Retrieve relevant context for LLM queries
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Union
import numpy as np

try:
    import faiss
except ImportError:
    faiss = None

try:
    from langchain.text_splitter import CharacterTextSplitter
    from langchain.embeddings import OllamaEmbeddings
    from langchain.vectorstores import FAISS
    from langchain.schema import Document
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    print("Warning: LangChain not installed. Install: pip install langchain")


class RAGSystem:
    """Retrieval-Augmented Generation system for DataGuard"""

    def __init__(self, persist_dir: str = "/tmp/dataguard_rag"):
        self.persist_dir = persist_dir
        self.vector_store = None
        self.embeddings = None
        self.documents = []

    def initialize_embeddings(self, ollama_host: str = "http://localhost:11434"):
        """Initialize Ollama embeddings"""
        if not faiss or not LANGCHAIN_AVAILABLE:
            print("FAISS/LangChain not available - running in compatibility mode")
            return False
        
        try:
            self.embeddings = OllamaEmbeddings(
                base_url=ollama_host,
                model="qwen2.5:7b"
            )
            print(f"[OK] Embeddings initialized (Ollama at {ollama_host})")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to initialize embeddings: {e}")
            return False

    def extract_dbt_docs(self, dbt_project_path: str = None) -> List:
        """Extract documentation from dbt project"""
        if not dbt_project_path:
            dbt_project_path = Path(__file__).resolve().parents[3] / "data-engineering" / "dbt" / "dataguard"
        
        docs = []
        dbt_path = Path(dbt_project_path)
        
        if not dbt_path.exists():
            return docs
        
        if not LANGCHAIN_AVAILABLE:
            return docs
        
        # Index dbt models
        models_dir = dbt_path / "models"
        if models_dir.exists():
            for sql_file in models_dir.rglob("*.sql"):
                content = sql_file.read_text()
                docs.append(Document(
                    page_content=f"dbt Model: {sql_file.stem}\n\n{content}",
                    metadata={"source": f"dbt_model:{sql_file.stem}", "type": "dbt_model"}
                ))
        
        # Index dbt YAML (descriptions, tests)
        yaml_files = list(dbt_path.rglob("*.yml")) + list(dbt_path.rglob("*.yaml"))
        for yaml_file in yaml_files:
            content = yaml_file.read_text()
            docs.append(Document(
                page_content=f"dbt Config: {yaml_file.name}\n\n{content}",
                metadata={"source": f"dbt_config:{yaml_file.name}", "type": "dbt_config"}
            ))
        
        print(f"[OK] Extracted {len(docs)} dbt documentation items")
        return docs

    def extract_schema_docs(self, db_host: str = "localhost", db_name: str = "dataguard", 
                          db_user: str = "dataguard", db_password: str = "dataguard123") -> List:
        """Extract PostgreSQL schema documentation"""
        if not LANGCHAIN_AVAILABLE:
            print("LangChain not available - skipping schema extraction")
            return []
        
        try:
            import psycopg
        except ImportError:
            print("psycopg not available - skipping schema extraction")
            return []
        
        docs = []
        try:
            conn = psycopg.connect(
                host=db_host,
                port=5432,
                dbname=db_name,
                user=db_user,
                password=db_password
            )
            cursor = conn.cursor()
            
            # Get all tables and columns
            cursor.execute("""
                SELECT table_name, column_name, data_type, is_nullable
                FROM information_schema.columns
                WHERE table_schema = 'public'
                ORDER BY table_name, ordinal_position
            """)
            
            tables_info = {}
            for table_name, col_name, data_type, is_nullable in cursor.fetchall():
                if table_name not in tables_info:
                    tables_info[table_name] = []
                tables_info[table_name].append({
                    "column": col_name,
                    "type": data_type,
                    "nullable": is_nullable == 'YES'
                })
            
            # Create schema documentation
            for table_name, columns in tables_info.items():
                schema_text = f"Table: {table_name}\n\nColumns:\n"
                for col in columns:
                    nullable = "NULLABLE" if col["nullable"] else "NOT NULL"
                    schema_text += f"  - {col['column']} ({col['type']}) {nullable}\n"
                
                docs.append(Document(
                    page_content=schema_text,
                    metadata={"source": f"schema:{table_name}", "type": "schema", "table": table_name}
                ))
            
            conn.close()
            print(f"[OK] Extracted schema for {len(tables_info)} tables")
        except Exception as e:
            print(f"[ERROR] Failed to extract schema: {e}")
        
        return docs

    def extract_airflow_logs(self, logs_dir: str = None) -> List:
        """Extract Airflow DAG logs"""
        if not LANGCHAIN_AVAILABLE:
            return []
        
        if not logs_dir:
            logs_dir = Path(__file__).resolve().parents[4] / "airflow" / "logs"
        
        docs = []
        logs_path = Path(logs_dir)
        
        if not logs_path.exists():
            return docs
        
        # Get recent log files
        for log_file in list(logs_path.rglob("*.log"))[-20:]:  # Last 20 logs
            try:
                content = log_file.read_text()[-2000:]  # Last 2000 chars
                docs.append(Document(
                    page_content=f"Airflow Log: {log_file.name}\n\n{content}",
                    metadata={"source": f"airflow_log:{log_file.name}", "type": "airflow_log"}
                ))
            except:
                pass
        
        print(f"[OK] Extracted {len(docs)} Airflow logs")
        return docs

    def build_index(self, ollama_host: str = "http://localhost:11434") -> bool:
        """Build FAISS vector index from all documents"""
        if not faiss:
            print("FAISS not available - skipping index build")
            return False
        
        # Initialize embeddings
        if not self.initialize_embeddings(ollama_host):
            return False
        
        # Extract all documents
        print("\n[DOCS] Extracting documentation...")
        all_docs = []
        all_docs.extend(self.extract_dbt_docs())
        all_docs.extend(self.extract_schema_docs())
        all_docs.extend(self.extract_airflow_logs())
        
        if not all_docs:
            print("No documents found to index")
            return False
        
        self.documents = all_docs
        
        # Split documents into chunks
        print("\n✂️  Chunking documents...")
        text_splitter = CharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )
        chunks = []
        for doc in all_docs:
            split_text = text_splitter.split_text(doc.page_content)
            for text in split_text:
                chunks.append(Document(page_content=text, metadata=doc.metadata))
        
        print(f"[OK] Created {len(chunks)} chunks")
        
        # Create FAISS vector store
        print("\n[SEARCH] Building FAISS index...")
        try:
            self.vector_store = FAISS.from_documents(chunks, self.embeddings)
            print(f"[OK] FAISS index built with {len(chunks)} vectors")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to build FAISS index: {e}")
            return False

    def retrieve(self, query: str, k: int = 5) -> List[Dict]:
        """Retrieve top-k most relevant documents"""
        if not self.vector_store:
            print("Vector store not initialized")
            return []
        
        try:
            results = self.vector_store.similarity_search_with_score(query, k=k)
            retrieved = []
            for doc, score in results:
                retrieved.append({
                    "content": doc.page_content,
                    "source": doc.metadata.get("source", "unknown"),
                    "type": doc.metadata.get("type", "unknown"),
                    "relevance_score": float(score)
                })
            return retrieved
        except Exception as e:
            print(f"[ERROR] Retrieval failed: {e}")
            return []

    def get_context_for_prompt(self, query: str, k: int = 3) -> str:
        """Build context string for LLM prompt"""
        retrieved = self.retrieve(query, k=k)
        
        if not retrieved:
            return ""
        
        context = "# Retrieved Context\n\n"
        for i, item in enumerate(retrieved, 1):
            context += f"## Document {i} (Source: {item['source']})\n"
            context += f"Relevance: {item['relevance_score']:.3f}\n"
            context += f"{item['content'][:500]}...\n\n"
        
        return context


def main():
    """Demo RAG system"""
    print("=" * 60)
    print("DataGuard AI - RAG System Demo")
    print("=" * 60)
    
    rag = RAGSystem()
    
    # Build index
    if not rag.build_index():
        print("Failed to build RAG index")
        return
    
    # Example queries
    queries = [
        "What tables exist in the database?",
        "How are customers defined in dbt?",
        "What data quality checks are in place?",
    ]
    
    print("\n" + "=" * 60)
    print("Testing Retrieval")
    print("=" * 60)
    
    for query in queries:
        print(f"\n[SEARCH] Query: {query}")
        context = rag.get_context_for_prompt(query)
        if context:
            print(f"[OK] Retrieved {len(context)} chars of context")
            print(context[:300] + "...")
        else:
            print("[ERROR] No results found")


if __name__ == "__main__":
    main()
