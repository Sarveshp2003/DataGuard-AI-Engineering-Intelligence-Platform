#!/usr/bin/env python3
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
# Ensure project packages are importable
sys.path.insert(0, str(PROJECT_DIR))
sys.path.insert(0, "/opt/project")

if __name__ == "__main__":
    # Run the module's main() directly to preserve sys.path
    from ingestion.mysql_to_minio import main
    main()
