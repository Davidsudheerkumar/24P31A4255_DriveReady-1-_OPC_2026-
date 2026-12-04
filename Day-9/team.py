import logging
import re
from typing import Literal, TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from tools import analyze_site
from agents import investigate_site, build_report, owner_approval, operations, decline

log = logging.getLogger("solarsentry")


class TeamState(TypedDict, total=False):
    message: str
    site_id: str
    reply: str
    report: dict
    approved: bool
    done: bool
    next: str


def supervisor(state: TeamState) -> dict:
    message = state.get("message", "")
    lowered = message.lower()
    if state.get("done"):
        return {"next": "FINISH"}

    site_id = state.get("site_id")
    if not site_id:
        match = re.search(r"\bSITE[-_ ]?\d+\b", message, re.IGNORECASE)
        if not match:
            return {
                "reply": "Please include a site ID, for example SITE-001. Use /sites to see the demo sites.",
                "next": "FINISH",
            }
        site_id = match.group(0).upper().replace(" ", "-").replace("_", "-")

    report_words = ("create report", "save report", "incident report", "submit report", "/report")
    next_node = "report" if any(word in lowered for word in report_words) else "investigate"
    log.info("Supervisor selected %s for %s", next_node, site_id)
    return {"site_id": site_id, "next": next_node}


def investigate_node(state: TeamState) -> dict:
    result = investigate_site(state["message"])
    return {"reply": result["reply"], "done": True}


def report_node(state: TeamState) -> dict:
    result = build_report(state["site_id"])
    if not result.get("found"):
        return {"reply": result["reply"], "done": True, "next": "FINISH"}
    return {"report": result["report"], "next": "owner_approval"}


def route(state: TeamState) -> str:
    return state.get("next", "FINISH")


def report_route(state: TeamState) -> str:
    return state.get("next", "owner_approval")


def after_approval(state: TeamState) -> str:
    return "operations" if state.get("approved") else "decline"


builder = StateGraph(TeamState)
builder.add_node("supervisor", supervisor)
builder.add_node("investigate", investigate_node)
builder.add_node("report", report_node)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)
builder.add_edge(START, "supervisor")
builder.add_conditional_edges("supervisor", route, {
    "investigate": "investigate", "report": "report", "FINISH": END,
})
builder.add_edge("investigate", "supervisor")
builder.add_conditional_edges("report", report_route, {
    "owner_approval": "owner_approval", "FINISH": END,
})
builder.add_conditional_edges("owner_approval", after_approval, {
    "operations": "operations", "decline": "decline",
})
builder.add_edge("operations", END)
builder.add_edge("decline", END)
graph = builder.compile(checkpointer=InMemorySaver())
