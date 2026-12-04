"""Shared tools and data access for SolarSentry AI."""
import csv
import logging
import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from langchain.tools import tool
from langchain_groq import ChatGroq

load_dotenv()
log = logging.getLogger("solarsentry")

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
READINGS_FILE = DATA_DIR / "solar_readings.csv"
REPORTS_FILE = DATA_DIR / "investigation_reports.csv"
TICKETS_FILE = DATA_DIR / "maintenance_requests.csv"

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError(
        "GROQ_API_KEY is missing. Add it to your .env file before running SolarSentry AI."
    )

# Keep the model name aligned with the user's Day 7 SolarSentry work.
llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0.1,
    max_retries=3,
)

def _read_installation(installation_id: str) -> Optional[dict]:
    """Return one installation row from the local sample CSV."""
    if not READINGS_FILE.exists():
        return None
    with READINGS_FILE.open("r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["installation_id"].strip().upper() == installation_id.strip().upper():
                return row
    return None

@tool
def get_installation_data(installation_id: str) -> str:
    """Get the latest sample generation, weather, cleaning and inverter evidence for an installation.

    Args:
        installation_id: Installation identifier such as SUN-001.
    """
    row = _read_installation(installation_id)
    if not row:
        return (
            f"No reading found for {installation_id}. "
            "Check the installation ID or add its reading to data/solar_readings.csv."
        )
    return (
        f"Installation: {row['installation_id']}\n"
        f"Date: {row['date']}\n"
        f"Expected generation: {row['expected_kwh']} kWh\n"
        f"Actual generation: {row['actual_kwh']} kWh\n"
        f"Weather: {row['weather_condition']}\n"
        f"Panel cleaning: {row['days_since_cleaning']} days ago\n"
        f"Inverter alert: {row['inverter_alert']}\n"
        f"Maintenance note: {row['maintenance_note']}"
    )

@tool
def calculate_generation_metrics(installation_id: str) -> str:
    """Calculate generation shortfall and performance using recorded expected and actual kWh.

    Args:
        installation_id: Installation identifier such as SUN-001.
    """
    row = _read_installation(installation_id)
    if not row:
        return f"Cannot calculate metrics: no data found for {installation_id}."
    expected = float(row["expected_kwh"])
    actual = float(row["actual_kwh"])
    if expected <= 0:
        return "Cannot calculate performance because expected generation must be greater than zero."
    shortfall = max(expected - actual, 0.0)
    excess = max(actual - expected, 0.0)
    performance = (actual / expected) * 100
    loss_percent = (shortfall / expected) * 100
    return (
        f"Installation: {installation_id}\n"
        f"Expected: {expected:.2f} kWh\n"
        f"Actual: {actual:.2f} kWh\n"
        f"Energy shortfall: {shortfall:.2f} kWh\n"
        f"Generation performance: {performance:.1f}%\n"
        f"Shortfall percentage: {loss_percent:.1f}%\n"
        f"Above-expected generation: {excess:.2f} kWh"
    )

@tool
def get_investigation_evidence(installation_id: str) -> str:
    """Retrieve recorded weather, cleaning and inverter evidence to help investigate possible causes.

    Args:
        installation_id: Installation identifier such as SUN-001.
    """
    row = _read_installation(installation_id)
    if not row:
        return f"No investigation evidence found for {installation_id}."
    return (
        f"Recorded weather: {row['weather_condition']}\n"
        f"Days since panel cleaning: {row['days_since_cleaning']}\n"
        f"Recorded inverter alert: {row['inverter_alert']}\n"
        f"Maintenance note: {row['maintenance_note']}\n"
        "Important: these are observations only. Do not claim a component is faulty unless "
        "the recorded evidence proves it."
    )

def save_investigation_report(report: dict) -> None:
    """Save the investigation report after the workflow completes."""
    DATA_DIR.mkdir(exist_ok=True)
    fields = [
        "installation_id", "date", "expected_kwh", "actual_kwh",
        "shortfall_kwh", "performance_percent", "possible_causes",
        "evidence", "recommendation", "owner_decision"
    ]
    is_new = not REPORTS_FILE.exists()
    with REPORTS_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if is_new:
            writer.writeheader()
        writer.writerow({key: report.get(key, "") for key in fields})

def save_maintenance_request(report: dict) -> None:
    """Create a maintenance request record only after owner approval."""
    DATA_DIR.mkdir(exist_ok=True)
    fields = ["installation_id", "date", "priority", "issue_summary", "recommended_action", "status"]
    is_new = not TICKETS_FILE.exists()
    with TICKETS_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if is_new:
            writer.writeheader()
        writer.writerow({
            "installation_id": report.get("installation_id", ""),
            "date": report.get("date", ""),
            "priority": report.get("priority", "Review"),
            "issue_summary": report.get("issue_summary", ""),
            "recommended_action": report.get("recommendation", ""),
            "status": "Owner-approved request - pending technician review",
        })
