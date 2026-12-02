# ☀️ SolarSentry AI – Day 3: Building Your First AI Agent

### Understanding AI Agents, Agent Architecture, Agent Loops & LangChain

SolarSentry AI is an AI-powered solar performance monitoring assistant designed to help solar businesses understand energy generation problems, identify performance shortfalls, and explore possible causes using AI.

Day 3 focuses on understanding how AI agents work and building the foundation of SolarSentry AI using Python, Groq, and LangChain.

---

## 🎯 Day 3 Objectives

- Understand the difference between a chatbot and an AI agent.
- Learn the four main components of an AI agent.
- Understand the Agent Loop (Think → Act → Observe).
- Explore the three levels of AI.
- Understand when an agent is actually needed.
- Learn why LangChain is useful.
- Build a basic AI assistant using LangChain.
- Test the assistant using simple regression tests.

## 🧠 1. Chatbot vs AI Agent

A chatbot mainly responds to user questions, while an AI agent can use tools, make decisions, and perform tasks to achieve a goal.

**SolarSentry AI Example:**

A customer asks why solar generation is low.

- Chatbot: Explains possible reasons.
- AI Agent: Can check solar readings, calculate generation differences, investigate evidence, and recommend actions when connected to appropriate tools.

## ⚙️ 2. Four Parts of an AI Agent

| Component | Purpose | SolarSentry AI |
|---|---|---|
| Brain | Understands and reasons | Groq LLM |
| Instructions | Defines behavior | Solar monitoring system prompt |
| Tools | Performs tasks | Solar data and calculation functions (future integration) |
| Memory | Remembers context | Conversation history |

## 🔄 3. Agent Loop

An AI agent follows a continuous process:

**Think → Act → Observe → Repeat**

SolarSentry AI example:

1. Think: Understand why generation is low.
2. Act: Request solar performance data.
3. Observe: Examine the available readings.
4. Repeat: Investigate further if information is missing.

## 🤖 4. Three Levels of AI

- **Traditional AI:** Uses predefined rules and calculations.
- **Generative AI:** Understands questions and generates responses.
- **Agentic AI:** Uses reasoning and tools to complete tasks.

SolarSentry AI combines AI-generated explanations with deterministic calculations as the project develops.

## 🛠️ 5. Agent or Not?

Not every problem needs an AI agent.

For example:
- Calculating energy shortfall requires a simple Python function.
- Explaining possible performance problems can use an LLM.
- Investigating multiple data sources and coordinating actions may require an AI agent.

The goal is to use the simplest solution that works.

## 🔗 6. Why LangChain?

LangChain helps connect language models with prompts, tools, and other application components.

In SolarSentry AI, LangChain is used to initialize and communicate with the Groq language model.

## 💻 7. LangChain Implementation

Technologies used:

- Python
- LangChain
- LangChain-Groq
- Groq API
- Google Colab

The basic implementation initializes the model using:

```python
from google.colab import userdata
from langchain_groq import ChatGroq

GROQ_API_KEY = userdata.get("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=GROQ_API_KEY,
    temperature=0.3
)

response = llm.invoke(
    "Our solar installation expected 25 kWh "
    "but generated only 16 kWh. Analyze the performance."
)

print(response.content)
```

## 🧪 8. Testing the AI Assistant

A simple testing approach was introduced using `tests.csv`.

The tests check whether the assistant responds with expected information.

Example test scenarios:

| Test | Expected result |
|---|---|
| Calculate energy shortfall | 9 kWh |
| Explain low generation | Possible causes |
| Identify missing information | Missing solar readings or evidence |
| Explain SolarSentry AI | Solar monitoring assistant |

Testing helps identify unexpected responses and improve the system prompt.

---

## 📊 Sample Solar Installation Data

The project uses sample data for demonstration.

| Parameter | Sample Value |
|---|---:|
| Installation ID | SUN-001 |
| Location | Rajahmundry |
| Expected Generation | 25 kWh |
| Actual Generation | 16 kWh |
| Energy Shortfall | 9 kWh |

**Calculation:**

Energy Shortfall = Expected Generation − Actual Generation

25 − 16 = **9 kWh**

Possible causes include dust accumulation, shading, weather conditions, and inverter problems. These are investigation possibilities, not confirmed faults.

---

## 🧰 Technologies & Tools

- Python
- Google Colab
- Groq API
- OpenAI-compatible GPT model (`openai/gpt-oss-20b`)
- LangChain
- LangChain-Groq
- CSV testing

## 🚀 How to Run

1. Open the Day 3 notebook in Google Colab.
2. Install the required packages:

```python
!pip install -q -U langchain langchain-groq
```

3. Add `GROQ_API_KEY` in Google Colab Secrets.
4. Enable notebook access for the secret.
5. Initialize the Groq model.
6. Run the SolarSentry AI assistant.
7. Execute the test cases and check the responses.

## 📌 Day 3 Outcome

Successfully explored the fundamentals of AI agents and created the initial SolarSentry AI assistant using LangChain and Groq.

The implementation establishes the foundation for future agent development. It currently uses demonstration data and does not connect to live solar installations, inverter APIs, weather services, or maintenance databases.

## 🔮 What's Next?

**Day 4 – Connecting AI Agents with Tools**

Planned development:
- Create Python tools for retrieving solar data.
- Calculate solar performance automatically.
- Connect tools with the AI agent.
- Enable the agent to investigate solar performance issues using available evidence.

---

**Project:** SolarSentry AI  
**Domain:** Solar Energy & Agentic AI  
**Day:** 03  
**Focus:** AI Agents, LangChain & Agent Architecture

*Building smarter AI solutions for solar energy monitoring! ☀️*

