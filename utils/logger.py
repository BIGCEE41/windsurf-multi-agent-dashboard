import sys

class Color:
    RESEARCHER = "\033[94m"
    SUMMARIZER = "\033[92m"
    CRITIC = "\033[91m"
    RESET = "\033[0m"

def log_agent(agent: str, content: str):
    color = {
        "researcher": Color.RESEARCHER,
        "summarizer": Color.SUMMARIZER,
        "critic": Color.CRITIC,
    }.get(agent, Color.RESET)

    banner = f"{color}\n=== {agent.upper()} OUTPUT ===\n{Color.RESET}"
    sys.stdout.write(banner)
    sys.stdout.write(content.strip() + "\n")
    sys.stdout.flush()
