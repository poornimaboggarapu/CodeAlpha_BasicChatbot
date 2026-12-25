
def chatbot_response(user_input):
    user_input = user_input.lower().strip()
    if user_input == "hello" or user_input == "hi":
        return "Hello! Welcome. How can I help you?"
    elif user_input == "how are you":
        return "I'm fine,Thank you for asking"
    elif user_input == "what is your name":
        return "I am a simple Python chatbot."
    elif user_input == "what can you do":
        return "I can chat with you and answer basic messages."
    elif user_input == "thank you" or user_input == "thanks":
        return "You're welcome!"
    elif user_input == "bye":
        return "Goodbye! Have a wonderful day!"
    else:
        return "Sorry, I don't understand that. Please try another message."
def start_chatbot():
    print("====================================")
    print("       WELCOME TO PYTHON CHATBOT")
    print("====================================")
    print("You can start chatting with me!")
    print("Type 'bye' to end the conversation.")
    while True:
        user_input = input("\nYou: ")
        response = chatbot_response(user_input)
        print("Bot:", response)
        if user_input.lower().strip() == "bye":
            break
start_chatbot()
