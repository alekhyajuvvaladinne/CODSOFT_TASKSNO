print(" Chatbot: Hello! I am a simple rule-based chatbot.")
print(" Chatbot: You can ask me about my name, greetings, or how I am.")
print(" Chatbot: Type something I don't understand to exit.\n")

while True:

    user_input = input("You: ").lower()

    if user_input == "hello" or user_input == "hi" or user_input == "hey":
        print("Bot: Hello! Nice to meet you.")

    elif user_input == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user_input == "what is your name":
        print("Bot: My name is RuleBot.")

    elif user_input == "who are you":
        print("Bot: I am a simple rule-based chatbot.")

    elif user_input == "what can you do":
        print("Bot: I can respond to predefined questions.")

    elif user_input == "thank you" or user_input == "thanks":
        print("Bot: You're welcome!")

    elif user_input == "bye" or user_input == "goodbye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
        break
                