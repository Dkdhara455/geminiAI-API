import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"
headers = {"Content-Type": "application/json"}

history = []

print("Type 'exit' to quit the chat.")
while True:
    user_input = input("you: ")

    if user_input.lower() == "exit":
        print("Gemini: Ok, bye bye! 👋")
        break

    # Add user message to history
    history.append({"role": "user", "parts": [{"text": user_input}]})

    # Payload with history for context
    payload = {"contents": history}

    response = requests.post(URL, headers=headers, json=payload)

    if response.status_code == 200:
        reply = response.json()["candidates"][0]["content"]["parts"][0]["text"]
        print("Gemini:", reply)

        # Add Gemini's response for context
        history.append({"role": "model", "parts": [{"text": reply}]})

        # Limit history to last 20 exchanges
        if len(history) > 20:
            history = history[-20:]
    else:
        print("Error:", response.text)
