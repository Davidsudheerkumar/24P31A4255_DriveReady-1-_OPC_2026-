"""Day 7 LangGraph: prepare -> owner approval -> save OR decline."""
from __future__ import annotations

import logging
import re
from typing import TypedDict, Any

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from agents import build_report
from solar_data import save_incident_report

log = logging.getLogger("solarsentry")


class SolarSentryState(TypedDict, total=False):
    message: str
    site_id: str
    report: dict[str, Any]
    found: bool
    approved: bool
    reply: str
    done: bool


def extract_site_id(message: str) -> str | None:
    match = re.search(r"\bSITE[-_ ]?\d+\b", message, re.IGNORECASE)
    return match.group(0).upper().replace("_", "-").replace(" ", "-") if match else None


def prepare_report(state: SolarSentryState) -> dict:
    site_id = state.get("site_id") or extract_site_id(state.get("message", ""))
    if not site_id:
        return {"found": False, "reply": "Please provide a site ID, for example SITE-001."}
    result = build_report(site_id)
    if not result.get("found"):
        return {"site_id": site_id, "found": False, "reply": result["reply"]}
    log.info("Prepared evidence report for %s", site_id)
    return {"site_id": site_id, "found": True, "report": result["report"]}


def after_prepare(state: SolarSentryState) -> str:
    return "owner_approval" if state.get("found") else "FINISH"


def owner_approval(state: SolarSentryState) -> dict:
    report = state["report"]
    # No side effects before interrupt: LangGraph re-runs this node on resume.
    decision = interrupt({
        "question": "Approve saving this SolarSentry incident report?",
        "site_id": state["site_id"],
        "status": report.get("status"),
        "shortfall_kwh": report.get("shortfall_kwh"),
        "estimated_revenue_impact_rs": report.get("estimated_revenue_impact_rs"),
        "report": report,
        "allowed_decisions": ["yes", "no"],
    })
    approved = str(decision).strip().lower() in {"yes", "y", "approve", "approved"}
    log.info("Owner decision for %s: %s", state["site_id"], approved)
    return {"approved": approved}


def after_approval(state: SolarSentryState) -> str:
    return "operations" if state.get("approved") is True else "decline"


def operations(state: SolarSentryState) -> dict:
    # This is the only node allowed to write the incident report.
    report = dict(state["report"])
    report["approval_status"] = "APPROVED"
    save_incident_report(report)
    return {
        "reply": (
            f"Approved incident report saved for {state['site_id']}. "
            f"Status: {report.get('status')}; shortfall: {report.get('shortfall_kwh')} kWh; "
            f"indicative impact: Rs {report.get('estimated_revenue_impact_rs')}. "
            "Physical inspection or electrical work must be handled by a qualified technician."
        ),
        "done": True,
    }


def decline(state: SolarSentryState) -> dict:
    return {"reply": "The owner declined this report. No incident report was saved.", "done": True}


builder = StateGraph(SolarSentryState)
builder.add_node("prepare_report", prepare_report)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)
builder.add_edge(START, "prepare_report")
builder.add_conditional_edges("prepare_report", after_prepare, {
    "owner_approval": "owner_approval",
    "FINISH": END,
})
builder.add_conditional_edges("owner_approval", after_approval, {
    "operations": "operations",
    "decline": "decline",
})
builder.add_edge("operations", END)
builder.add_edge("decline", END)

# InMemorySaver is intentionally used for the Day 7 local workshop exercise.
# It keeps checkpoints while this Python process remains alive. Use a durable
# database-backed checkpointer before deploying a bot or web service.
graph = builder.compile(checkpointer=InMemorySaver())
