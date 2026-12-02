# ☀️ SolarSentry AI – Google Sheets Integration

## 📌 Project Overview

SolarSentry AI is an AI-powered solar performance monitoring and investigation assistant. It helps solar businesses monitor energy generation, identify performance issues, calculate energy shortfalls, and maintain investigation reports.

In this stage, I integrated **Google Sheets with Python using Google Colab and gspread** to store and manage solar investigation records.

## 🎯 Objectives

- Connect Google Colab to a Google account.
- Authenticate and access Google Sheets.
- Automatically create a Google Spreadsheet.
- Create a worksheet for solar investigations.
- Add structured column headings.
- Save solar performance investigation records.
- Retrieve and verify saved records.

## 🛠️ Technologies Used

- Python
- Google Colab
- Google Sheets
- gspread
- Google Authentication

## ⚙️ Implementation Steps

### 1. Install Required Packages

Installed the required Python libraries:

```python
!pip install -q -U gspread google-auth
```

### 2. Google Account Authentication

Authenticated Google Colab using Google authentication and connected to Google Sheets through `gspread`.

### 3. Create Google Spreadsheet

Created a new spreadsheet named:

**SolarSentry AI - Investigation Reports**

Created a worksheet named:

**Solar Investigations**

### 4. Add Column Headings

The worksheet contains the following columns:

| Column | Description |
|---|---|
| Installation ID | Unique solar installation identifier |
| Date | Investigation date |
| Location | Installation location |
| Expected Generation | Expected daily energy in kWh |
| Actual Generation | Actual daily energy in kWh |
| Energy Shortfall | Difference between expected and actual generation |
| Performance | Solar generation performance percentage |
| Possible Causes | Potential reasons for low generation |
| Missing Information | Data required for further investigation |
| Recommended Actions | Suggested corrective actions |

### 5. Save Investigation Records

Added a sample solar investigation record to Google Sheets.

**Sample installation details:**

- Installation ID: SUN-001
- Location: Rajahmundry
- Expected Generation: 25 kWh
- Actual Generation: 16 kWh
- Energy Shortfall: 9 kWh
- Performance: 64%

### 6. Verify Saved Records

Retrieved the stored records using `get_all_records()` to verify that the data was successfully saved.

## 📊 Sample Output

| Metric | Value |
|---|---:|
| Expected Generation | 25 kWh |
| Actual Generation | 16 kWh |
| Energy Shortfall | 9 kWh |
| Performance | 64% |

## 🔄 Workflow

```text
Google Colab
     |
     v
Google Authentication
     |
     v
Connect using gspread
     |
     v
Create Google Spreadsheet
     |
     v
Create Solar Investigations Worksheet
     |
     v
Add Column Headings
     |
     v
Save Investigation Records
     |
     v
Verify Stored Data
```

## 🚀 Project Benefits

- Centralized storage of solar investigation reports.
- Organized solar installation records.
- Easy access to historical investigation data.
- Simple record management through Google Sheets.
- Foundation for future automated reporting.

## 🔮 Future Improvements

- Connect Google Sheets directly with the SolarSentry AI agent.
- Automatically save AI-generated investigation reports.
- Store multiple solar installation records.
- Add performance analytics and visualizations.
- Integrate real inverter, weather, and maintenance data sources.

## ⚠️ Note

The current implementation uses sample solar installation data for demonstration. It does not yet connect to live solar monitoring systems.

## 👨‍💻 Project

**SolarSentry AI – AI-Powered Solar Performance Monitoring and Investigation Assistant**

Developed using Python, LangChain, Groq, Google Colab, and Google Sheets.

---

*Building smarter solar monitoring through Agentic AI.* ☀️
