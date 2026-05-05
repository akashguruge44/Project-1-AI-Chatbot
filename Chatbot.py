import datetime

print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ").strip().lower()

    if user_input in ["hi", "hello", "hey"]:
        print("🤖 Chatbot: Hello!")

    elif "your name" in user_input:
        print("🤖 Chatbot: I am your AI chatbot.")

    elif "time" in user_input:
        print("🤖 Chatbot:", datetime.datetime.now().strftime("%H:%M:%S"))

    elif user_input in ["bye", "exit"]:
        print("🤖 Chatbot: Goodbye!")
        break

    else:
        print("🤖 Chatbot: I don't understand.")