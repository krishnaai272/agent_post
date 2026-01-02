import sys
from agent.graph import run_agent

def main():
    if len(sys.argv) < 2:
        print("Usage: python cli.py \"your question here\"")
        return

    question = sys.argv[1]
    result = run_agent(question)

    print("\nANSWER:\n", result["answer"])
    print("\nREFLECTION:\n", result["reflection"])

if __name__ == "__main__":
    main()