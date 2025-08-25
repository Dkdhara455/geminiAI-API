import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("API_KEY"))

generation_config={
    "temperature": 1,
    "max_output_tokens": 8192,
    "top_p": 0.95,
    "top_k": 40
}
model=genai.GenerativeModel(
    model_name="models/gemini-1.5-flash",
    generation_config=generation_config,
)
chat_session=model.start_chat(history=[])
while True:
    text=input("Enter your prompt: ")
    response=chat_session.send_message(text)
    print(response.text)
    if text=="exit":
        break