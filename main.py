from agent.agent import run_agent

if __name__ == "__main__":
    print("Personal Productivity Agent")
    print("Type 'exit' to quit.")
    while True:
        request = input("\nYou: ").strip()
        if request.lower() in {"exit", "quit"}:
            break
        if request:
            print("Agent:", run_agent(request))
