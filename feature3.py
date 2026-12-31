TITLE = "Cancel token"


def cancel(state, number):
    for token in state["waiting"]:
        if token["no"] == number:
            state["waiting"].remove(token)
            return True
    return False


def run(state):
    text = input("Token number: ").strip()
    ok = text.isdecimal() and cancel(state, int(text))
    print("Token cancelled" if ok else "Token not found")
