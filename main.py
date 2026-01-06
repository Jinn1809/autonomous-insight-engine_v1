from graph.workflow import graph
from dotenv import load_dotenv

load_dotenv()

def main():
    print("🚀 Autonomous Insight Engine Starting...")
    user_input = input("Enter research topic: ")
    
    initial_state = {
        "user_request": user_input,
        "revision_count": 0,
        "approved": False
    }

    # Run the graph
    # We use invoke to run until the graph hits END
    result = graph.invoke(initial_state)

    print("\n\n--- FINAL DRAFT ---")
    print(result["draft"])
    print("\n-------------------")

    # Human-in-the-Loop Approval
    approval = input("\nApprove this report? (yes/no): ")

    if approval.lower() == "yes":
        print("✅ Report approved and finalized.")
        # Here we would save to long-term memory in the future
    else:
        print("❌ Rejected by human reviewer.")

if __name__ == "__main__":
    main()
