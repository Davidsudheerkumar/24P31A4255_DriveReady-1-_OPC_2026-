# SolarSentry AI — Day 7: Handoffs and Owner Approval

**Project:** Autonomous Solar Performance Monitoring & Revenue Recovery Agent  
**Purpose of this build:** adapt the Day 7 workshop's VS Code setup, shared state, checkpoints, `interrupt()` / resume, and owner approval graph to SolarSentry AI.

## What this version does

1. Reads a site's latest generation record from `data/solar_readings.csv`.
2. Validates numeric fields instead of silently treating missing or invalid values as zero.
3. Calculates generation shortfall, performance percentage, anomaly level, and indicative revenue impact.
4. Reads matching maintenance notes.
5. Uses the configured Groq model to prepare an evidence-led incident report.
6. Pauses the LangGraph workflow and asks the owner to approve or decline.
7. Writes `data/incident_reports.csv` only through the Operations node after approval.

Possible causes such as dust, shading, weather, or inverter issues are hypotheses unless the supplied records prove them. The indicative revenue estimate is not proof of an actual financial loss or guaranteed recovery. Physical inspection and electrical work must be handled by a qualified solar technician.

## Project structure

```text
SolarSentryAI_Day7/
├── app.py                  # terminal entry point; resumes after owner decision
├── graph.py                # LangGraph state, nodes, edges, interrupt and checkpoint
├── agents.py               # evidence-led report generation
├── tools.py                # Groq connection and LangChain tools
├── solar_data.py           # CSV validation, calculations and report storage
├── requirements.txt
├── .env.example
├── .gitignore
├── data/
│   ├── solar_readings.csv
│   └── maintenance_log.csv
└── tests/
    └── test_solar_data.py
```

## 1. Windows PowerShell setup

Open this folder in VS Code, then open **Terminal → New Terminal**.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in that terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 2. Configure Groq securely

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace `your_groq_api_key` with your own Groq API key. Never paste the key into Python code or upload `.env` to GitHub. `.gitignore` already excludes it.

## 3. Run the application

```powershell
python app.py
```

Try:

```text
Create incident report for SITE-001
```

The graph prepares a report and pauses. Type `yes` to save it, or `no` to decline. Then inspect `data/incident_reports.csv`.

Also try `Create incident report for SITE-002` and `Create incident report for SITE-003`.

## 4. Test the data layer

```powershell
pytest -q
```

These tests cover the shortfall and impact calculations, unknown sites, invalid numeric data, site-specific maintenance history, and report writing.

## 5. Understand the graph

```text
START
  |
  v
prepare_report  -- no valid site data --> END
  |
  v
owner_approval  (interrupt: pause and wait)
  |
  +---- yes ----> operations ----> END
  |
  +---- no -----> decline -------> END
```

The shared `SolarSentryState` carries the message, site ID, report, approval decision and final reply between nodes. Agents do not call each other directly; each node reads and writes the shared state.

## 6. Important checkpoint note

This Day 7 learning build uses `InMemorySaver`, matching the workshop's class exercise. The paused state survives while this Python process remains running, but it is lost if the process stops. Before using this approval flow in a long-running Telegram bot or vendor deployment, replace it with a database-backed checkpointer and persist pending requester/approval metadata. Do not describe the in-memory checkpoint as restart-safe.

## Day 7 mapping

| Workshop concept | SolarSentry implementation |
|---|---|
| Colab → VS Code | This folder-based Python project |
| `.venv`, `.env`, `.gitignore` | Isolated dependencies and protected Groq key |
| Split agents | Report preparation, owner approval, Operations, decline |
| Hand-off through state | `SolarSentryState.report` |
| Checkpoint | `InMemorySaver` with a unique `thread_id` per request |
| Human in the loop | Owner sees the report and decides yes/no |
| `interrupt()` / resume | `Command(resume=answer)` with the same config |
| Approval graph | Only the approved branch reaches Operations |

## Scope

This is a Day 7 local workflow build based on the sample CSV records. It is not yet a live inverter integration, live weather integration, maintenance dispatch system, or production database. Do not claim live data unless a real integration is connected and tested.
