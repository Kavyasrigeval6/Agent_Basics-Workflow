import os
from dotenv import load_dotenv
from openai import OpenAI
from pinecone import Pinecone
load_dotenv()
router_key=os.getenv("ROUTER_KEY")
client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=router_key)
fixed_chunks=[]
with open("c:\\Users\\KAVYASRI-G6\\AI_Learning\\RAG\\text.txt","r", encoding="utf-8") as file:
    text=file.read().split()
chunk=[]
for i in range(0,len(text),100):
   chunk=" ".join(text[i:i+100])
   fixed_chunks.append(chunk)
   chunk=[]
response= client.embeddings.create(
    model="openai/text-embedding-3-small",
    input=fixed_chunks
)
embeddings=[item.embedding for item in response.data]
documents=[]
Pinecone_key=os.getenv("Pinecone_Key")
P_client=Pinecone(api_key=Pinecone_key)
index=P_client.index(host="https://rag-documents-ud8tywj.svc.aped-4627-b74a.pinecone.io")
documents=[]
for i in range(len(fixed_chunks)):
    documents.append({
        "_id":f"chunk_{i}",
        "title":f"chunk {i}",
        "body":fixed_chunks[i],
        "embedding":embeddings[i],
        "source":"text.txt"
    })
print(documents[0])
print(type(documents[0]["_id"]))
index.documents.upsert(
    namespace="rag-data",
    documents=documents
)
question="What is Machine Learning"
response= client.embeddings.create(
    model="openai/text-embedding-3-small",
    input=question
)
query=response.data[0].embedding
response=client.responses.create(
    model="gpt-4o-mini",
    input=question
)
print(response.output_text)