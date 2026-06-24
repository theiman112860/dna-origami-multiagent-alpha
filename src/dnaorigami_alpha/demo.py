import json
from pathlib import Path
from .requirements import parse_design_brief
from .candidates import generate_candidates
from .backend import backend_registry, backend_readiness_gate, final_gates
from .internal_review import run_internal_alpha_review

DEFAULT_BRIEF = """Design a DNA-origami multistate gripper precursor that opens and closes
in response to a molecular trigger, with a long-term path toward a gradient-following nanorobot."""

def run_demo(outdir: str = "outputs/demo") -> None:
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)

    req = parse_design_brief(DEFAULT_BRIEF)
    candidates = generate_candidates(req)
    registry = backend_registry()
    readiness = backend_readiness_gate()
    gates = final_gates()
    internal_review = run_internal_alpha_review("outputs/internal_review")

    (out / "requirements.json").write_text(json.dumps(req, indent=2))
    candidates.to_csv(out / "candidates.csv", index=False)
    registry.to_csv(out / "backend_registry.csv", index=False)
    readiness.to_csv(out / "backend_readiness_gate.csv", index=False)
    (out / "final_gates.json").write_text(json.dumps(gates, indent=2))
    (out / "internal_review_summary.json").write_text(json.dumps(internal_review, indent=2))

    print("Alpha demo completed.")
    print("Final gates:")
    print(json.dumps(gates, indent=2))
    print("Internal alpha review:")
    print(json.dumps(internal_review, indent=2))

if __name__ == "__main__":
    run_demo()
