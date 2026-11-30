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

shop_facts = {
    "Hours": "Monday-Sunday, 8 AM-6 PM",
    "1-hour rental": "$15",
    "2-hour rental": "$25",
    "Full-day rental": "$50",
    "Location": "Waikiki, Honolulu, Hawaii"
}

system_prompt = f"""
You are a helpful assistant for Aloha Bikes.

Shop information:
{shop_facts}

If the answer is not in the information above,
say you don't know and suggest calling the shop.
"""

messages = [{"role": "system", "content": system_prompt}]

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

        reply = response.choices[0].message.content
        print(f"Assistant: {reply}")

        messages.append({"role": "assistant", "content": reply})

    except Exception as e:
        print(f"Something went wrong: {e}")
        messages.pop()


# Part 7 - Grounding the Chatbot With Data
# The dictionary stores business information.
# The f-string adds the information to the system prompt.
# The chatbot should answer questions using the provided facts.
# This helps reduce hallucinations.