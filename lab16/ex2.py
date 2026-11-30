import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent / ".env", override=True)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"]
)

MODEL = "openrouter/free"

messages = [
    {"role": "system", "content": "Answer using only one word."},
    {"role": "user", "content": "What should I bring on a bike ride to Diamond Head?"}
]

response = client.chat.completions.create(
    model=MODEL,
    messages=messages
)

print(response.choices[0].message.content)

# Part 2 - Observations

# Friendly assistant: The response was short and helpful.
# Pirate: The response used pirate language like "Arrr".
# Bank teller: The response was formal and professional.
# One-word bot: The response was only "Water".

# The system prompt changes the tone, style, and length
# of the response even when the user question stays the same.