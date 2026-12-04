# SolarSentry AI — Telegram Bot Demo

SolarSentry AI is an AI-powered solar performance monitoring and revenue-impact investigation prototype. **Telegram is the user interface**. VS Code is only used to install dependencies and keep the bot running.

## Demo workflow

1. User sends `/check SITE-001` or `/report SITE-001` to the Telegram bot.
2. The workflow reads the sample solar generation and maintenance CSV files.
3. It compares expected and actual generation and calculates the shortfall and sample revenue impact.
4. The Groq-powered agent explains the evidence and possible causes without presenting unverified causes as facts.
5. For `/report`, the bot sends the report preview to the configured owner.
6. The owner presses **Approve report** or **Decline** in Telegram.
7. Only an approved report is saved to `data/incident_reports.csv`.

## Requirements

- Windows 10/11
- Python 3.10 or newer (Python 3.13 recommended if available)
- VS Code with Python extension
- A NEW Groq API key
- A NEW Telegram bot token from @BotFather
- The owner's Telegram private chat ID

## 1. Extract and open

Extract the ZIP. In VS Code select **File → Open Folder** and open `SolarSentryAI_TelegramBot`.

## 2. Create a virtual environment

Open **Terminal → New Terminal** and run:

```powershell
python --version
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation in this terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 3. Install packages

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Configure secrets

Copy the template:

```powershell
Copy-Item .env.example .env
```

Open `.env` and enter your **newly generated** Groq key, **newly generated** Telegram bot token, and owner's private Telegram chat ID. Do not paste secrets into chat, screenshots, GitHub, or the README.

The owner must open the bot in Telegram and press **Start** once before the bot can send them approval requests. To obtain the owner's chat ID, start the bot and send `/myid`; copy the number shown into `OWNER_CHAT_ID` in `.env`, then stop and restart the bot.

## 5. Start the Telegram bot

In the VS Code terminal:

```powershell
python bot.py
```

Keep this terminal running. The actual demo interaction happens in Telegram.

## 6. Telegram demo commands

Open your bot in Telegram and press **Start**.

- `/start` — welcome and instructions
- `/sites` — show sample site summaries
- `/check SITE-001` — ask the AI to investigate performance
- `/report SITE-001` — prepare an incident report and request owner approval
- `/myid` — show the current chat ID

You can also send ordinary text such as `Check performance for SITE-001`.

## Recommended live presentation

1. Send `/sites` and show the three sample solar installations.
2. Send `/check SITE-001`. Explain that expected generation is 100 kWh and actual generation is 70 kWh.
3. Explain that the shortfall is 30 kWh (30%). The sample tariff is ₹8/kWh, so the estimated revenue impact is ₹240.
4. Send `/report SITE-001`.
5. Show the incident report preview sent to the owner account.
6. Press **Approve report** from the configured owner Telegram account.
7. Show the confirmation in Telegram and open `data/incident_reports.csv` in VS Code to show the saved report.
8. Optionally use `/check SITE-002` to demonstrate a site performing close to expected output.

## Sample data

`data/solar_readings.csv` and `data/maintenance_log.csv` are demonstration records, not live inverter telemetry. `SITE-001` has a maintenance note about dust accumulation, but cleaning is not confirmed. The AI must describe dust as a possible factor, not a proven cause. `SITE-003` has an inverter warning in the sample record.

## Important limitations

- This is a prototype using sample CSV data. It is not connected to live solar hardware.
- Revenue impact is an estimate based on sample tariff data, not verified financial loss.
- The bot uses an in-memory approval checkpoint. Keep the VS Code process running until pending approval requests are handled. Restarting the bot clears pending approvals.
- Approved reports are saved locally to `data/incident_reports.csv`. Google Sheets and Gmail are not connected in this Telegram package yet. Google Sheets additionally requires the service-account JSON key file, not just a Sheet ID.
- The system does not control or repair electrical equipment. Physical inspections and repairs must be performed by qualified technicians.
