# LeakGuard AI – Day 1: Introduction to LLMs

**Project:** LeakGuard AI – Autonomous Business Revenue Leakage Detection & Prevention System  
**Day:** 1 – Understanding Large Language Models (LLMs)  
**Platform:** Google Colab  
**Language:** Python  
**API Provider:** Groq  
**Model:** `openai/gpt-oss-20b`

## 1. Project Overview

LeakGuard AI is an AI-powered system designed to help supermarkets and retail businesses identify possible revenue leakages.

It focuses on detecting unusual business activities such as:

- Stock discrepancies.
- Unusual discounts.
- Duplicate refunds.
- Unmatched payments.
- Potential financial losses.

The system analyzes business records, identifies unusual patterns, provides supporting information, and recommends actions for human review.

## 2. Day 1 Objective

The main objective of Day 1 was to understand how Large Language Models (LLMs) work and experiment with different prompting techniques using the Groq API.

We performed five experiments to understand AI responses, creativity, hallucinations, conversation memory, and token usage.

## 3. Technologies Used

- **Python** – Programming language.
- **Google Colab** – Cloud-based Python environment.
- **Groq API** – Connects the application to an LLM.
- **OpenAI Python Library** – Sends requests to the Groq API.
- **GPT-OSS-20B** – Language model used for the experiments.

## 4. Google Colab Setup

First, we installed the required library:

```python
!pip install -q openai
```

Then, we connected to the Groq API using the API key stored in Google Colab Secrets.

```python
from google.colab import userdata
from openai import OpenAI

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"

print("LeakGuard AI connected successfully!")
```

**Security:** The API key is stored in Colab Secrets instead of being written directly in the notebook or uploaded to GitHub.

## 5. Experiments Performed

### Experiment 1: Temperature

**Objective:** Understand how temperature changes AI responses.

We asked the AI to generate a tagline for GreenMart at two different temperature values:

- Temperature 0.2 – More focused and consistent responses.
- Temperature 1.2 – More varied and creative responses.

We generated three responses at each temperature and compared the results.

**Learning:** Temperature controls the randomness of generated responses.

### Experiment 2: Hallucination

**Objective:** Understand how AI can generate information that is not provided.

We asked:

`Do you deliver to Kakinada?`

We tested the question without providing business facts and then with the GreenMart business information.

**Learning:** AI may produce unsupported answers when information is missing. A good system should clearly say when information is unavailable instead of inventing an answer.

### Experiment 3: No Memory

**Objective:** Understand how conversation history affects AI memory.

We tested two separate requests:

1. My name is Ravi.
2. What is my name?

Then, we sent both messages together in the same conversation history.

**Learning:** A separate API request does not automatically remember the previous request. Conversation history must be provided when we want the model to use earlier messages.

### Experiment 4: Token Usage

**Objective:** Compare token usage between English and Telugu questions.

We asked the same question in both languages and checked:

```python
response.usage.prompt_tokens
```

We compared the prompt token counts.

**Learning:** Different languages and text structures can use different numbers of tokens.

### Experiment 5: Applying AI to Our Business

**Objective:** Customize the system prompt for our selected business domain.

We created a GreenMart supermarket demonstration prompt with business facts and rules.

Example business questions:

1. What is the price of 2 litres of milk?
2. Can I return an unopened product after 5 days with a receipt?
3. Do you provide delivery to Kakinada?

**Learning:** A system prompt helps guide AI responses using business-specific information and rules.

*Note: GreenMart is fictional demonstration data used for the initial experiments.*

## 6. Key Learnings

Through these experiments, I learned:

- How to connect Python with the Groq API.
- How to send prompts to an LLM.
- How temperature affects AI responses.
- What AI hallucination means.
- Why conversation history is important.
- How to check prompt and completion token usage.
- How system prompts can customize AI behavior for a business.
- Why AI should not invent missing business information.

## 7. Project Safety Rules

LeakGuard AI should follow these important rules:

- Never accuse an employee or customer based only on an unusual transaction.
- Treat detected discrepancies as alerts, not proof of fraud.
- Use business records as supporting evidence.
- Calculate potential financial losses using actual numerical records.
- Require human approval before sensitive actions.

## 8. Project Structure

```text
LeakGuard-AI/
│
├── LeakGuard_AI_Day1.ipynb
└── README.md
```

## 9. Future Improvements

In the upcoming stages, LeakGuard AI will be developed to:

- Analyze supermarket sales and stock records.
- Identify unusual discounts and refund patterns.
- Detect duplicate or unmatched payments.
- Calculate potential revenue leakage.
- Generate investigation reports.
- Recommend corrective actions with human approval.

## 10. Conclusion

Day 1 helped me understand the basic working of Large Language Models and how to connect them with Python using the Groq API.

I also learned about temperature, hallucinations, conversation memory, token usage, and business-specific prompting.

These concepts will be useful for developing **LeakGuard AI**, an autonomous system for detecting and preventing revenue leakage in retail businesses.

---

**Project:** LeakGuard AI  
**Learning Stage:** Day 1 – LLM Fundamentals and Prompt Experiments
