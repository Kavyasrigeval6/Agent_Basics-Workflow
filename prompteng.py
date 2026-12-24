import os
from dotenv import load_dotenv
from openai import OpenAI
def get_response(input,instructions):
    response1=client.responses.create(
    model="gpt-4o-mini",
    instructions=instructions,
    input=input,
    )
    output1=response1.output_text
    instructions="Suggest or provide information based on the input"
    response2=client.responses.create(
        model="gpt-4o-mini",
        instructions=instructions,
        input=output1,
        )
    output2=response2.output_text
    instructions="""Suggest or provide information based on the input
                    Don't give detailed explanation.
                    provide only useful information and it should be concise"""
    response3=client.responses.create(
            model="gpt-4o-mini",
            instructions=instructions,
            input=output2,
            )
    return response3
load_dotenv()
api_key=os.getenv("ROUTER_KEY")
client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=api_key)
instructions="""
            <role>
            You are a customer support assistant
            </role>
            <context>
            User queries will be related to online shopping app .
            Products included: laptop, mobile phones and desktops 
            </context>
            <task>
            You have to provide support and solution to the queries the customer asks.
            support them with suggesting the products they require.
            Clear the doubts about the product.
            Explain the product in detail if they ask 
            </task>
            <constraint>
            Explain it in simple language.Keep it short and clear.
            </constraint>
            """
user_input=input() 
response=get_response(user_input,instructions)
print(response.output_text)
