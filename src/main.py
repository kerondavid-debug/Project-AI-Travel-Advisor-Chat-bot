# ai-travel-advisor/src/main.py

from advisor.planner import TripPlanner

def main():
    print("Welcome to your AI Travel Advisor! Type 'quit' to exit.\n")
    planner = TripPlanner()

    while True:
        user_input = input("You: ")
        if user_input.lower() in ("quit", "exit"):
            print("Safe travels!")
            break
        if user_input.lower() == "finalize":
            itinerary_json = planner.get_final_itinerary()
            print(f"\n--- Final Itinerary (JSON) ---\n{itinerary_json}\n")
            continue
        if user_input.lower() == "usage":
            print(f"\n--- Token Usage ---\n{planner.get_usage_summary()}\n")
            continue

        reply = planner.send_message(user_input)
        print(f"\nAdvisor: {reply}\n")

if __name__ == "__main__":
    main()