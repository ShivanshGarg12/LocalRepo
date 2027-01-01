# SLO Monitor

A small Python utility for evaluating request-based service-level objectives (SLOs).

## What it reports

Given a total request count, failed request count, and availability target, the helper calculates:

- **Availability** — successful requests as a percentage of total requests.
- **SLO status** — whether measured availability meets the target.
- **Remaining error budget** — the percentage of the allowed failures that remains.

## Example

```python
from slo_monitor import evaluate_slo

result = evaluate_slo(
    total_requests=10_000,
    failed_requests=5,
    target_availability=99.9,
)

print(result)
# SLOResult(availability=99.95, target=99.9,
#           error_budget_remaining=50.0, met=True)
```

## Run the tests

Requires Python 3.10 or newer. No third-party packages are needed.

```bash
python -m unittest discover -s . -p "test_*.py" -v
```

## Notes

- Availability and target values are expressed as percentages.
- The error budget is calculated for the supplied request window.
- This is a simple calculation helper, not a replacement for a production monitoring system.
