import json
import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key=os.getenv("ROUTER_KEY")
client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=api_key)
schema={
    "type":"object",
    "properties":{
        "name":{
            "type":"string",
            "description":"Student's Name"
        },
        "age":{
            "type":"integer"
            #"minimum":18,
            #"maximum":30
        },
        "course":{
            "type":"string",
            "enum":["Java","Python","C++"]
        }
    },
    "required":["name","age","course"],
    "additionalProperties":False

 }

response=client.responses.create(
    model="gpt-4o-mini",
    input="Give details about Hendry:",
    text={"format":{
              "type":"json_schema",
              "name":"student-details",
              #"strict":True,
              "schema":schema
              }
        }
)
output=response.output_text
limit=3
while(limit>0):
 try:
  data=json.loads(response.output_text)
  print(data)
  break
 except json.JSONDecodeError as e:
  print("JSON Error", e)
  #error=e
  response=client.responses.create(
   model="gpt-4o-mini",
   input=f"""Correct the given mistake
   original JSON-{output}
   error-{e}
   Return only valid JSON
   """
 )
 limit-=1