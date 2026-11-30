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

# Business information
business_facts = {
    "Business name": "Sakura Café",
    "Location": "Honolulu, Hawaii",
    "Hours": "Monday-Sunday, 8 AM-7 PM",
    "Latte": "$5.00",
    "Matcha latte": "$6.00",
    "Americano": "$4.00",
    "Strawberry matcha": "$7.00",
    "Croissant": "$4.50",
    "Cheesecake": "$6.50",
    "Large size": "Extra $1.00",
    "Wi-Fi": "Free for all customers",
    "Payment": "Cash and credit cards"
}

# Build the system prompt
system_prompt = f"""
You are a friendly barista at Sakura Café.

Business information:
{business_facts}

Answer questions using only the information above.
You can calculate order totals using the listed prices.
If the answer is not in the information above,
say you don't know and suggest asking the staff.
Do not make up information.
Keep your answers short and friendly.
"""

system_message = {
    "role": "system",
    "content": system_prompt
}

messages = [system_message]

print("Welcome to Sakura Café!")
print("Type quit to end the conversation.")

# Chat loop
while True:
    user_input = input("You: ")

    if user_input.lower().strip() in ["exit", "quit", "bye"]:
        print("Thank you for visiting Sakura Café!")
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

        # Save the complete reply
        messages.append({"role": "assistant", "content": reply})

        # Keep the system message and latest 10 messages
        messages = [system_message] + messages[1:][-10:]

    except Exception as e:
        print("\nThe chatbot is temporarily unavailable.")
        print(f"Error: {e}")
        messages.pop()


# Assessment - Sakura Café
# The chatbot uses streaming responses.
# Business facts are stored in a dictionary.
# The system prompt helps reduce hallucinations.
# The messages list maintains conversation history.
# List slicing limits the conversation history.
# Try and except handle API errors.