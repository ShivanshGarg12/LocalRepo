"""Small helpers for checking request-based service SLOs."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class SLOResult:
    availability: float
    target: float
    error_budget_remaining: float
    met: bool


def evaluate_slo(
    total_requests: int,
    failed_requests: int,
    target_availability: float = 99.9,
) -> SLOResult:
    """Calculate availability and remaining error budget.

    Availability and target are expressed as percentages.
    """
    if isinstance(total_requests, bool) or not isinstance(total_requests, int):
        raise ValueError("total_requests must be an integer")
    if isinstance(failed_requests, bool) or not isinstance(failed_requests, int):
        raise ValueError("failed_requests must be an integer")
    if total_requests <= 0:
        raise ValueError("total_requests must be greater than zero")
    if not 0 <= failed_requests <= total_requests:
        raise ValueError("failed_requests must be between zero and total_requests")
    if (
        isinstance(target_availability, bool)
        or not isinstance(target_availability, (int, float))
        or not isfinite(target_availability)
        or not 0 < target_availability <= 100
    ):
        raise ValueError("target_availability must be a finite number in (0, 100]")

    availability = 100 * (total_requests - failed_requests) / total_requests
    allowed_failures = total_requests * (1 - target_availability / 100)

    if allowed_failures == 0:
        remaining = 100.0 if failed_requests == 0 else 0.0
    else:
        consumed = min(failed_requests / allowed_failures, 1.0)
        remaining = max(0.0, (1 - consumed) * 100)

    return SLOResult(
        availability=round(availability, 4),
        target=target_availability,
        error_budget_remaining=round(remaining, 2),
        met=availability >= target_availability,
    )
