import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    print("Error: API key is missing.")
    exit()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

MODEL = "openrouter/free"

system_message = {
    "role": "system",
    "content": "You are a helpful assistant for Aloha Bikes."
}

messages = [system_message]

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        break

    if not user_input.strip():
        print("Please enter a message.")
        continue

    messages.append({"role": "user", "content": user_input})

    try:
        stream = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            stream=True
        )

        reply = ""
        print("Assistant: ", end="", flush=True)

        for chunk in stream:
            if chunk.choices:
                piece = chunk.choices[0].delta.content
                if piece:
                    print(piece, end="", flush=True)
                    reply += piece

        print()

        messages.append({"role": "assistant", "content": reply})

        # Keep the system message and the latest 10 messages
        messages = [system_message] + messages[1:][-10:]

        print(len(messages))

    except Exception as e:
        print(f"\nSomething went wrong: {e}")
        messages.pop()


# Part 6 - Handling Problems

# Try and except prevent the chatbot from crashing.
# A missing API key prevents the chatbot from connecting.
# An unavailable model or request limit can cause an error.
# Limiting history reduces the size of each API request.
# The system message must be kept to maintain the bot's role.