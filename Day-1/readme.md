
# ☀️ SolarSentry AI
### AI-Powered Solar Performance Monitoring & Investigation Assistant

<p align="center">
  <strong>Smarter Solar Monitoring. Faster Problem Detection. Better Energy Performance.</strong>
</p>

---

## 📌 Project Overview

**SolarSentry AI** is an AI-powered solar performance monitoring assistant designed to help solar businesses understand and investigate solar energy generation problems.

It uses a Large Language Model (LLM) through the Groq API to analyze solar performance scenarios, calculate energy shortfalls, identify possible causes, and recommend maintenance actions.

This project is developed as part of my **Agentic AI learning journey**.

## 🎯 Day 1 – How LLMs Work and Your First API Call

The main objective of Day 1 is to understand how Large Language Models work and make the first API call using Python.

### What I Implemented

- Installed and configured the OpenAI Python library.
- Connected to the Groq API using an API key stored in Google Colab Secrets.
- Initialized the LLM client.
- Configured the `openai/gpt-oss-20b` model.
- Created a system prompt to define the SolarSentry AI assistant's role.
- Sent a solar performance-related question to the model.
- Received and displayed the AI-generated response.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Google Colab | Cloud-based coding environment |
| OpenAI Python SDK | API communication |
| Groq API | Access to the language model |
| GPT-OSS 20B | AI response generation |

## ⚙️ Project Setup

### Step 1: Install the required library

```python
!pip install -q openai
```

### Step 2: Import libraries

```python
from google.colab import userdata
from openai import OpenAI
```

### Step 3: Configure the Groq API client

```python
client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)
```

### Step 4: Send the first SolarSentry AI request

```python
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "You are SolarSentry AI, an intelligent solar performance monitoring assistant. You help solar businesses monitor energy generation, detect performance problems, investigate possible causes such as dust, shading and inverter faults, and recommend maintenance actions. Never invent readings or confirm faults without evidence."
        },
        {
            "role": "user",
            "content": "Our solar installation was expected to generate 25 kWh per day, but actual generation is only 16 kWh. Analyze the solar performance, calculate the energy shortfall and suggest possible reasons."
        },
    ],
)

print(response.choices[0].message.content)
```

## 🔍 Example Use Case

**Scenario:** A solar installation is expected to generate 25 kWh per day, but its actual generation is only 16 kWh.

**SolarSentry AI investigates:**

- Expected energy generation: 25 kWh
- Actual energy generation: 16 kWh
- Energy shortfall: 9 kWh
- Performance shortfall: 36%

The AI can suggest possible factors such as:
- Dust accumulation on solar panels.
- Shading from nearby objects.
- Inverter or electrical issues.
- Weather-related reduction in sunlight.

*These are possible explanations, not confirmed faults. Actual diagnosis requires supporting installation data.*

## 🔐 API Key Configuration

To run this project in Google Colab:

1. Open your Google Colab notebook.
2. Click the **Secrets** (key icon) in the left sidebar.
3. Add a new secret named `GROQ_API_KEY`.
4. Paste your Groq API key as its value.
5. Enable notebook access for the secret.

**Security Note:** Never upload your API key directly into GitHub or share it publicly.

## 📈 Future Enhancements

SolarSentry AI will gradually evolve into an autonomous solar monitoring and investigation system.

Planned features:

- [ ] Solar generation data collection.
- [ ] Expected vs. actual energy comparison.
- [ ] Automatic performance anomaly detection.
- [ ] Weather and maintenance data analysis.
- [ ] Evidence-based fault investigation.
- [ ] Energy loss and revenue impact estimation.
- [ ] Maintenance recommendations.
- [ ] Human approval before sensitive actions.
- [ ] Automated solar performance reports.

## 📂 Project Structure

```text
SolarSentry-AI/
│
├── Day-1/
│   └── SolarSentry_Day1.ipynb
│
├── README.md
│
└── requirements.txt
```

## 💡 Project Vision

The vision of SolarSentry AI is to help solar businesses identify performance problems early, reduce energy losses, improve maintenance decisions, and maximize solar installation efficiency.

**From solar data to intelligent decisions!** ☀️

---

## 👨‍💻 Developer

**David Sudheer Kumar**

B.Tech – Computer Science and Engineering (AI & ML)

Interested in Artificial Intelligence, Machine Learning, Python, and Agentic AI.

---

<p align="center">
  ⭐ <strong>SolarSentry AI – Making Solar Energy Smarter with AI!</strong> ⭐
</p>
