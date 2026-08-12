"""
DataGuard AI - Query Assistant Service
REST API for RAG + NL SQL generation

Run with: python query_assistant_service.py
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime

# Add parent directories to path for imports
sys.path.insert(0, str(Path(__file__).parent))

try:
    from flask import Flask, request, jsonify
    HAS_FLASK = True
except ImportError:
    HAS_FLASK = False
    print("Flask not installed. Install: pip install flask")

from rag_system import RAGSystem
from nl_sql_generator import NLSQLGenerator


class QueryAssistantService:
    """Query Assistant Service combining RAG + NL SQL"""
    
    def __init__(self):
        self.app = Flask(__name__) if HAS_FLASK else None
        self.rag_system = RAGSystem()
        self.nl_sql_generator = None
        self.initialize()
    
    def initialize(self):
        """Initialize the service"""
        print("=" * 60)
        print("DataGuard AI - Query Assistant Service")
        print("=" * 60)
        
        # Initialize RAG system
        print("\n[RAG] Initializing RAG system...")
        if not self.rag_system.build_index():
            print("[RAG] RAG system initialization failed - will use fallback mode")
        else:
            print("[RAG] RAG system ready")
        
        # Initialize NL SQL generator
        print("\n[NL-SQL] Initializing NL SQL generator...")
        try:
            self.nl_sql_generator = NLSQLGenerator(rag_system=self.rag_system)
            print("[NL-SQL] NL SQL generator ready")
        except Exception as e:
            print(f"[NL-SQL] Failed to initialize NL SQL generator: {e}")
        
        # Setup Flask routes
        if self.app:
            self.setup_routes()
    
    def setup_routes(self):
        """Setup Flask routes"""
        
        @self.app.route("/health", methods=["GET"])
        def health():
            """Health check endpoint"""
            return jsonify({
                "status": "healthy",
                "service": "DataGuard AI Query Assistant",
                "timestamp": datetime.now().isoformat(),
                "rag_ready": self.rag_system.vector_store is not None,
                "nl_sql_ready": self.nl_sql_generator is not None
            })
        
        @self.app.route("/query", methods=["POST"])
        def query():
            """Main query endpoint"""
            try:
                data = request.get_json()
                nl_question = data.get("question", "")
                
                if not nl_question:
                    return jsonify({
                        "error": "Question is required",
                        "status": "error"
                    }), 400
                
                # Process query
                result = self.process_query(nl_question)
                return jsonify(result)
            
            except Exception as e:
                return jsonify({
                    "error": str(e),
                    "status": "error"
                }), 500
        
        @self.app.route("/query/preview", methods=["POST"])
        def query_preview():
            """Preview generated SQL without executing"""
            try:
                data = request.get_json()
                nl_question = data.get("question", "")
                
                if not self.nl_sql_generator:
                    return jsonify({
                        "error": "NL SQL generator not initialized",
                        "status": "error"
                    }), 500
                
                sql = self.nl_sql_generator.generate_sql(nl_question)
                is_valid, validation_msg = self.nl_sql_generator.validate_sql(sql)
                
                return jsonify({
                    "question": nl_question,
                    "sql": sql,
                    "valid": is_valid,
                    "validation_message": validation_msg,
                    "status": "success"
                })
            
            except Exception as e:
                return jsonify({
                    "error": str(e),
                    "status": "error"
                }), 500
        
        @self.app.route("/rag/retrieve", methods=["POST"])
        def rag_retrieve():
            """RAG retrieval endpoint"""
            try:
                data = request.get_json()
                query_text = data.get("query", "")
                k = data.get("k", 5)
                
                if not query_text:
                    return jsonify({
                        "error": "Query is required",
                        "status": "error"
                    }), 400
                
                results = self.rag_system.retrieve(query_text, k=k)
                
                return jsonify({
                    "query": query_text,
                    "results": results,
                    "result_count": len(results),
                    "status": "success"
                })
            
            except Exception as e:
                return jsonify({
                    "error": str(e),
                    "status": "error"
                }), 500
        
        @self.app.route("/examples", methods=["GET"])
        def examples():
            """Return example queries"""
            return jsonify({
                "examples": [
                    {
                        "question": "Show me all customers",
                        "description": "Simple SELECT query"
                    },
                    {
                        "question": "What is the total revenue from orders?",
                        "description": "Aggregation with SUM"
                    },
                    {
                        "question": "Show me top 5 customers by order count",
                        "description": "GROUP BY with ORDER BY"
                    },
                    {
                        "question": "Which products have been ordered more than 2 times?",
                        "description": "JOIN with HAVING clause"
                    },
                    {
                        "question": "Show payment trends by month",
                        "description": "Date grouping query"
                    }
                ],
                "status": "success"
            })
    
    def process_query(self, nl_question: str) -> dict:
        """Process a natural language question"""
        if not self.nl_sql_generator:
            return {
                "error": "NL SQL generator not initialized",
                "status": "error"
            }
        
        print(f"\n[SEARCH] Processing: {nl_question}")
        
        try:
            result = self.nl_sql_generator.query(nl_question)
            
            # Add RAG context
            rag_context = self.rag_system.get_context_for_prompt(nl_question, k=2)
            result["rag_context"] = rag_context[:500] if rag_context else None
            
            result["status"] = "success" if not result.get("error") else "error"
            return result
        
        except Exception as e:
            return {
                "error": str(e),
                "status": "error"
            }
    
    def run(self, host: str = "0.0.0.0", port: int = 9999, debug: bool = False):
        """Run the Flask service"""
        if not self.app:
            print("Flask not available - cannot start service")
            return
        
        print(f"\n[SERVICE] Starting Query Assistant Service on {host}:{port}")
        print("   Health check: http://localhost:9999/health")
        print("   API docs: http://localhost:9999/")
        
        self.app.run(host=host, port=port, debug=debug, use_reloader=False)


def main():
    """Main entry point"""
    service = QueryAssistantService()
    
    # Check for command line arguments
    debug = "--debug" in sys.argv
    port = 9999
    
    for arg in sys.argv[1:]:
        if arg.startswith("--port="):
            try:
                port = int(arg.split("=")[1])
            except:
                pass
    
    service.run(port=port, debug=debug)


if __name__ == "__main__":
    main()
