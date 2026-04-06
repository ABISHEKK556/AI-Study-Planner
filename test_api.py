from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
# Paste your Groq API key here
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",   # ✅ Updated model
    messages=[
        {"role": "user", "content": "Say hello in one sentence"}
    ],
)

print(response.choices[0].message.content)