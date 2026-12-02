
import re
import uuid

from langgraph.types import Command

from graph import graph


def main():
    print("SolarSentry AI approval graph created successfully!")
    print("=" * 55)
    print("        SOLARSENTRY AI - DAY 7")
    print("  Solar Investigation and Owner Approval System")
    print("=" * 55)

    while True:
        message = input("\nEnter solar issue (or type quit): ").strip()

        # 1. Exit commands
        if message.lower() in ["quit", "exit", "bye"]:
            print("SolarSentry AI stopped.")
            break

        # 2. Empty input
        if not message:
            print("Please enter a message.")
            continue

        # 3. Greetings
        if message.lower() in ["hi", "hello", "hey", "good morning"]:
            print("\nSOLARSENTRY AI RESPONSE")
            print("Hello! I am SolarSentry AI.")
            print("I can help investigate solar performance issues.")
            print("Example: Investigate SUN-001.")
            continue

        # 4. Check whether the message contains an installation ID
        installation_id = re.search(
            r"SUN-\d+",
            message.upper()
        )

        if not installation_id:
            print("\nSOLARSENTRY AI RESPONSE")
            print(
                "I can help only with solar installation monitoring "
                "and performance investigations."
            )
            print("Please provide an installation ID, such as SUN-001.")
            continue

        # 5. Start the investigation workflow
        config = {
            "configurable": {
                "thread_id": str(uuid.uuid4())
            }
        }

        result = graph.invoke(
            {"message": message},
            config=config
        )

        # 6. Handle owner approval interrupt
        while "__interrupt__" in result:
            for interrupt_item in result["__interrupt__"]:
                print("\nOWNER APPROVAL REQUIRED")
                print("-" * 45)
                print(interrupt_item.value)

            answer = input(
                "\nDo you approve this recommended action? (yes/no): "
            ).strip().lower()

            if answer not in ["yes", "y", "no", "n"]:
                print("Please enter yes or no.")
                continue

            result = graph.invoke(
                Command(resume=answer in ["yes", "y"]),
                config=config
            )

        # 7. Display final response
        print("\n" + "=" * 55)
        print("SOLARSENTRY AI RESPONSE")
        print("=" * 55)
        print(result.get("reply", "No response was generated."))


if __name__ == "__main__":
    main()
