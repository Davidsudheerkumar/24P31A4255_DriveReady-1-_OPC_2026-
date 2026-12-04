"""Command-line entry point for SolarSentry AI Day 8 supervisor workflow."""
import logging
import uuid

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

from team import graph

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("team.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("solarsentry")

def extract_installation_id(message: str) -> str:
    """Accept either a bare installation ID or a sentence containing SUN-xxx."""
    words = message.replace(",", " ").replace(":", " ").split()
    for word in words:
        candidate = word.strip().upper()
        if candidate.startswith("SUN-"):
            return candidate
    return message.strip().upper()

def main():
    print("\nSolarSentry AI — Day 8: AI workforce with a supervisor")
    print("Enter an installation ID (example: SUN-001) or a sentence containing it.")
    print("Type 'quit' to exit.\n")

    while True:
        message = input("You: ").strip()
        if message.lower() in {"quit", "exit"}:
            print("SolarSentry: Goodbye.")
            break
        if not message:
            continue

        installation_id = extract_installation_id(message)
        config = {
            "configurable": {"thread_id": str(uuid.uuid4())},
            "recursion_limit": 12,
        }

        try:
            result = graph.invoke(
                {
                    "message": message,
                    "installation_id": installation_id,
                    "done": [],
                },
                config,
            )

            # An interrupt means the graph is waiting for owner approval.
            if result.get("__interrupt__"):
                request = result["__interrupt__"][0].value
                print("\nOWNER APPROVAL REQUIRED")
                print(f"Installation: {request['installation_id']}")
                print(f"Issue: {request['issue_summary']}")
                print(f"Priority: {request['priority']}")
                print(f"Suggested action: {request['recommendation']}")
                answer = input("Create this maintenance request? (yes/no): ").strip().lower()

                result = graph.invoke(Command(resume=answer), config)

            print("\nSolarSentry:\n", result.get("reply", "Workflow finished without a reply."), "\n")

        except GraphRecursionError:
            log.exception("Graph recursion limit reached")
            print("SolarSentry: The workflow took too many steps. Please try again.")
        except Exception:
            log.exception("Unexpected workflow error")
            print("SolarSentry: Something went wrong. Check team.log for details.")

if __name__ == "__main__":
    main()
