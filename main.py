def chatbot():
    print("\nBasic Python Chatbot")
    print("Type 'bye' to end the conversation.")

    while True:
        message = input("\nYou: ").strip().lower()

        if message in ["hello", "hi", "hey"]:
            print("Bot: Hi! Nice to meet you.")
        elif message in ["how are you", "how are you?"]:
            print("Bot: I'm fine, thanks! How can I help you?")
        elif message in ["what is your name", "what is your name?"]:
            print("Bot: I'm a simple Python chatbot.")
        elif message in ["what can you do", "what can you do?"]:
            print("Bot: I can respond to a few predefined messages.")
        elif message in ["bye", "goodbye", "exit", "quit"]:
            print("Bot: Goodbye! Have a great day.")
            break
        elif message == "":
            print("Bot: Please type a message.")
        else:
            print("Bot: Sorry, I don't understand that yet.")

if __name__ == "__main__":
    chatbot()
