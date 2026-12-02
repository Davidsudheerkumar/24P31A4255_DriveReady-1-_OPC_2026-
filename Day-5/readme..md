# ☀️ SolarSentry AI – Day 5: Memory and RAG

## An Agent That Remembers and Looks Things Up

### 📌 Project Overview

**SolarSentry AI** is an Agentic AI-powered solar performance monitoring and investigation assistant. It helps solar businesses monitor energy generation, identify performance issues, investigate possible causes, and recommend corrective actions.

In Day 5, we enhanced SolarSentry AI with **conversation memory and Retrieval-Augmented Generation (RAG)**. The agent can remember previous conversations, retrieve relevant solar knowledge, use tools to analyze installation data, and maintain investigation records during the current session.

---

## 🎯 Day 5 Objectives

- Understand the three types of memory used in AI agents.
- Implement conversation memory using LangGraph checkpointers.
- Understand why all knowledge should not be placed inside the prompt.
- Learn how embeddings represent text as numerical vectors.
- Create a vector database using ChromaDB.
- Split large documents into smaller chunks.
- Implement Retrieval-Augmented Generation (RAG).
- Combine tools, memory, knowledge, and the LLM into one SolarSentry AI agent.

---

## 📚 Topics Covered

### 1. Three Types of Memory

We explored three types of memory:

- **Conversation Memory:** Remembers previous messages in a conversation.
- **Customer / Installation Memory:** Stores information about solar installations and customers.
- **Knowledge Memory:** Stores useful solar maintenance and troubleshooting information.

### 2. Conversation Memory – Checkpointer and Thread ID

Implemented conversation memory using LangGraph's `InMemorySaver`.

Each conversation uses a unique thread ID to maintain its own conversation history.

Example:
- `SUN-001` – Conversation for installation SUN-001.
- `SUN-002` – Separate conversation for installation SUN-002.

### 3. Why Not Put Everything in the Prompt?

We learned that adding too much information to a system prompt can make it unnecessarily large.

Instead, RAG allows the agent to retrieve only the relevant information needed to answer a question.

### 4. Embeddings – Text Meaning into Numbers

Learned how embeddings convert text into numerical vectors.

These vectors help the system identify information with similar meanings, even when the exact words are different.

### 5. Vector Database – ChromaDB

Implemented a ChromaDB collection named:

`solarsentry_knowledge`

Added sample solar knowledge covering:

- Solar panel performance.
- Dust accumulation.
- Panel shading.
- Inverter problems.
- Weather conditions.
- Historical generation comparisons.
- Maintenance information.
- Safety precautions.
- Revenue-loss estimation.
- Missing information and fault verification.

### 6. Chunking – Splitting Documents

Implemented a Python function to split larger documents into smaller text chunks.

The function uses:
- Chunk size: 300 characters.
- Overlap: 50 characters.

This helps prepare longer solar maintenance documents for retrieval.

### 7. RAG – Retrieve, Then Answer

Created a solar knowledge retrieval tool using ChromaDB.

The agent can search for relevant solar information before generating an answer.

Example questions:
- What can cause low solar generation?
- How can dust affect solar panel performance?
- What information is required to investigate an inverter issue?

### 8. Single-Agent Sign-Off

Combined the main components into one SolarSentry AI agent:

- LLM (Groq)
- System instructions
- Solar performance tools
- Conversation memory
- ChromaDB knowledge retrieval
- Investigation logging

The agent can retrieve installation data, calculate energy performance, search solar knowledge, and save investigation records during the session.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development environment |
| Groq API | LLM inference |
| `openai/gpt-oss-20b` | Language model |
| LangChain | Agent and tool integration |
| LangGraph | Conversation memory and agent workflow |
| ChromaDB | Vector database |
| Embeddings | Semantic search |
| Pydantic | Structured data validation |

---

## ⚙️ Sample Solar Installation

The project uses demonstration data for testing.

| Field | Sample Value |
|---|---|
| Installation ID | SUN-001 |
| Location | Rajahmundry |
| Date | 2026-12-02 |
| Expected Generation | 25 kWh |
| Actual Generation | 16 kWh |
| Energy Shortfall | 9 kWh |
| Performance | 64% |
| Inverter Status | Normal |
| Weather Information | Not provided |
| Maintenance Information | Not provided |

**Note:** The possible causes of low generation are treated as hypotheses until supporting evidence is available.

---

## 🧠 Agent Capabilities

After completing Day 5, SolarSentry AI can:

1. Remember previous messages within the same conversation thread.
2. Keep separate conversation histories using different thread IDs.
3. Retrieve relevant solar knowledge from ChromaDB.
4. Fetch sample solar installation information.
5. Calculate energy shortfall and performance percentage.
6. Generate investigation responses using retrieved knowledge.
7. Save investigation records in a Python list during the current session.

---

## ▶️ How to Run the Project

### Step 1: Open Google Colab

Create a new notebook.

### Step 2: Configure Groq API Key

1. Open Google Colab Secrets using the key icon.
2. Add a secret named `GROQ_API_KEY`.
3. Paste your Groq API key.
4. Enable notebook access.

### Step 3: Install Required Libraries

```python
!pip install -q -U langchain langchain-groq langgraph chromadb
```

### Step 4: Run the Notebook

Execute all Day 5 notebook cells in order, starting from installation and imports.

### Step 5: Test SolarSentry AI

Try these questions:

```text
Get the solar data for SUN-001.

Calculate the energy shortfall for SUN-001.

Why might this solar installation generate less energy?

What information is missing to investigate this issue?

Search your solar knowledge for possible causes of low generation.

Save an investigation report for SUN-001.
```

---

## ⚠️ Current Project Limitations

This is a working learning prototype using demonstration data.

- Solar readings are sample data, not live IoT readings.
- ChromaDB is running with an in-memory collection.
- Conversation memory uses `InMemorySaver`.
- Investigation records are stored in a Python list.
- Data stored in memory may be lost when the Colab runtime restarts.
- Live inverter, weather, customer, and maintenance integrations are not connected.
- No automatic maintenance dispatch or customer communication is performed.

---

## 🚀 Day 5 Outcome

Successfully enhanced SolarSentry AI with conversation memory, vector-based knowledge retrieval, and RAG.

The project now combines an LLM, tools, memory, and a solar knowledge base to support more context-aware solar performance investigations.

**Next Step:** Continue developing SolarSentry AI by improving its knowledge base, adding persistent storage, and strengthening its investigation workflow.

---

### 👨‍💻 Project

**SolarSentry AI – Agentic AI for Solar Performance Monitoring and Investigation**

*Built with Python, LangChain, LangGraph, Groq, and ChromaDB.*
