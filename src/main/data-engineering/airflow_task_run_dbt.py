#!/usr/bin/env python3
import subprocess
import sys
import datetime
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DBT_DIR = PROJECT_DIR / "dbt" / "dataguard"
sys.path.insert(0, str(PROJECT_DIR))
sys.path.insert(0, "/opt/project")

def main():
    # Copy dbt project to a writable temp location and run there to avoid host FS permissions
    import tempfile
    tmpdir = Path('/tmp') / ('dbt_dataguard_' + datetime.datetime.utcnow().strftime('%Y%m%d%H%M%S'))
    tmpdir_parent = str(tmpdir.parent)
    try:
        subprocess.check_call(['rm', '-rf', str(tmpdir)])
    except Exception:
        pass
    # Use shell copy to preserve structure
    subprocess.check_call(['cp', '-r', str(DBT_DIR), str(tmpdir)])
    proj_dir = str(tmpdir)
    rc = subprocess.call(["dbt", "run", "--project-dir", proj_dir, "--profiles-dir", proj_dir], cwd=proj_dir)
    if rc != 0:
        raise SystemExit(rc)
    rc = subprocess.call(["dbt", "test", "--project-dir", proj_dir, "--profiles-dir", proj_dir], cwd=proj_dir)
    if rc != 0:
        raise SystemExit(rc)

    # Copy run_results.json back to the original DBT project target directory so downstream tools can read it
    src_results = Path(proj_dir) / "target" / "run_results.json"
    dst_results = DBT_DIR / "target" / "run_results.json"
    try:
        dst_results.parent.mkdir(parents=True, exist_ok=True)
        subprocess.check_call(["cp", "-f", str(src_results), str(dst_results)])
    except Exception:
        pass

if __name__ == "__main__":
    main()
