from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv("hello.env")

class Chatbot:
    def __init__(self):
        try:
            self.api_key = os.getenv("GROQ_API_KEY")
            self.client = Groq(api_key=self.api_key)
        except Exception as e:
            print(f"Error initializing API key: {e}")

    async def get_response(self, user_message):
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": user_message,
                    }
                ],
                model="llama-3.3-70b-versatile",
            )
        except Exception as e:
            print(f"error during API call: {e}")
        finally:
            return chat_completion.choices[0].message.content