# ----------------------------------------
# BASIC CHATBOT PROJECT
# Internship Task - CodeAlpha
# ----------------------------------------

print("===================================")
print("      WELCOME TO PYTHON CHATBOT")
print("===================================")
print("Type 'bye' anytime to exit:\n")


# Function to reply to user messages
def chatbot_reply(user_input):

    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi! Nice to meet you."

    elif user_input == "how are you":
        return "I'm fine, thanks! How are you?"

    elif user_input == "what is your name":
        return "I am a simple Python chatbot."

    elif user_input == "who created you":
        return "I was created as a Python internship project."

    elif user_input == "help":
        return "You can say hello, ask my name, or type bye to exit."

    elif user_input == "bye":
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that."


# Main chatbot loop
while True:

    user_message = input("You: ")

    response = chatbot_reply(user_message)

    print("Bot:", response)

    # Exit condition
    if user_message.lower() == "bye":
        break