print("Rule-Based Chatbot Started!")
print("Type 'bye' to exit.\n")

responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi there!",
    "how are you": "I am doing great!",
    "help": "Available commands: hello, hi, help, name, bye",
    "name": "I am a rule-based chatbot."
}

while True:

    user_input = input("You: ")

    # Sanitization
    user_input = user_input.strip().lower()

    # Exit strategy
    if user_input == "bye":
        print("Bot: Goodbye!")
        break

    # Knowledge base lookup
    elif user_input in responses:
        print("Bot:", responses[user_input])

    # Fallback response
    else:
        print("Bot: Sorry, I don't understand that.")