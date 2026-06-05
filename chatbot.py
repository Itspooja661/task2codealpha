def chatbot():
    print("=" * 50)
    print("        WELCOME TO BASIC CHATBOT")
    print("=" * 50)
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ").lower()

        if user_input == "hello":
            print("Bot: Hi! How can I help you today?")

        elif user_input == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I am fine, thank you!")

        elif user_input == "what is your name":
            print("Bot: My name is Basic ChatBot.")

        elif user_input == "who created you":
            print("Bot: I was created using Python programming.")

        elif user_input == "what can you do":
            print("Bot: I can answer simple predefined questions.")

        elif user_input == "python":
            print("Bot: Python is a popular and easy-to-learn programming language.")

        elif user_input == "help":
            print("\nAvailable Commands:")
            print("- hello")
            print("- hi")
            print("- how are you")
            print("- what is your name")
            print("- who created you")
            print("- what can you do")
            print("- python")
            print("- bye")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that. Type 'help' for options.")

chatbot()
