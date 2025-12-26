from chatbot import Chatbot
import asyncio
from dotenv import load_dotenv, dotenv_values 
load_dotenv()
import os
print("Loaded environment variables:", dotenv_values())
print(os.getenv("GROQ_API_KEY"))

Cb = Chatbot()
async def test_get_response():
    user_message = "What is the capital of France?"
    prev_message = "The capital of Germany is Berlin."
    response = await Cb.get_response(user_message, prev_message)
    print("Response from get_response:", response)
asyncio.run(test_get_response())