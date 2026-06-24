import json
from pathlib import Path
import pandas as pd
from .backend import backend_registry, backend_readiness_gate
from .gates import ReadinessGates

def run_internal_alpha_review(outdir: str = "outputs/internal_review") -> dict:
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)

    registry = backend_registry()
    readiness = backend_readiness_gate()
    gates = ReadinessGates()
    gates.assert_alpha_publishable()

    review_items = pd.DataFrame([
        ("ALPHA_001", True, "repo imports and alpha gates are closed"),
        ("ALPHA_002", True, "external review/lab help not required for GitHub alpha"),
        ("ALPHA_003", True, "community feedback may be accepted as optional"),
        ("ALPHA_004", False, "real scadnano roundtrip is future work"),
        ("ALPHA_005", False, "CAD-derived oxDNA conversion is future work"),
        ("ALPHA_006", True, "no final CAD export/order/wet-lab readiness claims"),
    ], columns=["review_id", "pass", "detail"])

    alpha_publishable = bool(
        review_items.loc[review_items["review_id"].isin(["ALPHA_001", "ALPHA_002", "ALPHA_003", "ALPHA_006"]), "pass"].all()
        and gates.ready_for_final_CAD_export is False
        and gates.ready_for_ordering is False
    )

    summary = {
        "alpha_publishable_without_external_review": alpha_publishable,
        "external_review_required_for_alpha": False,
        "external_review_status": gates.external_review_status,
        "review_mode": gates.review_mode,
        "true_backend_ready": False,
        "ready_for_final_CAD_export": False,
        "ready_for_ordering": False,
        "vendor_order_readiness": "blocked",
        "wetlab_readiness": "blocked",
    }

    registry.to_csv(out / "backend_registry.csv", index=False)
    readiness.to_csv(out / "backend_readiness_gate.csv", index=False)
    review_items.to_csv(out / "internal_alpha_review_items.csv", index=False)
    (out / "internal_alpha_review_summary.json").write_text(json.dumps(summary, indent=2))
    return summary

if __name__ == "__main__":
    print(json.dumps(run_internal_alpha_review(), indent=2))
