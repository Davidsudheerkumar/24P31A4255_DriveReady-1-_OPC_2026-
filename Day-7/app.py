"""Run the Day 7 SolarSentry approval workflow in a Windows terminal."""
from __future__ import annotations

import logging
import uuid

from langgraph.types import Command
from graph import graph

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


def main() -> None:
    print("\nSolarSentry AI — Day 7 approval workflow")
    print("Example: Create incident report for SITE-001")
    print("Type 'quit' to exit.\n")

    while True:
        message = input("Request> ").strip()
        if message.lower() in {"quit", "exit"}:
            print("SolarSentry stopped.")
            break
        if not message:
            continue

        # A unique thread per investigation prevents one site's state mixing with another.
        config = {"configurable": {"thread_id": str(uuid.uuid4())}}
        try:
            result = graph.invoke({"message": message}, config)
            if "__interrupt__" in result:
                request = result["__interrupt__"][0].value
                print("\n--- OWNER APPROVAL REQUIRED ---")
                print(f"Site: {request['site_id']}")
                print(f"Status: {request.get('status')}")
                print(f"Shortfall: {request.get('shortfall_kwh')} kWh")
                print(f"Indicative impact: Rs {request.get('estimated_revenue_impact_rs')}")
                print("\nEvidence-led report:\n")
                print(request["report"].get("investigation", "No narrative available."))
                print("\nOnly type yes or no. No file is written before approval.")
                answer = input("Approve report? (yes/no)> ").strip().lower()
                while answer not in {"yes", "y", "no", "n"}:
                    answer = input("Please enter yes or no> ").strip().lower()
                result = graph.invoke(Command(resume=answer), config)

            print("\nSolarSentry:", result.get("reply", "Workflow finished."), "\n")
        except Exception as exc:
            logging.exception("Workflow failed")
            print(f"Request could not be completed: {exc}")
            print("Check .env, dependencies, site ID and application logs.\n")


if __name__ == "__main__":
    main()
