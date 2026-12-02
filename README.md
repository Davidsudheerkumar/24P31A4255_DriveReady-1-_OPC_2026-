# LeakGuard AI — Day 7: Owner-Approved Revenue Leakage Workflow

LeakGuard AI helps supermarkets and retail stores identify possible revenue leakage
such as duplicate refunds, unmatched refunds, unusual discounts, stock discrepancies,
and payment mismatches.

This project applies the Day 7 lesson to the LeakGuard AI business idea:
**investigate first, pause for the owner, and record an action only after approval.**

## 1. What this version does

1. The operator enters a retail exception and supporting evidence.
2. The **Investigation Agent** validates the details, classifies the issue, estimates
   the stated potential exposure, assigns a simple risk band, and recommends a check.
3. The result is passed to the next node through the shared LangGraph state as a
   validated `LeakageCase` (Pydantic model).
4. `interrupt()` pauses the graph and shows the case to the owner.
5. If the owner says **yes**, the **Operations Agent** writes an audit record to
   `data/approved_actions.csv`.
6. If the owner says **no**, the graph ends without writing an action record.

> Safety boundary: this classroom version records an approved recommendation only.
> It does not issue refunds, alter stock, send emails, or connect to a POS/payment
> system. A risk label is a review priority, not proof of fraud.

## 2. Agent roles

| Role | Responsibility | Permission |
|---|---|---|
| Investigation Agent | Inspect evidence, estimate exposure, create a structured case | Read/analysis only |
| Owner Approval | Review case and choose yes/no | Human decision |
| Operations Agent | Record the approved corrective action | Append-only local audit log |

The split is useful because investigation and operational record-writing have
different responsibilities and permissions.

## 3. Project structure

```text
LeakGuardAI_Day7/
├── app.py                       # CLI; asks owner for approval
├── graph.py                     # LangGraph state, nodes, edges, interrupt
├── models.py                    # Pydantic case model
├── tools.py                     # investigation and audit-log tools
├── requirements.txt
├── .env.example                 # optional future integrations; no real key
├── .gitignore
├── README.md
├── data/
│   ├── sample_transactions.csv
│   └── approved_actions.csv     # created after an approval
└── tests/
    └── test_tools.py
```

## 4. Setup in VS Code (Windows)

Open this folder in VS Code, then choose **Terminal → New Terminal**.

```powershell
# 1. Create a project virtual environment
python -m venv .venv

# 2. Activate it (PowerShell)
.venv\Scripts\Activate.ps1

# 3. Install project libraries
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Run the app
python app.py
```

If PowerShell blocks activation, use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

The project does not need an API key for this Day 7 workflow. `.env.example` is
only a safe placeholder for future connectors. Never put a real key in GitHub.

## 5. Run a sample case

At the prompts, enter:
- Issue description: `Two refunds appear for the same sale`
- Issue type: `1` (duplicate refund)
- Transaction/reference ID: `TX-204`
- Evidence: `Refund RF-901 and RF-902 both reference sale S-204`
- Estimated amount at risk: `4500`

The owner sees the case ID, risk level, evidence, estimated exposure, and proposed
corrective action. Type `yes` to append an audit record or `no` to finish without
a record.

## 6. How the hand-off works

The Investigation Agent writes the case into `state["case"]`. The approval node
reads the same case and pauses. Operations receives the validated case only after
the graph routes through the approval decision.

```text
START
  |
Investigation Agent
  |  writes validated case
Owner Approval (interrupt)
  |                 |
 yes                 no
  |                  |
Operations Agent    Decline
  |                  |
 append audit log   no write
  |                  |
 END                END
```

The graph structure enforces the rule: there is no edge from investigation directly
to the operations write node.

## 7. Checkpoints and resume

The graph is compiled with `InMemorySaver()` and each run uses a unique
`thread_id`. When `interrupt()` pauses the graph, the same config must be used
with `Command(resume=...)` to continue the same run.

`InMemorySaver` is for this lab process. A production service should use a durable
database-backed checkpointer so pending approvals survive a restart.

## 8. Run tests

```powershell
python -m unittest discover -s tests -v
```

Tests cover the issue classification, exposure calculation, validation, and
approved-action logging. The test uses a temporary file and does not touch your
real audit log.

## 9. Important next improvements

- Load supermarket POS, refund, discount, and inventory exports from CSV.
- Add a ChromaDB knowledge base containing the business's 15–20 policy facts.
- Add a separate search tool with a docstring listing the policy topics it covers.
- Add transaction-level evidence matching and duplicate detection.
- Add authentication and a durable checkpointer before multi-user deployment.
- Require a human to approve every external action and keep a full audit trail.

## 10. Day 7 checklist

- [x] VS Code folder and separated Python files
- [x] Pydantic hand-off record
- [x] Two different agent roles
- [x] Owner approval with `interrupt()`
- [x] Same-thread resume using `Command(resume=...)`
- [x] Yes and no branches
- [x] Write action happens only after approval
- [x] `.env` and `.venv` excluded from Git
- [x] Unit tests for core tools
