import logging
from datetime import datetime

from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import (
    llm, get_site_performance, get_maintenance_history,
    estimate_revenue_impact, analyze_site, maintenance_context,
    save_incident_report,
)

log = logging.getLogger("solarsentry")

ANALYST_PROMPT = """You are SolarSentry AI, a careful solar performance monitoring analyst.
Use tools to inspect site generation, maintenance history and estimated revenue impact.
Explain the difference between expected and actual generation in simple language.
Only state causes supported by supplied records. If evidence is insufficient, say the
cause is unconfirmed. Dust, shading or inverter faults must not be stated as confirmed
unless the records prove them. Never give instructions to open, rewire or repair
 electrical equipment. Recommend a qualified solar technician when physical inspection
is needed. Keep the answer structured and concise."""

analyst = create_agent(
    model=llm,
    tools=[get_site_performance, get_maintenance_history, estimate_revenue_impact],
    system_prompt=ANALYST_PROMPT,
)


def investigate_site(message: str) -> dict:
    response = analyst.invoke({"messages": [{"role": "user", "content": message}]})
    answer = response["messages"][-1].content
    return {"reply": answer if isinstance(answer, str) else str(answer)}


def build_report(site_id: str) -> dict:
    performance = analyze_site(site_id)
    if not performance.get("found"):
        return {"found": False, "reply": performance["message"]}

    history = maintenance_context(site_id)
    prompt = f"""Prepare a concise solar incident investigation using only the evidence below.
Performance data: {performance}
Maintenance history: {history}
Include: (1) short summary, (2) evidence-supported possible causes or state unconfirmed,
(3) recommended next step. Never claim an unproven cause. Never give electrical repair
instructions. Recommend qualified technician inspection where appropriate."""
    answer = llm.invoke(prompt).content
    investigation = answer if isinstance(answer, str) else str(answer)
    report = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "site_id": site_id,
        "date": performance.get("date", ""),
        "status": performance.get("status", ""),
        "expected_kwh": performance.get("expected_kwh", ""),
        "actual_kwh": performance.get("actual_kwh", ""),
        "shortfall_kwh": performance.get("shortfall_kwh", ""),
        "performance_loss_percent": performance.get("performance_loss_percent", ""),
        "estimated_revenue_impact_rs": performance.get("estimated_revenue_impact_rs", ""),
        "investigation": investigation,
        "recommended_next_step": "Review the evidence and arrange a qualified technician inspection if required.",
    }
    return {"found": True, "performance": performance, "investigation": investigation, "report": report}


def owner_approval(state: dict) -> dict:
    decision = interrupt({
        "question": "Approve saving this SolarSentry incident report?",
        "site_id": state["site_id"],
        "report": state["report"],
    })
    approved = str(decision).strip().lower() in ("yes", "y", "approve", "approved")
    log.info("Owner approval for %s: %s", state["site_id"], approved)
    return {"approved": approved}


def operations(state: dict) -> dict:
    save_incident_report(state["report"])
    report = state["report"]
    return {
        "reply": (
            f"✅ Report approved and saved for {state['site_id']}.\n"
            f"Status: {report['status']}\n"
            f"Estimated revenue impact: ₹{report['estimated_revenue_impact_rs']}\n"
            "Saved to data/incident_reports.csv."
        ),
        "done": True,
    }


def decline(state: dict) -> dict:
    return {"reply": "❌ Report declined. No incident report was saved.", "done": True}
