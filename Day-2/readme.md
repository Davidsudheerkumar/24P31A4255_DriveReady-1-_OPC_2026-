# ☀️ SolarSentry AI
### AI-Powered Solar Performance Monitoring & Investigation Assistant

## 📌 Project Overview

**SolarSentry AI** is an AI-powered solar performance monitoring assistant designed to help solar businesses monitor energy generation, identify performance problems, investigate possible causes, and recommend suitable maintenance actions.

The system compares expected and actual solar energy generation, calculates energy shortfalls, and helps understand possible reasons for reduced performance, such as dust accumulation, shading, or inverter issues.

The main goal is to help solar businesses identify performance problems and understand their potential impact on energy generation and revenue.

## 🎯 Project Objectives

- Monitor solar energy generation.
- Compare expected and actual energy output.
- Calculate energy generation shortfalls.
- Identify and classify solar-related issues.
- Extract important solar information in JSON format.
- Maintain conversation history using Python.
- Recommend possible maintenance actions.
- Provide an AI-based assistant for solar businesses.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development environment |
| Groq API | Access to the language model |
| OpenAI Python SDK | Send requests to the Groq API |
| GPT-OSS-20B | AI language model |
| JSON | Structured data handling |
| Python Dictionaries | Store solar installation information |

## 📚 Work Completed

### Day 1 – How LLMs Work and Your First API Call

**Topics Covered:**
- Understanding Large Language Models (LLMs).
- Installing the OpenAI Python package.
- Connecting to the Groq API.
- Configuring the GPT-OSS-20B model.
- Creating system and user messages.
- Sending prompts to the AI model.
- Receiving and displaying AI responses.

**Project Implementation:**

Created the first SolarSentry AI assistant that analyzes a solar energy generation problem.

Example:

- Expected generation: 25 kWh/day
- Actual generation: 16 kWh/day
- Energy shortfall: 9 kWh/day

The AI assistant explains the performance difference and suggests possible reasons for reduced generation.

### Day 2 – Prompts, Memory and the Python Agents Need

**Topics Covered:**

1. **Messages and Roles**
   - System messages
   - User messages
   - Assistant messages

2. **System Prompt**
   - Role
   - Facts
   - Rules
   - Format

3. **Few-Shot Examples**
   - Learning from example inputs and outputs.
   - Classifying solar-related messages into categories.

4. **Asking for JSON**
   - Extracting solar installation information.
   - Generating structured JSON responses.
   - Using Python's `json` module.

5. **Memory by Hand**
   - Maintaining conversation history.
   - Storing previous user and assistant messages.
   - Managing recent conversation turns.

6. **Python Dictionaries and JSON**
   - Storing solar installation data.
   - Accessing and processing structured information.

7. **Functions, Type Hints and Docstrings**
   - Calculating energy loss.
   - Calculating solar performance.
   - Writing reusable Python functions.

8. **Decorators**
   - Understanding Python decorators.
   - Logging function execution.

9. **Exception Handling**
   - Using `try` and `except`.
   - Handling API errors and connection problems.

10. **Combined Build**
    - Combining prompts, memory, Python functions, and exception handling into a SolarSentry AI chatbot.

## ⚙️ Project Workflow

```text
User Input
    |
    v
SolarSentry AI Assistant
    |
    v
Understand the Solar Problem
    |
    v
Process Information Using Python
    |
    v
Analyze Expected vs Actual Generation
    |
    v
Calculate Energy Shortfall
    |
    v
Generate AI Response
    |
    v
Provide Possible Causes and Recommendations
```

## 🚀 How to Run the Project

This project is developed using Google Colab.

**Step 1: Open Google Colab**

Visit: https://colab.research.google.com/

**Step 2: Install the required package**

```python
!pip install -q openai
```

**Step 3: Configure the API Key**

1. Open Google Colab.
2. Select the Secrets option (key icon).
3. Add a secret named `GROQ_API_KEY`.
4. Enter your Groq API key.
5. Enable notebook access.

**Step 4: Run the Notebook**

Run the Day 1 and Day 2 code cells in their respective order.

## 📁 Project Structure

```text
SolarSentry-AI/
│
├── Day-1/
│   └── SolarSentry_Day1.ipynb
│
├── Day-2/
│   └── SolarSentry_Day2.ipynb
│
└── README.md
```

## 🔮 Future Enhancements

- Solar panel performance monitoring using real installation data.
- Integration of weather and inverter information.
- Automated detection of abnormal energy generation.
- Investigation of possible causes of performance problems.
- Estimation of energy and revenue losses.
- Knowledge retrieval using ChromaDB.
- Agentic AI workflows using LangGraph.
- Automated maintenance recommendations with human approval.

## 📌 Current Project Status

- [x] Day 1 – First LLM API connection.
- [x] Day 2 – Prompts, memory and Python fundamentals.
## 👨‍💻 Author

**David Sudheer Kumar**

B.Tech – Computer Science and Engineering (AI & ML)

Aditya College of Engineering and Technology

---

*SolarSentry AI – Making Solar Performance Smarter with AI.*
