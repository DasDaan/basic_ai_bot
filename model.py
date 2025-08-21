from openai import OpenAI
from dotenv import load_dotenv
import os
from start import api_key

# TODO
# ? vraag
# ! alert

# We make a client object
client = OpenAI(api_key=api_key)

#* Here we save the conversation history
conversation = [
    {"role": "system", "content": "Je bent een behulpzame AI-assistent."}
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
