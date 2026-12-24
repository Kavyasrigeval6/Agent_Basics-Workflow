import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
api_key=os.getenv("GEMINI_KEY")
client=genai.Client(api_key=api_key)
response=client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain various fields in GenAI",
    config=types.GenerateContentConfig(
        temperature=0.2)
)
print(response.text)
