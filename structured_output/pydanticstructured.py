import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel
class pymodel(BaseModel):
    language:str
    creator:str
    released_year:int
load_dotenv()
api_key=os.getenv("ROUTER_KEY")
client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=api_key)
response=client.responses.parse(
    model="gpt-4o-mini",
    input="Give me details about python",
    text_format=pymodel
)
print(response.output_text)
data=response.output_parsed
print(data)



  