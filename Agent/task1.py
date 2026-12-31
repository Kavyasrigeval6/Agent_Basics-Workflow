import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key=os.getenv("ROUTER_KEY")
client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=api_key)
def call_llm():
    pass
def begin_agent(question):
    state={
        "question":question,
        "tool_result":None
    }
    while True:
        response=call_llm(
            state["question"],
            state["tool_result"]
        )