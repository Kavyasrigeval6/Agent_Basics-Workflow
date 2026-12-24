import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
api_key=os.getenv("GEMINI_KEY")
client=genai.Client(api_key=api_key)
message=[{"role":"user", "parts":[{"text":"Give 5 lines about LLM"}]}]
response=client.models.generate_content(
    model="gemini-3.8-flash",
    contents=message
)
message.append({"role":"model","parts":[{"text":response.text}]})
print(message)