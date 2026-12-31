TITLE = "Show queue status"


def status(state):
    numbers = ", ".join(str(t["no"]) for t in state["waiting"]) or "none"
    return f"Waiting: {numbers} | Served: {len(state['served'])}"


def run(state):
    print(status(state))
