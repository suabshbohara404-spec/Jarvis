
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

def ask_jarvis(question):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question
    )
    return response.text

def start_jarvis():
    print("================================")
    print("       JARVIS AI ASSISTANT")
    print("================================")
    print("Hello brother! I am ready.")

    while True:
        question = input("\nYou: ")

        if question.lower() in ["exit", "quit", "stop"]:
            print("JARVIS: Goodbye brother!")
            break

        try:
            answer = ask_jarvis(question)
            print("\nJARVIS:", answer)
        except Exception as error:
            print("\nJARVIS Error:", error)

if __name__ == "__main__":
    start_jarvis()

