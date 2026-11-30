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

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Suggest a name for a shave ice shop in Honolulu."}
    ]
)

print(response.choices[0].message.content)

# Part 1

# The messages data type is a list.
# Each item in the list is a dictionary with role and content.
# This structure makes it easy to send messages to an LLM.

# Run 1: Kai Cold and Summit Shave
# Run 2: Aloha Icewave
# Run 3: Hau'oli Ice and The Block

# My hypothesis:
# The answers are different because the AI generates responses
# based on probabilities. It may also use different free models.