import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key=os.getenv("ROUTER_KEY")
client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=api_key)
message=[]
while True:
    user_input=input("user: ")
    if user_input.lower() == "exit":
        break
    else:
        message.append({"role":"user","content":user_input})
    response=client.responses.create(
     model="gpt-4o-mini",
     instructions="Explain in simple language",
     input=message
    )
    print("Assistant: ",response.output_text)
    message.append({"role":"assistant","content":response.output_text})
#print(message)
print(response.usage.input_tokens)

