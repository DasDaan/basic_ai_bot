from openai_chat import ask_openai, conversation
from rich import print


# Here we have the interface, this will be what the user sees when first opening the file
# The user then proceeds usual proces and can choose what he/she wants to do. 

def start_chat():
    print("\nAI is now activated, you can type 'stop' to stop.\n")
    while True:
        user_input = input("[ME] ")

        # Backup the conversation in backup_history file
        with open("backup_history.txt", "w") as backup_file:
            for entry in conversation:
                backup_file.write(f"{entry['role']}: {entry['content']}\n")
        
        # If you want to stop the chat, you type stop, but beaware that only typing "stop" will stop the chat immidiately
        if user_input.lower() == "stop":
            print("[CHAT] Chat has stopped")
            break

        # We send our input to the AI and get back an answer
        answer = ask_openai(user_input)
        print(f"[green]\n[AI] {answer}\n[/green]")
