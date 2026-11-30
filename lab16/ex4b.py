import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from mycontent import MENU, INFO, MODEL, build_system_prompt

load_dotenv(Path(__file__).resolve().parent / ".env")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"]
)
MODEL = "openrouter/free"

messages = [{"role": "system", "content": build_system_prompt(MENU, INFO)}]

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        break
    if not user_input.strip():
        print("Please enter a message.")
        continue
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )
    
    reply = response.choices[0].message.content
    print(f"Assistant: {reply}")
    
    messages.append({"role": "assistant", "content": reply})
    print(len(messages))

    # Part 4(b)
# Predicted message lengths: 3, 5, 7.
# Actual message lengths: 3, 5, 7.
# Each turn adds one user message and one assistant message.
# Printing len(messages) helps track the conversation history.
# The chatbot correctly answers questions using MENU and INFO.
# It does not make up answers about sushi.