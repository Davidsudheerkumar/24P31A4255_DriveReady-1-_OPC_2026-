# LeakGuard AI – Day 4: Agent Tools, Structured Output & Google Sheets

## Project Overview

**LeakGuard AI** is an AI-powered business revenue leakage detection and prevention system designed for supermarkets and retail businesses.

It helps identify possible business losses such as:

- Stock discrepancies
- Duplicate refunds
- Unmatched payments
- Unusual discounts

The system uses AI tools to investigate incidents, calculate possible financial exposure, organize incident information, and recommend corrective actions.

Sensitive actions require human review before approval.

## Day 4 Objectives

The main goal of Day 4 is to understand how AI agents use tools to perform practical tasks.

In this exercise, I worked on:

1. Creating custom Python tools using LangChain's `@tool` decorator.
2. Calculating stock loss and duplicate refund exposure.
3. Extracting structured incident information using Pydantic.
4. Connecting Google Sheets to store incident records.
5. Creating an AI agent that can use multiple tools.
6. Understanding tool descriptions, errors, and agent execution traces.

## Technologies Used

- Python
- Google Colab
- LangChain
- LangChain Groq
- Groq LLM
- Pydantic
- Pandas
- Google Sheets
- gspread

## Project Workflow

```text
Business Incident
       |
       v
AI Incident Extraction
       |
       v
Structured Output
(Pydantic Model)
       |
       v
Incident Classification
       |
       v
Select Required Tool
       |
       +----------------------+
       |                      |
       v                      v
Stock Loss Calculator   Refund Calculator
       |                      |
       +----------+-----------+
                  |
                  v
        Calculate Exposure
                  |
                  v
       Log Incident in Sheets
                  |
                  v
          Human Review
                  |
                  v
       Recommended Action
```

## Tasks Completed

### 1. Custom Python Tools

Created two custom tools using the `@tool` decorator.

**Stock Loss Calculator**

Function:

`calculate_stock_loss(item, expected_stock, actual_stock)`

Purpose:
- Compare expected stock with actual stock.
- Calculate missing quantity.
- Estimate stock loss using the item's unit price.

Formula:

```text
Missing Quantity = Expected Stock - Actual Stock

Stock Loss = Missing Quantity × Unit Price
```

**Duplicate Refund Calculator**

Function:

`calculate_refund_exposure(refund_amount, duplicate_count)`

Purpose:
- Calculate possible financial exposure from duplicate refunds.

Formula:

```text
Refund Exposure = Refund Amount × Duplicate Count
```

Here, duplicate count represents the number of extra duplicate refunds.

### 2. Structured Output with Pydantic

Created an `IncidentRecord` Pydantic model to organize business incident information.

It includes:

- Reported by
- Issue type
- Item name
- Expected stock
- Actual stock
- Refund amount
- Duplicate count
- Date
- Reference ID
- Evidence note

This helps convert unstructured customer or employee messages into organized data.

### 3. Google Sheets Integration

Connected Google Sheets using `gspread` and Google Colab authentication.

Created a spreadsheet named:

`LeakGuard AI Incident Records`

Incident details are stored as rows with fixed column names.

The system also maintains a review status:

`Needs human review`

### 4. Incident Logging Tool

Created a custom tool:

`log_incident()`

Purpose:

- Receive incident details.
- Validate the information.
- Store the incident in Google Sheets.
- Mark the incident for human review.

### 5. Tool Description Experiment

Tested how tool names and descriptions affect an AI agent.

Experiment:

- Changed a descriptive tool name to `tool1`.
- Changed its description to `does stuff`.
- Tested the tool.
- Restored the meaningful name and description.

**Learning:** Clear tool names and descriptions help an AI agent understand when and how to use a tool.

### 6. AI Agent with Multiple Tools

Created an AI agent using LangChain's `create_agent`.

The agent can use:

- Stock loss calculator
- Refund exposure calculator
- Incident logging tool

The system instructions tell the agent not to invent missing information, make unsupported fraud accusations, or perform sensitive actions without human review.

### 7. Agent Execution Trace

Inspected the agent's messages and tool calls using `pretty_print()`.

This helped understand:

- What the user asked.
- How the AI responded.
- Which tool was selected.
- What information was passed to the tool.
- What result the tool returned.

## Example

**Input:**

```text
Our supermarket expected 100 rice packets,
but only 92 packets are available.
The unit price is ₹60.
```

**Calculation:**

```text
Expected Stock = 100
Actual Stock = 92
Missing Quantity = 8
Unit Price = ₹60

Stock Loss = 8 × 60
           = ₹480
```

**Result:** Estimated stock loss is ₹480.

*Note: ₹60 is a demonstration unit price. Actual calculations should use the business's real catalogue prices.*

## Important Safety Rules

- Do not invent missing incident details.
- Do not automatically accuse employees or customers of fraud.
- Use evidence before recommending corrective actions.
- Keep sensitive actions under human approval.
- Mark newly logged incidents as `Needs human review`.

## Learning Outcomes

After completing Day 4, I learned:

- How AI agents use Python tools.
- How to create custom tools using LangChain.
- How to use Pydantic for structured data.
- How to connect Google Sheets with Python.
- How to store incident records automatically.
- How an AI agent selects and executes tools.
- Why meaningful tool descriptions are important.
- How to inspect agent execution traces.

## Future Improvements

- Connect real supermarket inventory data.
- Add payment and refund verification.
- Build a dashboard for incident monitoring.
- Add more financial leakage detection tools.
- Generate downloadable incident reports.
- Add role-based human approval.

## Conclusion

Day 4 helped me understand how AI agents can use external tools to perform real business tasks.

I built the basic LeakGuard AI workflow with custom calculation tools, structured incident extraction, Google Sheets integration, and an AI agent.

The project focuses on detecting possible revenue leakage, calculating financial exposure, and keeping humans involved in important decisions.

---

**Project:** LeakGuard AI  
**Domain:** Supermarket / Retail  
**Focus:** Agentic AI, Tool Calling, Structured Output, and Business Revenue Leakage Detection
