# ☀️ SolarSentry AI – Day 6
## Workflows, Planning and LangGraph

### 📌 Project Overview
SolarSentry AI is an AI-powered solar performance monitoring and investigation assistant. It helps solar businesses analyze energy generation, identify performance issues, calculate energy shortfalls, and retrieve solar-related knowledge.

In Day 6, SolarSentry AI was upgraded from a single-agent approach to a **multi-agent workflow using LangGraph**. Different specialist agents handle different types of user requests.

### 🎯 Day 6 Objectives
- Understand the difference between workflows and agents.
- Learn AI planning approaches.
- Build a simple Python-based router.
- Understand state management in LangGraph.
- Create nodes and edges.
- Implement conditional routing.
- Visualize and execute a LangGraph workflow.
- Integrate specialist AI agents into a workflow.

### 🛠️ Technologies Used
- Python
- Google Colab
- LangChain
- LangGraph
- Groq API
- Pydantic
- `openai/gpt-oss-20b`

### 🧠 Concepts Implemented

**1. Workflows vs Agents**

Understood how workflows coordinate predefined steps while agents use tools to perform tasks.

**2. Planning**

Explored different AI planning approaches:
- Chain of Thought (CoT)
- ReAct (Reason + Act)
- Plan-and-Execute

**3. Python Router**

Created a basic router to classify user requests and direct them to the appropriate processing function.

**4. State Management**

Created a `SolarState` structure using `TypedDict` to maintain workflow information, including:
- User message
- Detected intent
- Generated response

**5. Nodes and Edges**

Implemented LangGraph nodes for:
- Request classification
- Solar performance investigation
- Solar knowledge retrieval
- General conversation handling

**6. Conditional Routing**

Used conditional edges to select the appropriate specialist agent based on the detected user intent.

**7. Graph Visualization**

Visualized the workflow using Mermaid and LangGraph graph rendering.

**8. Agents Inside a Workflow**

Integrated two specialist agents:

- **Solar Investigation Agent:** Retrieves solar installation data, calculates energy shortfalls, and investigates performance issues.
- **Solar Knowledge Agent:** Searches the solar knowledge base using the existing RAG implementation.

A general response node handles greetings and unrelated requests.

### 🔄 SolarSentry AI Workflow

```text
             User Message
                   |
                   v
          Intent Classifier
                   |
          Conditional Router
             /     |      \
            /      |       \
           v       v        v
     Investigation Knowledge Other
        Agent       Agent    Handler
           \         |        /
            \        |       /
             v       v      v
              Final Response
```

### 🧪 Example Test Cases

| User Message | Expected Route |
|---|---|
| Investigate low generation of SUN-001 | Investigation Agent |
| What are the effects of dust on solar panels? | Knowledge Agent |
| Hello SolarSentry! | Other Handler |
| Calculate the energy shortfall for SUN-001 | Investigation Agent |
| What information is required to investigate an inverter problem? | Knowledge Agent |

### 📊 Sample Solar Installation

| Field | Sample Value |
|---|---|
| Installation ID | SUN-001 |
| Location | Rajahmundry |
| Expected Generation | 25 kWh |
| Actual Generation | 16 kWh |
| Energy Shortfall | 9 kWh |
| Performance | 64% |

*These are demonstration readings, not live solar installation data.*

### 🔐 Responsible AI and Safety
- Do not invent solar readings or maintenance records.
- Treat possible causes as hypotheses until verified.
- Clearly identify missing information.
- Do not claim that maintenance has been scheduled or customers have been contacted.
- Save investigation reports only when explicitly requested.

### 🚀 Day 6 Outcome

Successfully developed a LangGraph-based workflow that routes user requests to different specialist agents.

SolarSentry AI can now:
- Classify user requests.
- Route requests to the correct agent.
- Investigate solar generation problems.
- Retrieve solar knowledge through RAG.
- Handle general user messages.
- Visualize and stream workflow execution.

### ⚠️ Current Limitations
- Uses sample solar installation data.
- No live inverter or IoT integration.
- No live weather or maintenance-system integration.
- Workflow state is not yet configured with persistent conversation memory.
- Maintenance dispatch and other sensitive actions are not automated.

### 🔮 Next Step – Day 7
Continue developing SolarSentry AI with workflow hand-offs, human approval, and controlled execution of sensitive business actions.

---

**Project:** SolarSentry AI  
**Day:** 6 – Workflows, Planning and LangGraph  
**Environment:** Google Colab  
**LLM Provider:** Groq  
**Model:** `openai/gpt-oss-20b`
