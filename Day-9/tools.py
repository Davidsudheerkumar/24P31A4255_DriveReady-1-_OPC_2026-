import csv
import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
log = logging.getLogger("solarsentry")

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing. Add your NEW Groq key to the local .env file.")

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0.2,
    max_retries=3,
)

DATA_DIR = BASE_DIR / "data"
READINGS_FILE = DATA_DIR / "solar_readings.csv"
MAINTENANCE_FILE = DATA_DIR / "maintenance_log.csv"
REPORTS_FILE = DATA_DIR / "incident_reports.csv"


def _read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def _number(row: dict, key: str, default: float = 0.0) -> float:
    try:
        return float(row.get(key, default) or default)
    except (TypeError, ValueError):
        return default


def analyze_site(site_id: str) -> dict:
    rows = [r for r in _read_csv(READINGS_FILE) if r.get("site_id", "").strip().lower() == site_id.strip().lower()]
    if not rows:
        return {"found": False, "site_id": site_id, "message": f"No generation records found for {site_id}."}

    row = rows[-1]
    expected = _number(row, "expected_kwh")
    actual = _number(row, "actual_kwh")
    tariff = _number(row, "tariff_per_kwh")
    shortfall = max(expected - actual, 0.0)
    loss_pct = (shortfall / expected * 100.0) if expected > 0 else 0.0
    revenue_impact = shortfall * tariff

    if expected <= 0:
        status = "INSUFFICIENT_DATA"
    elif loss_pct >= 25:
        status = "HIGH"
    elif loss_pct >= 10:
        status = "MEDIUM"
    else:
        status = "NORMAL"

    return {
        "found": True,
        "site_id": site_id,
        "date": row.get("date", "Unknown"),
        "expected_kwh": round(expected, 2),
        "actual_kwh": round(actual, 2),
        "shortfall_kwh": round(shortfall, 2),
        "performance_loss_percent": round(loss_pct, 2),
        "estimated_revenue_impact_rs": round(revenue_impact, 2),
        "tariff_per_kwh": round(tariff, 2),
        "status": status,
        "weather_note": row.get("weather_note", "Not provided"),
        "inverter_status": row.get("inverter_status", "Not provided"),
        "evidence_note": row.get("evidence_note", "Not provided"),
    }


def maintenance_context(site_id: str) -> list[dict]:
    return [r for r in _read_csv(MAINTENANCE_FILE) if r.get("site_id", "").strip().lower() == site_id.strip().lower()]


def save_incident_report(report: dict) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    fields = [
        "created_at", "site_id", "date", "status", "expected_kwh",
        "actual_kwh", "shortfall_kwh", "performance_loss_percent",
        "estimated_revenue_impact_rs", "investigation", "recommended_next_step",
    ]
    is_new = not REPORTS_FILE.exists()
    with REPORTS_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if is_new:
            writer.writeheader()
        writer.writerow({key: report.get(key, "") for key in fields})


@tool
def get_site_performance(site_id: str) -> str:
    """Get expected-versus-actual generation analysis for a solar site. site_id example: SITE-001."""
    return str(analyze_site(site_id))


@tool
def get_maintenance_history(site_id: str) -> str:
    """Retrieve maintenance notes for a solar installation. site_id example: SITE-001."""
    rows = maintenance_context(site_id)
    return str(rows[-5:]) if rows else f"No maintenance notes found for {site_id}."


@tool
def estimate_revenue_impact(site_id: str) -> str:
    """Estimate revenue impact in Indian rupees from the latest generation shortfall."""
    result = analyze_site(site_id)
    if not result.get("found"):
        return result["message"]
    return (f"Site {site_id}: shortfall {result['shortfall_kwh']} kWh; "
            f"estimated revenue impact Rs {result['estimated_revenue_impact_rs']} "
            f"using sample tariff Rs {result['tariff_per_kwh']}/kWh.")
