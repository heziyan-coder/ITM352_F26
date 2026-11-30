import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent / ".env")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"]
)

MODEL = "openrouter/fake-model"

messages = [
    {"role": "system", "content": "You are a helpful assistant for Aloha Bikes."}
]

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        reply = response.choices[0].message.content
        print(f"Assistant: {reply}")

        messages.append({"role": "assistant", "content": reply})

    except Exception as e:
        print(f"Something went wrong: {e}")
        messages.pop()


# Part 6(b) - Model Error Test
# An invalid model ID can cause an API error.
# Try and except handle the error without crashing the chatbot.