import hashlib
import pandas as pd
from typing import Dict


def _row_hash(row):
    # normalize values to string, None -> "NULL"
    vals = ["" if v is None else (v.isoformat() if hasattr(v, "isoformat") else str(v)) for v in row]
    h = hashlib.sha256("|".join(vals).encode("utf-8")).hexdigest()
    return h


def compare_table(source: pd.DataFrame, target: pd.DataFrame, pk: str = "id", sample_limit: int = 5) -> Dict:
    if pk not in source.columns or pk not in target.columns:
        return {"error": f"Primary key '{pk}' missing"}
    s = source.set_index(pk)
    t = target.set_index(pk)
    s_hash = s.apply(_row_hash, axis=1)
    t_hash = t.apply(_row_hash, axis=1)
    src_keys = set(s_hash.index)
    tgt_keys = set(t_hash.index)
    missing = sorted(list(src_keys - tgt_keys))
    extra = sorted(list(tgt_keys - src_keys))
    common = sorted(list(src_keys & tgt_keys))
    mismatched = [k for k in common if s_hash.loc[k] != t_hash.loc[k]]
    return {
        "missing_in_target_count": len(missing),
        "extra_in_target_count": len(extra),
        "mismatched_count": len(mismatched),
        "missing_sample": missing[:sample_limit],
        "extra_sample": extra[:sample_limit],
        "mismatch_sample": mismatched[:sample_limit],
    }


def compare_all(source_tables: Dict[str, pd.DataFrame], target_tables: Dict[str, pd.DataFrame]) -> Dict[str, Dict]:
    results = {}
    for name, s_df in source_tables.items():
        t_df = target_tables.get(name, pd.DataFrame())
        results[name] = compare_table(s_df, t_df)
    return results
