#!/bin/bash
# Start RAG + NL SQL Query Assistant Service
# Usage: ./start_query_assistant.sh [port]

PORT=${1:-9999}
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================="
echo "Starting Query Assistant Service"
echo "=========================================="
echo "Port: $PORT"
echo "Script Dir: $SCRIPT_DIR"

# Install dependencies if needed
if ! python -c "import flask" 2>/dev/null; then
    echo "Installing required packages..."
    pip install -q flask langchain faiss-cpu psycopg2-binary
fi

# Run the service
cd "$SCRIPT_DIR"
python query_assistant_service.py --port=$PORT
