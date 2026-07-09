def get_response(user_input):
    text = user_input.lower().strip()

    if text in ["hi", "hello", "hey"]:
        return "Hello! How can I help you?"

    elif "how are you" in text:
        return "I am fine. Thank you!"

    elif "what is your name" in text:
        return "I am PyBot, a simple chatbot."

    elif "what is python" in text:
        return "Python is a popular programming language."

    elif text in ["help", "what can you do"]:
        return "I can answer simple questions."

    elif text in ["bye", "quit", "exit"]:
        return "QUIT"

    else:
        return "Sorry, I don't understand."


def main():
    print("=== Welcome to PyBot ===")
    print("Type 'bye' to exit.")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)

        if response == "QUIT":
            print("PyBot: Goodbye!")
            break

        print("PyBot:", response)


if __name__ == "__main__":
    main()