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

user_message = "my name is Ziyan"
my_messages = [
    {"role": "user", "content": user_message}
]

response = client.chat.completions.create(
    model=MODEL,
    messages=my_messages
)
saved_response = response.choices[0].message.content
print("First response:")
print(response.choices[0].message.content)

second_message = [
    {"role": "user", "content": "What is my name?"}
]
response = client.chat.completions.create(
    model=MODEL,
    messages=second_message
)
print("Second response:")
print(response.choices[0].message.content)

response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": user_message},
              {"role": "user", "content": "What is my name?"},
              {"role": "assistant", "content": saved_response}]
)

print("Third response (with memor):")
print(response.choices[0].message.content)

# Part 3 - Conversation Memory

# The first request tells the AI my name.
# The second request does not include conversation history.
# The third request includes the previous messages.

# LLM APIs are stateless.
# We need to send previous messages to maintain conversation memory.