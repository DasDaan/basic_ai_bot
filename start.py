from dotenv import load_dotenv
import os
from interface import start_chat
from openai import OpenAI


if __name__ == "__main__":
    # We load our variables from the .env file.
    load_dotenv()

    # We get the API key
    api_key = os.getenv('OPENAI_KEY')

    start_chat()