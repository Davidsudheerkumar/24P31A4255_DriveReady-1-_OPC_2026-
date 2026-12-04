# SolarSentry AI — Day 8: An AI Workforce with a Supervisor

SolarSentry AI monitors solar installations, compares expected and actual energy generation,
calculates generation shortfall, investigates possible causes using recorded evidence, and
asks the owner before creating a maintenance request.

This Day 8 version adapts the workshop's multi-agent supervisor pattern to the SolarSentry
project. It uses a local CSV sample dataset; it does **not** connect to live inverters,
weather services, or technician systems.

## 1. Team roles

| Role | Responsibility | Writes |
|---|---|---|
| Monitoring Specialist | Reads installation readings and calculates performance | `metrics`, `error` |
| Investigation Specialist | Checks recorded weather, cleaning and inverter evidence; explains possible causes | `investigation_text`, `report` |
| Supervisor | Routes work in a controlled order | `next` |
| Owner Approval | Pauses the graph and asks before creating a maintenance request | `approved` |
| Operations | Saves the report and owner-approved maintenance request | CSV files |
| Decline | Saves the investigation report but does not create a maintenance request | CSV report |

### Safety rules

- The monitoring specialist calculates kWh and percentages using Python, not an LLM.
- The investigation specialist must use recorded evidence.
- Dust, shading, weather, and inverter/electrical issues are possibilities, not confirmed faults.
- No maintenance request is saved until the owner answers **yes**.
- Approval creates a local request record only. It does not dispatch a technician or repair equipment.

## 2. Project structure

```text
SolarSentryAI_Day8/
│
├── app.py
├── team.py
├── agents.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
└── data/
    └── solar_readings.csv
```

The structure follows the workshop flow:

`tools.py` → `agents.py` → `team.py` → `app.py`

## 3. Setup in VS Code (Windows)

Open the project folder in VS Code. Open Terminal and run:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create a file named `.env` in the project root. Copy the values from `.env.example` and add your own Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Do not upload `.env` to GitHub.

## 4. Run the project

```powershell
python app.py
```

Try:

```text
SUN-001
```

SolarSentry reads the sample row, calculates the shortfall, investigates recorded evidence,
and asks whether the owner approves creating a maintenance request.

Type `yes` to save both the investigation report and maintenance request. Type `no` to save
only the report.

## 5. Sample data and expected calculation

For `SUN-001`:

- Expected generation: 25 kWh
- Actual generation: 16 kWh
- Shortfall: 9 kWh
- Shortfall percentage: 36%
- Performance: 64%

The dataset records partly cloudy weather, 28 days since panel cleaning, and no inverter alert.
These facts do not prove the cause of the shortfall. The agent must explain uncertainty and
recommend an appropriate inspection or additional data.

## 6. Output files

After running the workflow:

- `data/investigation_reports.csv` stores the investigation and owner decision.
- `data/maintenance_requests.csv` is created only after owner approval.
- `team.log` records supervisor routing and specialist activity.

These generated files are ignored by Git (except the sample input CSV).

## 7. Day 8 concepts demonstrated

1. Role cards: each specialist has a narrow job and limited tools.
2. Shared-state contract: `TeamState` documents which node writes and reads each field.
3. Supervisor pattern: the supervisor routes the workflow.
4. Code rules first: monitoring and investigation order is enforced before model judgement.
5. Human-in-the-loop: `interrupt()` pauses for owner approval; `Command(resume=...)` continues.
6. Recursion limit: the app catches `GraphRecursionError`.
7. Logging: `team.log` records routing and execution events.

## 8. Important limitations

This is a learning prototype using sample CSV data. It is not real-time monitoring and does not
diagnose hardware faults. For a production system, connect authenticated inverter telemetry,
validated weather data, maintenance records, access controls, and a technician workflow.
