import re

from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import (
    get_solar_data,
    calculate_solar_performance,
    save_approved_action
)


# --------------------------------------------------
# 1. SOLAR STATE
# --------------------------------------------------

class SolarState(TypedDict, total=False):
    message: str
    installation_id: str
    solar_data: dict
    investigation: dict
    approved: bool
    reply: str


# --------------------------------------------------
# 2. SALES / INVESTIGATION NODE
# --------------------------------------------------

def sales(state: SolarState) -> dict:
    """
    Prepare a solar investigation case.
    """

    message = state["message"]

    # Extract installation ID from user message
    match = re.search(
        r"\bSUN-\d+\b",
        message,
        re.IGNORECASE
    )

    if not match:
        return {
            "reply": (
                "Please provide a valid installation ID, "
                "for example SUN-001."
            )
        }

    installation_id = match.group().upper()

    try:

        # Retrieve installation readings
        solar_data = get_solar_data(installation_id)

        # Calculate performance using actual readings
        performance = calculate_solar_performance(
            solar_data["expected_generation_kwh"],
            solar_data["actual_generation_kwh"]
        )

        # Prepare investigation case
        investigation = {
            "installation_id": installation_id,
            "location": solar_data["location"],
            "date": solar_data["date"],
            "expected_generation_kwh": performance[
                "expected_generation_kwh"
            ],
            "actual_generation_kwh": performance[
                "actual_generation_kwh"
            ],
            "shortfall_kwh": performance["shortfall_kwh"],
            "performance_percentage": performance[
                "performance_percentage"
            ],
            "inverter_status": solar_data["inverter_status"],
            "weather_record": solar_data["weather_record"],
            "maintenance_record": solar_data["maintenance_record"],
            "possible_checks": [
                "Inspect panels for dust accumulation.",
                "Check whether shading is affecting the panels.",
                "Verify inverter and electrical records.",
                "Review weather and maintenance records."
            ],
            "recommended_action": (
                "Arrange a maintenance review to inspect the "
                "panels and verify inverter, weather and "
                "maintenance records. Possible causes are "
                "not confirmed."
            )
        }

        return {
            "installation_id": installation_id,
            "solar_data": solar_data,
            "investigation": investigation
        }

    except ValueError as error:

        return {
            "reply": str(error)
        }


# --------------------------------------------------
# 3. OWNER APPROVAL NODE
# --------------------------------------------------

def owner_approval(state: SolarState) -> dict:
    """
    Pause the graph and wait for owner approval.
    """

    investigation = state["investigation"]

    decision = interrupt({
        "question": (
            "Approve creating this maintenance review record?"
        ),
        "investigation": investigation,
        "notice": (
            "This action only saves a local CSV record. "
            "It does not dispatch a technician."
        )
    })

    approved = (
        str(decision).strip().lower() in ["yes", "y"]
    )

    return {
        "approved": approved
    }


# --------------------------------------------------
# 4. OPERATIONS NODE
# --------------------------------------------------

def operations(state: SolarState) -> dict:
    """
    Save the approved maintenance review action.
    """

    investigation = state["investigation"]

    save_approved_action(investigation)

    return {
        "reply": (
            f"Approved maintenance review recorded for "
            f"{investigation['installation_id']}.\n"
            f"Energy shortfall: "
            f"{investigation['shortfall_kwh']} kWh\n"
            f"Performance: "
            f"{investigation['performance_percentage']}%\n"
            "No technician was automatically dispatched."
        )
    }


# --------------------------------------------------
# 5. DECLINE NODE
# --------------------------------------------------

def decline(state: SolarState) -> dict:
    """
    Handle owner rejection.
    Nothing is saved.
    """

    return {
        "reply": (
            "The owner declined the recommended action. "
            "No approved-action record was saved."
        )
    }


# --------------------------------------------------
# 6. ROUTING FUNCTIONS
# --------------------------------------------------

def route_after_sales(state: SolarState) -> str:

    if state.get("investigation"):
        return "approval"

    return "end"


def route_after_approval(state: SolarState) -> str:

    if state.get("approved"):
        return "operations"

    return "decline"


# --------------------------------------------------
# 7. BUILD LANGGRAPH
# --------------------------------------------------

builder = StateGraph(SolarState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

# Starting point
builder.add_edge(START, "sales")

# Continue only if investigation data is available
builder.add_conditional_edges(
    "sales",
    route_after_sales,
    {
        "approval": "owner_approval",
        "end": END
    }
)

# Owner approval decision
builder.add_conditional_edges(
    "owner_approval",
    route_after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

# End nodes
builder.add_edge("operations", END)
builder.add_edge("decline", END)


# --------------------------------------------------
# 8. COMPILE WITH CHECKPOINTER
# --------------------------------------------------

graph = builder.compile(
    checkpointer=InMemorySaver()
)

print("SolarSentry AI approval graph created successfully!")