from dataclasses import dataclass, asdict
from typing import Dict

@dataclass
class ReadinessGates:
    # These gates stay closed in every alpha release.
    ready_for_final_CAD_export: bool = False
    ready_for_ordering: bool = False
    vendor_order_readiness: str = "blocked"
    wetlab_readiness: str = "blocked"

    # External review/lab help is no longer a required dependency for GitHub alpha.
    # It is marked unavailable/optional rather than blocking alpha-playground release.
    external_review_status: str = "not_available"
    review_mode: str = "internal_alpha_selftest"

    def as_dict(self) -> Dict[str, object]:
        return asdict(self)

    def assert_closed(self) -> None:
        assert self.ready_for_final_CAD_export is False
        assert self.ready_for_ordering is False
        assert self.vendor_order_readiness == "blocked"
        assert self.wetlab_readiness == "blocked"

    def assert_alpha_publishable(self) -> None:
        """GitHub alpha can be published even without external review."""
        self.assert_closed()
        assert self.review_mode in {"internal_alpha_selftest", "community_feedback_optional"}
        assert self.external_review_status in {"not_available", "optional", "pending"}
