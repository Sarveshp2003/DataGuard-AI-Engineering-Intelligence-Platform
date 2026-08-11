#!/usr/bin/env python3
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_DIR))
sys.path.insert(0, "/opt/project")

def main():
    from transformation.transformations import main as transform_main
    transform_main()

if __name__ == "__main__":
    main()
