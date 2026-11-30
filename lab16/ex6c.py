import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent / ".env")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"]
)

MODEL = "openrouter/free"
BACKUP_MODEL = "google/gemma-4-31b-it:free"

messages = [
    {"role": "system", "content": "You are a helpful assistant for Aloha Bikes."}
]

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        break

    if not user_input.strip():
        continue

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

    except Exception:
        print("Main model unavailable. Trying backup model...")

        try:
            response = client.chat.completions.create(
                model=BACKUP_MODEL,
                messages=messages
            )

        except Exception as e:
            print(f"Both models failed: {e}")
            messages.pop()
            continue

    reply = response.choices[0].message.content
    print(f"Assistant: {reply}")

    messages.append({"role": "assistant", "content": reply})

