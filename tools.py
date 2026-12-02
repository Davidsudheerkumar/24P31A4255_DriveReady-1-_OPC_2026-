import csv
import os
from datetime import datetime

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Check your .env file."
    )


# --------------------------------------------------
# 2. INITIALIZE GROQ MODEL
# --------------------------------------------------

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=GROQ_API_KEY,
    temperature=0.2,
    max_retries=3
)


# --------------------------------------------------
# 3. SAMPLE SOLAR INSTALLATION DATA
# --------------------------------------------------

SOLAR_DATA = {
    "SUN-001": {
        "installation_id": "SUN-001",
        "location": "Rajahmundry",
        "date": "2026-12-02",
        "expected_generation_kwh": 25,
        "actual_generation_kwh": 16,
        "inverter_status": "Normal",
        "weather_record": None,
        "maintenance_record": None
    }
}


# --------------------------------------------------
# 4. GET SOLAR INSTALLATION DATA
# --------------------------------------------------

def get_solar_data(installation_id: str) -> dict:
    """
    Retrieve solar installation data using its ID.
    """

    installation_id = installation_id.upper().strip()

    if installation_id not in SOLAR_DATA:
        raise ValueError(
            f"Installation {installation_id} not found."
        )

    return SOLAR_DATA[installation_id].copy()


# --------------------------------------------------
# 5. CALCULATE SOLAR PERFORMANCE
# --------------------------------------------------

def calculate_solar_performance(
    expected: float,
    actual: float
) -> dict:
    """
    Calculate energy shortfall and performance percentage.
    """

    if expected <= 0:
        raise ValueError(
            "Expected generation must be greater than zero."
        )

    if actual < 0:
        raise ValueError(
            "Actual generation cannot be negative."
        )

    shortfall = max(expected - actual, 0)

    performance = (actual / expected) * 100

    return {
        "expected_generation_kwh": expected,
        "actual_generation_kwh": actual,
        "shortfall_kwh": round(shortfall, 2),
        "performance_percentage": round(performance, 2)
    }


# --------------------------------------------------
# 6. SAVE OWNER-APPROVED ACTION
# --------------------------------------------------

def save_approved_action(
    investigation: dict,
    path: str = "data/approved_actions.csv"
) -> None:
    """
    Save an action only after owner approval.
    This does not dispatch a technician.
    """

    os.makedirs("data", exist_ok=True)

    fields = [
        "installation_id",
        "location",
        "date",
        "shortfall_kwh",
        "performance_percentage",
        "recommended_action",
        "owner_decision",
        "saved_at"
    ]

    file_exists = os.path.exists(path)

    with open(
        path,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "installation_id": investigation["installation_id"],
            "location": investigation["location"],
            "date": investigation["date"],
            "shortfall_kwh": investigation["shortfall_kwh"],
            "performance_percentage": investigation["performance_percentage"],
            "recommended_action": investigation["recommended_action"],
            "owner_decision": "Approved",
            "saved_at": datetime.now().isoformat(timespec="seconds")
        })

    print("Approved action saved successfully.")