from openai import OpenAI
import os
from config import api_key
from chatgpt_character import FIRST_SYSTEM_MESSAGE

# TODO
# ? vraag
# ! alert

# We make a client object
client = OpenAI(api_key=api_key)

#* Here we save the conversation history
conversation = [
    FIRST_SYSTEM_MESSAGE
]

# We send a message to the GPT
def ask_openai(message):

    # Add the users message to the conversation history
    conversation.append({"role": "user", "content": message})

    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=conversation
    )
    reply = response.choices[0].message
    conversation.append({
        "role": reply.role,
        "content": reply.content
    })

    return reply.content
