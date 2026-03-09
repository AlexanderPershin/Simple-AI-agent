import json
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)


MESSAGES = DEFAULT_MESSAGES = [
    {"role": "system", "content": "You are — a python tutor"}
]
FNAME = "dialog.json"


def ask(question, t=0.7):
    MESSAGES.append({"role": "user", "content": question})

    try:
        response = client.responses.create(
            model="gpt-oss:latest", temperature=t, input=MESSAGES
        )
    except Exception as e:
        print("Error calling API:", e)
        return ""

    reply = response.output_text

    MESSAGES.append({"role": "assistant", "content": reply})

    return reply


def save_history(fname):
    print("Saving history…")
    with open(fname, "w", encoding="utf-8") as f:
        json.dump(MESSAGES, f, indent=4, ensure_ascii=False)


def restore_history(fname):
    print("Restoring history…")
    global MESSAGES

    prev_len = len(MESSAGES)
    with open(fname, "r", encoding="utf-8") as inp:
        history = json.load(inp)
        if history:
            MESSAGES = history
    cur_len = len(MESSAGES)

    print(f"Loaded {cur_len - prev_len} messages!")


def clear_history(fname):
    print("Clearing history…")
    global MESSAGES
    MESSAGES = DEFAULT_MESSAGES

    save_history(fname)


if __name__ == "__main__":
    restore_history(FNAME)

    while True:
        print()
        question = input("You 💬: ")
        match question:
            case "":
                print("Your question is empty!")
                continue
            case "c":
                clear_history(FNAME)
                continue
            case "q":
                print("Bye! 👋")
                break
            case _:
                print("AI  🧠:", ask(question))
                save_history(FNAME)
        print("—" * 15)
