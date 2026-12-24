import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key=os.getenv("API_key")
#print(api_key)
client=OpenAI(api_key=api_key)
response=client.responses.create(model="gpt-4o-mini",
    input="Explain various fields under GenAI",
    temperature=0.4)
print(response.output_text)