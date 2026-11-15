"""Small, calibration-free helpers for the Water Photo Analyzer prototype."""

from __future__ import annotations

import math


# The numbers and swatches below are placeholders for the interface only.
# They are never associated with an uploaded image or used to infer safety.
DEMO_SAMPLE = (
    {"name": "pH", "value": "7.2", "unit": "", "color": "#8fb99c"},
    {"name": "Nitrate", "value": "2.4", "unit": "mg/L", "color": "#e4b77b"},
)


def parse_reading(
    raw: str,
    *,
    minimum: float | None = None,
    maximum: float | None = None,
) -> float | None:
    """Parse a user-entered numeric reading without interpreting it.

    An empty input returns None. Non-numeric, infinite, or out-of-range values
    raise ValueError. This function performs no unit conversion or calibration.
    """
    if not raw.strip():
        return None
    try:
        value = float(raw.strip())
    except ValueError as error:
        raise ValueError("Enter a number or leave the field blank.") from error
    if not math.isfinite(value):
        raise ValueError("Enter a finite number.")
    if minimum is not None and value < minimum:
        raise ValueError(f"Enter a value of at least {minimum:g}.")
    if maximum is not None and value > maximum:
        raise ValueError(f"Enter a value no greater than {maximum:g}.")
    return value
