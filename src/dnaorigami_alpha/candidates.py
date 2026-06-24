from typing import Dict
import pandas as pd

def generate_candidates(requirements: Dict[str, object], max_candidates: int = 8) -> pd.DataFrame:
    families = [
        ("GRIPPER_SIMPLE_LINE", "synthetic oxDNA survival-style line scaffold"),
        ("GRIPPER_ROTATING_A1", "rotating orientation placeholder"),
        ("GRIPPER_SOFT_HELIX", "soft helix placeholder"),
        ("REAL_BACKEND_REQUIRED", "requires true scadnano/caDNAno/CAD-derived oxDNA backend"),
    ]
    rows = []
    i = 1
    for family, description in families:
        for spacing in [0.66, 0.68, 0.72, 0.80]:
            if i > max_candidates:
                break
            rows.append({
                "candidate_id": f"CAND_{i:03d}_{family}",
                "family": family,
                "description": description,
                "spacing": spacing,
                "dt": "0.0000025" if spacing <= 0.68 else "0.00001",
                "states": ",".join(requirements.get("states_required", [])),
                "order_ready": False,
            })
            i += 1
        if i > max_candidates:
            break
    return pd.DataFrame(rows)
