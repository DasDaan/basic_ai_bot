from model import ask_openai


# Here we have the interface, this will be what the user sees when first opening the file
# The user then proceeds usual proces and can choose what he/she wants to do. 

def start_chat():
    print("\nAI is now activated, you can type 'stop' to stop.\n")
    while True:
        user_input = input("[ME] ")
        if user_input.lower() == "stop":
            print("[CHAT] Chat has stopped")
            break

        # We send our input to the AI and get back an answer
        answer = ask_openai(user_input)
        print("[AI]", answer)
