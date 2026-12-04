"""SolarSentry specialist functions used by the Day 7 approval graph."""
from __future__ import annotations

from typing import Any
from pydantic import BaseModel, Field

from tools import llm, get_site_performance, get_maintenance_history
from solar_data import analyze_site, maintenance_context, utc_timestamp


class SiteInvestigation(BaseModel):
    site_id: str = Field(description="Solar installation ID")
    summary: str = Field(description="Short evidence-led performance summary")
    possible_causes: list[str] = Field(description="Possible causes; label unconfirmed causes clearly")
    evidence: list[str] = Field(description="Evidence actually present in supplied records")
    missing_evidence: list[str] = Field(description="Evidence that should be checked before confirming a cause")
    recommended_next_step: str = Field(description="Safe next step for a qualified solar technician or operator")


ANALYST_INSTRUCTIONS = """You are SolarSentry AI, an evidence-led solar operations analyst.
Use the supplied site performance and maintenance tools. Explain expected versus actual
energy generation and the indicative impact. Separate recorded facts from hypotheses.
Never claim dust, shading, inverter failure, electrical fault, or weather is the cause unless
records directly support it. If evidence is insufficient, say the cause is unconfirmed and
state what evidence is missing. Never instruct anyone to open, rewire, or repair electrical
equipment. Recommend qualified technician review for physical inspection."""


def investigate_site(message: str) -> str:
    """Run the tool-using analyst for a natural-language site question."""
    from langchain.agents import create_agent

    analyst = create_agent(
        model=llm,
        tools=[get_site_performance, get_maintenance_history],
        system_prompt=ANALYST_INSTRUCTIONS,
    )
    result = analyst.invoke({"messages": [{"role": "user", "content": message}]})
    return str(result["messages"][-1].content)


def build_report(site_id: str) -> dict[str, Any]:
    performance = analyze_site(site_id)
    if not performance.get("found"):
        return {"found": False, "reply": performance["message"]}

    history = maintenance_context(site_id)
    prompt = f"""Create an approval-ready SolarSentry incident report using ONLY this data.

PERFORMANCE RECORD: {performance}
MAINTENANCE RECORDS: {history}

Return concise plain text with these headings:
1. Finding (include expected, actual, shortfall and performance percentage)
2. Recorded evidence (facts only)
3. Possible explanations (explicitly mark unconfirmed causes)
4. Missing evidence (what should be checked)
5. Recommended next step (safe; qualified technician for physical inspection)
6. Financial impact (call it indicative, show tariff and assumptions)

Do not invent readings, weather, inverter events, maintenance visits, or confirmed causes.
The estimate is not proof of actual financial loss or guaranteed recovery."""
    response = llm.invoke(prompt)
    investigation = str(response.content).strip()
    report = {
        "created_at": utc_timestamp(),
        **performance,
        "investigation": investigation,
        "recommended_next_step": "Review the evidence and arrange qualified technician inspection if required.",
        "approval_status": "PENDING",
    }
    return {"found": True, "performance": performance,
            "investigation": investigation, "report": report}
