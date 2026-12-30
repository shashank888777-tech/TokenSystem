TITLE = "Generate token"


def generate(state, name):
    name = name.strip()
    if not name:
        return None
    token = {"no": state["next"], "name": name}
    state["waiting"].append(token)
    state["next"] += 1
    return token


def run(state):
    token = generate(state, input("Customer name: "))
    print(f"Token {token['no']} issued" if token else "Name is required")
