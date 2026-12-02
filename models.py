"""Validated hand-off records shared by LeakGuard agents."""
from typing import Literal
from pydantic import BaseModel, Field


class LeakageCase(BaseModel):
    """A structured retail revenue-leakage investigation case."""
    case_id: str
    issue_type: Literal[
        "duplicate_refund",
        "unmatched_refund",
        "unusual_discount",
        "stock_discrepancy",
        "payment_mismatch",
    ]
    issue_description: str = Field(min_length=5)
    transaction_id: str
    estimated_exposure: float = Field(ge=0)
    risk_level: Literal["LOW", "MEDIUM", "HIGH"]
    evidence: str = Field(min_length=3)
    recommended_action: str = Field(min_length=10)


class LeakGuardState(dict):
    """Documentation marker for the graph state; TypedDict is used in graph.py."""
