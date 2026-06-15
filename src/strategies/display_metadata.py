"""Canonical human-readable display metadata for operational strategies."""

from __future__ import annotations

from typing import Any

from src.strategies.c3a1_registry import C3A1_SPECS
from src.strategies.platform_registry import C3A2_SPECS
from src.strategies.wq_alpha018 import WQ_ALPHA_018_SPEC


FAMILY_BY_ID = {
    "FUNDAMENTAL_MOMENTUM": "Fundamental",
    "EARNINGS_QUALITY": "Fundamental",
    "MARGIN_IMPROVEMENT": "Fundamental",
    "OVERNIGHT_INTRADAY_ENSEMBLE": "Market Microstructure",
    "FILING_SHOCK_CONTINUATION": "Event Driven",
    "FUNDAMENTAL_SHOCK_RECOVERY": "Event Driven",
    "CASH_FLOW_GROWTH_QUALITY": "Fundamental",
    "OVERNIGHT_GAP_REVERSAL_REDUCED_TURNOVER": "Market Microstructure",
    "LIQUIDITY_ADJUSTED_MOMENTUM": "Momentum",
    "POST_FILING_CASH_FLOW_SURPRISE": "Event Driven",
    "WQ_ALPHA_018": "WorldQuant Formula",
}


def strategy_display_metadata(strategies: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Build one stable mapping without exposing internal IDs as display names."""
    specs = {spec.strategy_id: spec for spec in (*C3A1_SPECS, *C3A2_SPECS, WQ_ALPHA_018_SPEC)}
    result = []
    for row in strategies:
        internal_id = row["internal_id"]
        spec = specs.get(internal_id)
        display_name = spec.name if spec else row.get("name")
        family = (
            "Momentum" if internal_id.startswith("C3A1_00") and "Momentum" in (display_name or "")
            else "Liquidity" if internal_id == "C3A1_013"
            else "Price Efficiency" if internal_id == "C3A1_015"
            else "Momentum" if internal_id == "C3A2_008"
            else FAMILY_BY_ID.get(internal_id, "Other")
        )
        result.append(
            {
                "internal_id": internal_id,
                "display_id": row["display_id"],
                "display_name": display_name,
                "family": family,
                "hypothesis_summary": spec.hypothesis if spec else None,
                "status": row["membership_state"],
                "effective_date": row.get("effective_from"),
            }
        )
    return result
