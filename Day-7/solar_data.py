"""Data access and deterministic calculations for SolarSentry AI Day 7."""
from __future__ import annotations

import csv
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
READINGS_FILE = DATA_DIR / "solar_readings.csv"
MAINTENANCE_FILE = DATA_DIR / "maintenance_log.csv"
REPORTS_FILE = DATA_DIR / "incident_reports.csv"


class DataValidationError(ValueError):
    """Raised when a solar reading is incomplete or invalid."""


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def _required_number(row: dict[str, str], key: str) -> float:
    raw = row.get(key, "")
    if raw is None or str(raw).strip() == "":
        raise DataValidationError(f"Missing required numeric field: {key}")
    try:
        value = float(raw)
    except (TypeError, ValueError) as exc:
        raise DataValidationError(f"Field {key} must be numeric; received {raw!r}") from exc
    if value < 0:
        raise DataValidationError(f"Field {key} cannot be negative")
    return value


def analyze_site(site_id: str, readings_file: Path = READINGS_FILE) -> dict[str, Any]:
    """Analyse the latest matching record; never silently turn bad data into zero."""
    requested = site_id.strip().upper()
    if not requested:
        raise DataValidationError("A site ID is required")

    rows = [r for r in read_csv(readings_file)
            if (r.get("site_id") or "").strip().upper() == requested]
    if not rows:
        return {"found": False, "site_id": requested,
                "message": f"No generation records found for {requested}."}

    row = rows[-1]
    expected = _required_number(row, "expected_kwh")
    actual = _required_number(row, "actual_kwh")
    tariff = _required_number(row, "tariff_per_kwh")
    if expected <= 0:
        raise DataValidationError("expected_kwh must be greater than zero")

    shortfall = max(expected - actual, 0.0)
    performance = min(actual / expected * 100.0, 100.0) if actual <= expected else actual / expected * 100.0
    loss_percent = max(100.0 - performance, 0.0)
    if loss_percent >= 25:
        status = "HIGH"
    elif loss_percent >= 10:
        status = "MEDIUM"
    else:
        status = "NORMAL"

    return {
        "found": True,
        "site_id": requested,
        "date": row.get("date", "Unknown"),
        "expected_kwh": round(expected, 2),
        "actual_kwh": round(actual, 2),
        "shortfall_kwh": round(shortfall, 2),
        "performance_percent": round(performance, 2),
        "performance_loss_percent": round(loss_percent, 2),
        "tariff_per_kwh": round(tariff, 2),
        "estimated_revenue_impact_rs": round(shortfall * tariff, 2),
        "status": status,
        "weather_note": row.get("weather_note") or "Not provided",
        "inverter_status": row.get("inverter_status") or "Not provided",
        "evidence_note": row.get("evidence_note") or "Not provided",
        "data_source": str(readings_file.name),
        "impact_note": "Indicative estimate only; not proof of actual financial loss or guaranteed recovery.",
    }


def maintenance_context(site_id: str, maintenance_file: Path = MAINTENANCE_FILE) -> list[dict[str, str]]:
    requested = site_id.strip().upper()
    return [r for r in read_csv(maintenance_file)
            if (r.get("site_id") or "").strip().upper() == requested]


def save_incident_report(report: dict[str, Any], reports_file: Path = REPORTS_FILE) -> None:
    """Append a report. This function is called only by the post-approval node."""
    reports_file.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "created_at", "site_id", "date", "status", "expected_kwh", "actual_kwh",
        "shortfall_kwh", "performance_percent", "performance_loss_percent",
        "tariff_per_kwh", "estimated_revenue_impact_rs", "investigation",
        "recommended_next_step", "approval_status",
    ]
    exists = reports_file.exists() and reports_file.stat().st_size > 0
    with reports_file.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        if not exists:
            writer.writeheader()
        row = {key: report.get(key, "") for key in fields}
        row["approval_status"] = "APPROVED"
        writer.writerow(row)


def utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")
