import os
from dotenv import load_dotenv
from openai import OpenAI, APIStatusError, PermissionDeniedError
load_dotenv()
api_key=os.getenv("API_key") 
client=OpenAI(api_key=api_key)
try:
    response=client.responses.create(
        model="gpt-4o-mini",
        input="list  techniques in prompt engineering?",
        instructions="Explain it in simple language"
    )
    print(response.usage.input_tokens)
    print(response.output_text)    
except PermissionDeniedError as e:
    print("Permission denied")
except APIStatusError as e:
    print("API error",e.status_code)
