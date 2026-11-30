# LeakGuard AI – Day 3 Practical Assignment

## 1. Business Selection
**Business:** LeakGuard AI

LeakGuard AI is an autonomous business revenue leakage detection and prevention system designed for supermarkets and retail businesses.

## 2. System Prompt
Created a custom SYSTEM prompt for LeakGuard AI with:
- ROLE
- BUSINESS
- FACTS
- RULES
- FORMAT

## 3. Customer Testing
Created `tests.csv` containing 10 supermarket-related customer questions and their expected keywords (`must_include`).

## 4. Prompt Improvement
Improved the original system prompt by adding clearer instructions for business terminology and evidence-based answers.

Compared the original and improved pass rates.

## 5. Temperature Experiment
Changed the model temperature from 0.3 to 1.0 and executed the tests twice.

Compared the answers and pass rates to observe output variations.

## 6. Agent or Not?

| Business Job | Classification |
|---|---|
| Stock difference calculation | Plain Code |
| Explain unusual discounts | One LLM Call |
| Investigate duplicate refunds | Agent |

## 7. Conclusion
Successfully designed a LeakGuard AI business assistant using LangChain and Groq. Created a custom system prompt, implemented conversation memory, prepared 10 customer tests, compared prompt improvements and performed temperature experiments.

The project demonstrates how an LLM assistant can support supermarket revenue leakage investigation while maintaining human approval for sensitive actions.
