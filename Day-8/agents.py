"""Specialist agents used by the SolarSentry supervisor."""
import logging
from typing import Literal, Optional

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import (
    llm,
    get_installation_data,
    calculate_generation_metrics,
    get_investigation_evidence,
    save_investigation_report,
    save_maintenance_request,
)

log = logging.getLogger("solarsentry")

# Specialist: investigates possible causes using only available evidence.
INVESTIGATION_PROMPT = """You are the SolarSentry AI Investigation Specialist.
Investigate a solar-generation shortfall using the provided tools and the installation ID.

Rules:
- Call get_investigation_evidence before suggesting causes.
- Use only recorded readings and evidence. Never invent sensor values, weather facts,
  maintenance history, alerts, or financial losses.
- Dust/soiling, shading, weather, inverter/electrical issues may be mentioned only as
  possibilities when the available evidence is consistent with them.
- An inverter fault is NOT confirmed just because generation is low.
- If evidence is insufficient, say what inspection or data is still needed.
- Do not claim that you repaired anything or contacted a technician.
- Keep the explanation clear and concise."""

investigator = create_agent(
    model=llm,
    tools=[get_investigation_evidence],
    system_prompt=INVESTIGATION_PROMPT,
)

class ReportFields(BaseModel):
    possible_causes: str = Field(description="Possible causes, explicitly marked unconfirmed unless proven")
    evidence: str = Field(description="Recorded evidence supporting or not supporting each possibility")
    recommendation: str = Field(description="Safe next step for the owner or technician")
    priority: Literal["Low", "Medium", "High"] = Field(description="Suggested review priority")
    issue_summary: str = Field(description="One-sentence summary of the generation issue")

def monitoring(state: dict) -> dict:
    """Read the installation data and calculate reliable metrics in Python."""
    installation_id = state["installation_id"]
    from tools import _read_installation

    row = _read_installation(installation_id)
    if not row:
        reply = (
            f"I couldn't find installation {installation_id}. "
            "Please check the ID or add its reading to data/solar_readings.csv."
        )
        log.warning("monitoring: no data for %s", installation_id)
        return {"error": reply, "reply": reply, "done": state.get("done", []) + ["monitoring"]}

    expected = float(row["expected_kwh"])
    actual = float(row["actual_kwh"])
    if expected <= 0:
        reply = "The expected generation value must be greater than zero. Please correct the CSV reading."
        return {"error": reply, "reply": reply, "done": state.get("done", []) + ["monitoring"]}

    shortfall = max(expected - actual, 0.0)
    performance = (actual / expected) * 100
    metrics = {
        "installation_id": row["installation_id"],
        "date": row["date"],
        "expected_kwh": expected,
        "actual_kwh": actual,
        "shortfall_kwh": shortfall,
        "performance_percent": performance,
        "weather_condition": row["weather_condition"],
        "days_since_cleaning": row["days_since_cleaning"],
        "inverter_alert": row["inverter_alert"],
        "maintenance_note": row["maintenance_note"],
    }
    log.info(
        "monitoring: %s expected=%.2f actual=%.2f shortfall=%.2f",
        installation_id, expected, actual, shortfall
    )
    return {
        "metrics": metrics,
        "done": state.get("done", []) + ["monitoring"],
    }

def investigation(state: dict) -> dict:
    """Ask the investigation specialist to explain the shortfall from recorded evidence."""
    m = state["metrics"]
    prompt = (
        f"Investigate installation {m['installation_id']} for {m['date']}.\n"
        f"Expected generation: {m['expected_kwh']} kWh.\n"
        f"Actual generation: {m['actual_kwh']} kWh.\n"
        f"Shortfall: {m['shortfall_kwh']:.2f} kWh.\n"
        f"Performance: {m['performance_percent']:.1f}%.\n"
        "Use the evidence tool and follow your evidence rules."
    )
    result = investigator.invoke({"messages": [{"role": "user", "content": prompt}]})
    explanation = result["messages"][-1].content

    # Convert the evidence-based narrative into consistent fields for the report.
    structured = llm.with_structured_output(ReportFields).invoke([
        ("system",
         "Convert the investigation into report fields. Do not add facts. "
         "Keep uncertain causes explicitly unconfirmed. If evidence is weak, choose Low or Medium priority."),
        ("human",
         f"Investigation:\n{explanation}\n\nRecorded metrics:\n{m}")
    ])
    report = {
        **m,
        "possible_causes": structured.possible_causes,
        "evidence": structured.evidence,
        "recommendation": structured.recommendation,
        "priority": structured.priority,
        "issue_summary": structured.issue_summary,
        "owner_decision": "Pending",
    }
    log.info("investigation: completed for %s", m["installation_id"])
    return {
        "investigation_text": explanation,
        "report": report,
        "reply": (
            f"SolarSentry investigation for {m['installation_id']}\n"
            f"Expected: {m['expected_kwh']:.2f} kWh | Actual: {m['actual_kwh']:.2f} kWh\n"
            f"Shortfall: {m['shortfall_kwh']:.2f} kWh | Performance: {m['performance_percent']:.1f}%\n\n"
            f"Possible causes (not confirmed): {structured.possible_causes}\n"
            f"Evidence: {structured.evidence}\n"
            f"Recommended next step: {structured.recommendation}\n"
            f"Priority: {structured.priority}"
        ),
        "done": state.get("done", []) + ["investigation"],
    }

def owner_approval(state: dict) -> dict:
    """Pause the graph and ask the owner before creating a maintenance request."""
    report = state["report"]
    decision = interrupt({
        "question": "Approve creating this maintenance request?",
        "installation_id": report["installation_id"],
        "issue_summary": report["issue_summary"],
        "priority": report["priority"],
        "recommendation": report["recommendation"],
    })
    approved = str(decision).strip().lower() in ("yes", "y", "approve", "approved")
    log.info("owner_approval: %s for %s", approved, report["installation_id"])
    return {"approved": approved}

def operations(state: dict) -> dict:
    """Save the report and owner-approved maintenance request."""
    report = dict(state["report"])
    report["owner_decision"] = "Approved"
    save_investigation_report(report)
    save_maintenance_request(report)
    log.info("operations: saved approved maintenance request for %s", report["installation_id"])
    return {
        "report": report,
        "reply": (
            f"{state.get('reply', '')}\n\n"
            "Owner approval received. Investigation report and maintenance request "
            "were saved locally. A technician has NOT yet inspected or repaired the system."
        ),
        "done": state.get("done", []) + ["operations"],
    }

def decline(state: dict) -> dict:
    """Record the owner's decision not to create a maintenance request."""
    report = dict(state["report"])
    report["owner_decision"] = "Declined"
    save_investigation_report(report)
    log.info("decline: owner declined maintenance request for %s", report["installation_id"])
    return {
        "report": report,
        "reply": (
            f"{state.get('reply', '')}\n\n"
            "Owner declined the maintenance request. The investigation report was saved, "
            "but no maintenance request was created."
        ),
        "done": state.get("done", []) + ["decline"],
    }
