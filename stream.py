import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key=os.getenv("ROUTER_KEY") 
client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=api_key)
response=client.responses.create(
    model="gpt-4o-mini",
    input="What is the purpose of generative-AI",
    temperature=0.2,
    stream=True
)
for event in response:
    if event.type == "response.output_text.delta":
        print(event.delta, end=" ",flush=True)

        