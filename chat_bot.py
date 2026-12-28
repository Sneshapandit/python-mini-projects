"""A rule-based chatbot that matches keywords in the user's message."""
import re

RESPONSES = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hi there! How can I help you?",
    "how are you": "I'm just a computer program, but thanks for asking!",
    "your name": "I'm a simple chatbot written in Python.",
    "help": "Try saying hello, asking how I am, or asking my name.",
}
EXIT_WORDS = {"bye", "goodbye", "exit", "quit"}


def normalise(message):
    return " ".join(re.findall(r"[a-z']+", message.lower()))


def is_exit(message):
    return normalise(message) in EXIT_WORDS


def get_response(message):
    text = f" {normalise(message)} "
    for phrase, response in RESPONSES.items():
        if f" {phrase} " in text:
            return response
    return "I'm sorry, I don't understand that. Type 'help' for ideas."


def main():
    print("Bot: Hello! Type 'bye' to leave.")
    while True:
        message = input("You: ")
        if is_exit(message):
            print("Bot: Goodbye! Have a great day!")
            break
        print("Bot:", get_response(message))


if __name__ == "__main__":
    main()
