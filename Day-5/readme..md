# LeakGuard AI – Day 5: Memory and RAG

## 1. Project Overview

**LeakGuard AI** is an AI-powered business assistant designed for supermarkets and retail stores. It helps identify and investigate possible revenue leakage.

The system focuses on:

- Stock discrepancies
- Duplicate refunds
- Unmatched payments
- Unusual discounts
- Suspicious transactions
- Missing supporting records
- Financial exposure estimation

It uses AI, business knowledge retrieval, and conversation memory to provide evidence-based assistance.

## 2. Day 5 Objectives

The main objectives of Day 5 are:

1. Store 15–20 business knowledge records in ChromaDB.
2. Create a knowledge search tool using `@tool`.
3. Integrate the search tool into the Day 4 agent.
4. Add conversation memory using a checkpointer.
5. Test multiple conversations using different `thread_id` values.
6. Test questions that are not covered by the knowledge base.
7. Evaluate the agent using test questions and calculate the pass rate.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development environment |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| LangChain | Agent and tool integration |
| LangGraph | Conversation memory and checkpointing |
| Groq | LLM provider |
| Pandas | Test result analysis |

## 4. Implementation

### Step 1: Install Dependencies

```python
!pip install -q chromadb sentence-transformers langchain langchain-groq langgraph
```

### Step 2: Configure Groq API

The Groq API key is entered securely using `getpass`.

```python
import os
import getpass

if not os.environ.get("GROQ_API_KEY"):
    os.environ["GROQ_API_KEY"] = getpass.getpass(
        "Enter your Groq API Key: "
    )
```

### Step 3: Create Business Knowledge

Created 18 individual business knowledge records for LeakGuard AI.

Knowledge topics include:

- Stock discrepancy
- Expected stock calculation
- Physical stock verification
- Sales records
- Purchase records
- Stock movements
- Duplicate refunds
- Refund verification
- Unmatched payments
- Payment reconciliation
- Unusual discounts
- Discount authorization
- Suspicious transactions
- Supporting evidence
- Financial exposure
- Investigation reports
- Corrective actions
- Human approval

Each record contains an ID, topic, and content.

### Step 4: Store Knowledge in ChromaDB

Created a ChromaDB collection:

`leakguard_business_knowledge`

Used the `all-MiniLM-L6-v2` embedding model to convert business knowledge into numerical embeddings.

Each business fact is stored as a separate document.

### Step 5: Create Knowledge Search Tool

Created a LangChain tool:

`search_leakguard_knowledge`

The tool searches the ChromaDB collection and retrieves relevant business information based on the user's question.

If relevant information is unavailable, the tool returns a message indicating that the knowledge base does not contain a verified answer.

### Step 6: Add Conversation Memory

Used LangGraph's `InMemorySaver` as a checkpointer.

Each conversation has a unique `thread_id`.

Example:

- `customer_001`
- `customer_002`
- `customer_003`

Using different thread IDs keeps conversations separate. Reusing the same thread ID allows the agent to continue the previous conversation.

### Step 7: Integrate with Day 4 Agent

Integrated the Day 5 knowledge search tool with the existing Day 4 business tools.

Tools used:

- `calculate_stock_loss`
- `calculate_refund_exposure`
- `log_incident`
- `search_leakguard_knowledge`

The agent uses the system instructions, business tools, knowledge retrieval, and conversation memory together.

### Step 8: Test Unknown Questions

Tested a question outside the stored business knowledge:

**Example:**

"What is the exact legal penalty for a supermarket employee who steals stock in Andhra Pradesh?"

Expected behaviour:

- The agent should not invent a legal penalty.
- It should explain that verified information is unavailable.
- It should recommend checking an authoritative source or consulting a qualified person.

### Step 9: Run Evaluation Tests

Created 10 test questions covering:

1. Stock discrepancies
2. Duplicate refunds
3. Unmatched payments
4. Unusual discounts
5. Supporting evidence
6. Financial exposure
7. Refund approval
8. Refund verification
9. Purchase and stock movement records
10. Incomplete evidence

Each test includes expected keywords using `must_include`.

The notebook checks the responses and calculates an initial pass rate.

## 5. Testing Results

Update this table after running the notebook.

| Test Information | Result |
|---|---|
| Knowledge records | 18 |
| ChromaDB collection | Created |
| Search tool | Created |
| Conversation memory | Implemented |
| Different thread IDs | Tested |
| Evaluation questions | 10 |
| Tests passed | Update after execution |
| Pass rate | Update after execution |

Generated test report:

`leakguard_day5_tests.csv`

**Note:** Keyword matching is only an initial evaluation. Responses must also be manually checked for correctness, relevance, and unsupported claims.

## 6. Expected Agent Behaviour

- Retrieve relevant business knowledge.
- Remember previous messages within the same conversation.
- Keep different conversations separate.
- Avoid inventing business facts or evidence.
- Clearly identify missing information.
- Distinguish estimated financial exposure from confirmed loss.
- Avoid accusing employees of fraud without verified evidence.
- Require human approval before sensitive actions.

## 7. Limitations

- `InMemorySaver` stores conversation memory only while the runtime is running.
- The current ChromaDB client uses in-memory storage.
- Restarting Google Colab may clear the stored data.
- The similarity threshold needs further testing.
- Keyword-based evaluation does not fully measure answer quality.

## 8. Future Improvements

1. Implement persistent ChromaDB storage.
2. Add persistent conversation memory.
3. Connect real supermarket business records.
4. Improve retrieval accuracy.
5. Add stronger evaluation methods.
6. Generate detailed investigation reports.
7. Implement role-based access control.
8. Add human approval workflows.

## 9. Project Folder Structure

```text
LeakGuard_AI/
│
├── Day1_Problem_Selection/
├── Day2_Prompt_Engineering/
├── Day3_Classification/
├── Day4_Tools_and_Records/
│
└── Day5_Memory_and_RAG/
    ├── LeakGuard_AI_Day5_Memory_RAG.ipynb
    ├── leakguard_day5_tests.csv
    └── README.md
```

## 10. Conclusion

In Day 5, LeakGuard AI was enhanced with Retrieval-Augmented Generation (RAG) and conversation memory.

ChromaDB stores business knowledge, the search tool retrieves relevant facts, and LangGraph's checkpointer maintains conversation history using unique thread IDs.

This implementation helps LeakGuard AI provide more relevant, consistent, and evidence-based responses while reducing unsupported answers.

**Day 5 Outcome:** Implemented a prototype AI agent with business knowledge retrieval, conversation memory, and an initial testing workflow.
