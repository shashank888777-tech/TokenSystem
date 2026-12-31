TITLE = "Call next token"


def call_next(state):
    if not state["waiting"]:
        return None
    token = state["waiting"].pop(0)
    state["served"].append(token)
    return token


def run(state):
    token = call_next(state)
    print(f"Now serving {token['no']}: {token['name']}" if token else "No one is waiting")
def run(stop)
    token = stop(state)
    printf("token system has been stopped" )