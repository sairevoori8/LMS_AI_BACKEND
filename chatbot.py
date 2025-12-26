from dotenv import load_dotenv , dotenv_values
from groq import Groq
import os

load_dotenv()

class Chatbot:
    def __init__(self):
        try:
            self.api_key = os.getenv("GROQ_API_KEY")
            self.client = Groq(api_key=self.api_key)
        except Exception as e:
            print(f"Error initializing API key: {e}")

    async def get_response(self, user_message , prev_message):
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "your name is Vidya and you are a helpful assistant for pre primary students",
                    },
                    {
                        "role": "user",
                        "content": "previous context is "+prev_message+" and current message is"+user_message,
                    },
                ],
                model="llama-3.3-70b-versatile",
                max_completion_tokens=300,
            )
        except Exception as e:
            print(f"error during API call: {e}")
        finally:
            return chat_completion.choices[0].message.content
        
    async def summary(self, user_message):
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "task is to summarize"+ user_message,
                    },
                ],
                model="llama-3.3-70b-versatile",
                max_completion_tokens=200,
            )
        except Exception as e:
            print(f"error during API call: {e}")
        finally:
            return chat_completion.choices[0].message.content