from typing import Dict
import pandas as pd
from .gates import ReadinessGates

def backend_registry() -> pd.DataFrame:
    rows = [
        ("requirements_parser", "implemented_alpha", False),
        ("candidate_generator", "implemented_alpha", False),
        ("internal_review_gate", "implemented_alpha", False),
        ("github_alpha_selftest", "implemented_alpha", False),
        ("scadnano_roundtrip", "blocked_future_work", True),
        ("cadnano_v2_validation", "blocked_future_work", True),
        ("cad_derived_oxdna", "blocked_future_work", True),
        ("external_review", "not_available_optional", False),
    ]
    return pd.DataFrame(rows, columns=["plugin_id", "status", "real_backend_required"])

def backend_readiness_gate() -> pd.DataFrame:
    rows = [
        ("survival_champion_manifest", True, "synthetic 10k-step milestone available"),
        ("route_abstraction", True, "placeholder route available"),
        ("scadnano_style_json", True, "placeholder only"),
        ("cadnano_v2_style_json", True, "placeholder only"),
        ("internal_alpha_selftest", True, "replaces external-review dependency for GitHub alpha"),
        ("external_review", True, "not available; no longer required for alpha playground"),
        ("real_scadnano_roundtrip", False, "future backend work"),
        ("real_cadnano_validation", False, "future backend work"),
        ("cad_derived_oxdna_conversion", False, "future backend work"),
        ("final_export_closed", True, "closed"),
        ("ordering_closed", True, "closed"),
        ("wetlab_closed", True, "closed"),
    ]
    return pd.DataFrame(rows, columns=["check_id", "pass", "detail"])

def final_gates() -> Dict[str, object]:
    return ReadinessGates().as_dict()
