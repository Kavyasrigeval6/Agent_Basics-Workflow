import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_url=os.getenv("ROUTER_KEY") 
client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=api_url)
text= [
    "I love playing football.",
    "I enjoy playing soccer.",
    "The stock market is falling."
]
response=client.embeddings.create(
    model="text-embedding-3-small",
    input=text
)
print(response.data)