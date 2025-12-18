import os

from groq import Groq

client = Groq(
    api_key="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",
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Explain the importance of fast language models",
        }
    ],
    model="llama-3.3-70b-versatile",
)

print(chat_completion.choices[0].message.content)