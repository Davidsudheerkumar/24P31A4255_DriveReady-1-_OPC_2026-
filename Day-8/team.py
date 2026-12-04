"""LangGraph supervisor and shared state for SolarSentry AI."""
import logging
from typing import Literal, TypedDict

from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from tools import llm
from agents import monitoring, investigation, owner_approval, operations, decline

log = logging.getLogger("solarsentry")

class TeamState(TypedDict, total=False):
    # Input: written by app.py; read by monitoring and supervisor.
    message: str
    installation_id: str

    # Monitoring: written by monitoring; read by investigation and operations.
    metrics: dict
    error: str

    # Investigation: written by investigation; read by approval and operations.
    investigation_text: str
    report: dict

    # Workflow control: written by supervisor/agents; read by supervisor.
    next: str
    done: list

    # Approval: written by owner_approval; read by supervisor.
    approved: bool

    # Owner-facing result: written by agents; read by app.py.
    reply: str

class Decision(BaseModel):
    next: Literal[
        "monitoring", "investigation", "owner_approval",
        "operations", "decline", "FINISH"
    ] = Field(description="The next specialist to run")
    reason: str = Field(description="One short reason for the routing decision")

SUPERVISOR_PROMPT = """You supervise SolarSentry AI, a solar performance monitoring team.
Choose only from monitoring, investigation, owner_approval, operations, decline, FINISH.
The mandatory order is monitoring -> investigation -> owner_approval ->
(operations if approved, decline if not approved) -> FINISH.
Never skip owner approval. Never route to operations before approval."""

decider = llm.with_structured_output(Decision)

def supervisor(state: TeamState) -> dict:
    """Apply deterministic workflow rules first; use the model only as a bounded fallback."""
    done = state.get("done", [])
    if state.get("error"):
        nxt, reason = "FINISH", "input data is missing or invalid"
    elif "monitoring" not in done:
        nxt, reason = "monitoring", "generation metrics have not been collected"
    elif "investigation" not in done:
        nxt, reason = "investigation", "metrics are ready for evidence-based investigation"
    elif "approved" not in state:
        nxt, reason = "owner_approval", "investigation is complete and owner approval is required"
    elif state.get("approved") and "operations" not in done:
        nxt, reason = "operations", "owner approved the maintenance request"
    elif not state.get("approved") and "decline" not in done:
        nxt, reason = "decline", "owner declined the maintenance request"
    else:
        nxt, reason = "FINISH", "workflow has completed"

    # Model is not allowed to override safety-critical routing rules.
    log.info("supervisor -> %s (%s)", nxt, reason)
    return {"next": nxt}

def route(state: TeamState) -> str:
    return state["next"]

builder = StateGraph(TeamState)
for name, fn in [
    ("supervisor", supervisor),
    ("monitoring", monitoring),
    ("investigation", investigation),
    ("owner_approval", owner_approval),
    ("operations", operations),
    ("decline", decline),
]:
    builder.add_node(name, fn)

builder.add_edge(START, "supervisor")
builder.add_conditional_edges("supervisor", route, {
    "monitoring": "monitoring",
    "investigation": "investigation",
    "owner_approval": "owner_approval",
    "operations": "operations",
    "decline": "decline",
    "FINISH": END,
})

# Every specialist reports back to the supervisor, as in the Day 8 lesson.
for specialist in ["monitoring", "investigation", "owner_approval", "operations", "decline"]:
    builder.add_edge(specialist, "supervisor")

# In-memory checkpointing supports interrupt/resume during this running app session.
graph = builder.compile(checkpointer=InMemorySaver())
