# LeakGuard AI – Day 2

## AI Prompt Engineering and Business Logic

### Project Overview

**LeakGuard AI** is an AI-powered business revenue leakage detection and prevention system designed for supermarkets and retail businesses.

The main goal is to identify possible financial losses by analysing stock discrepancies, duplicate refunds, unusual discounts, and unmatched payments.

In Day 2, I practised prompt engineering, few-shot classification, JSON extraction, conversation memory, and Python business logic using the Groq API.

## Technologies Used

- Python
- Google Colab
- Groq API
- LLM (Llama 3.3 70B Versatile)
- JSON
- Python Functions and Decorators

## Day 2 Tasks Completed

### 1. Prompt Engineering

Created a custom system prompt for LeakGuard AI.

The prompt contains:

- **ROLE:** Defines the role of LeakGuard AI.
- **FACTS:** Contains supermarket product catalogue information.
- **RULES:** Defines safety rules and prevents unsupported decisions.
- **FORMAT:** Controls how the AI responds.

I tested the prompt by removing the RULES section and comparing the response with the complete prompt.

**Example question:**

"Can you approve this refund immediately without checking the transaction?"

This helped me understand how system instructions affect AI responses.

### 2. Few-Shot Classification

Created a simple classification system using three examples.

The system identifies different types of retail business issues:

- Stock Discrepancy
- Duplicate Refund
- Unusual Discount
- Unmatched Payment
- General Question

Tested the classifier with five new messages to check whether it could identify the correct issue category.

### 3. JSON Extraction

Practised extracting structured information from customer messages.

The JSON fields used in LeakGuard AI are:

- `name`
- `item`
- `qty`
- `date`
- `issue_type`
- `amount`
- `reference_id`

Used Python's `json.loads()` with `try-except` to convert and validate the JSON response and handle errors.

### 4. Conversation Memory

Implemented short-term conversation memory using:

```python
MAX_TURNS = 2
```

Tested whether the AI could remember information shared earlier in the conversation.

For example:
- First, I shared my name.
- Then, I explained a missing stock issue.
- Finally, I asked the AI to recall my name.

This helped me understand how conversation history can be passed to an AI model.

### 5. Business Logic and Python Functions

Created a supermarket product catalogue using a Python dictionary.

Example:

```python
PRODUCT_CATALOGUE = {
    "rice": {"unit_price": 60, "stock": 100},
    "sugar": {"unit_price": 45, "stock": 80},
    "oil": {"unit_price": 150, "stock": 50},
    "milk": {"unit_price": 30, "stock": 120},
    "biscuits": {"unit_price": 20, "stock": 200}
}
```

Created a Python function:

```python
def calculate_stock_loss(item: str, expected_stock: int, actual_stock: int) -> float:
    """Calculate the estimated financial loss caused by missing stock."""
    missing_stock = max(0, expected_stock - actual_stock)
    unit_price = PRODUCT_CATALOGUE[item]["unit_price"]
    return missing_stock * unit_price
```

**Example:**

- Product: Rice
- Expected stock: 100 packets
- Actual stock: 90 packets
- Missing stock: 10 packets
- Price per packet: ₹60
- Estimated loss: ₹600

Also practised using a Python decorator to log function execution.

## Project Workflow

1. Set up the Groq API in Google Colab.
2. Created the supermarket product catalogue.
3. Designed the LeakGuard AI system prompt.
4. Tested prompt instructions with and without rules.
5. Implemented few-shot classification.
6. Extracted structured JSON data.
7. Tested short-term conversation memory.
8. Created Python functions for financial calculations.
9. Added logging using a decorator.
10. Tested the interactive AI chatbot.

## Important Learning

- Understood how system prompts control AI behaviour.
- Learned how few-shot examples guide classification.
- Practised converting AI responses into structured JSON.
- Understood how conversation memory works.
- Learned to separate AI-generated responses from reliable Python calculations.
- Understood why sensitive financial actions should require human approval.

**Note:** In this Day 2 implementation, Python calculation functions are separate from the LLM conversation. The AI does not automatically execute these functions. Financial calculations should be performed using Python, and sensitive actions must be verified by a human.

## Conclusion

Day 2 helped me understand the basic building blocks of an AI-powered business application. I successfully practised prompt engineering, classification, JSON extraction, memory management, and Python business logic for my LeakGuard AI project.

**Project:** LeakGuard AI  
**Focus:** Autonomous Business Revenue Leakage Detection and Prevention  
**Domain:** Supermarket and Retail Business
