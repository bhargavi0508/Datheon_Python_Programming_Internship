
import json
import re


def load_faq():
    try:
        with open("faq.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: faq.json file not found!")
        return {}

    except json.JSONDecodeError:
        print("Error: Invalid JSON format!")
        return {}


def get_response(user_input, faq):

    user_input = user_input.lower().strip()

    # Exit commands
    if re.search(r"\b(bye|exit|quit)\b", user_input):
        return "Goodbye! Have a great day!", True

    # Match keywords with word boundaries
    for intent, details in faq.items():

        for keyword in details["keywords"]:

            pattern = r"\b" + re.escape(keyword.lower()) + r"\b"

            if re.search(pattern, user_input):
                return details["response"], False

    return "Sorry, I didn't understand. Could you ask something else?", False


def start_chatbot():

    faq = load_faq()

    if not faq:
        return

    print("\n===== CUSTOMER SUPPORT CHATBOT =====")
    print("Bot: Hello! How can I help you today?")
    print("Bot: Type 'bye', 'exit' or 'quit' to stop.\n")

    while True:

        user_input = input("You: ").strip()

        if not user_input:
            print("Bot: Please enter a message.")
            continue

        response, should_exit = get_response(user_input, faq)

        print("Bot:", response)

        if should_exit:
            break


if __name__ == "__main__":
    start_chatbot()
