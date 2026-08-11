#!/usr/bin/env python3
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_DIR))
sys.path.insert(0, "/opt/project")

def main():
    from ingestion.minio_validation_pipeline import main as pipeline_main
    pipeline_main()

if __name__ == "__main__":
    main()
