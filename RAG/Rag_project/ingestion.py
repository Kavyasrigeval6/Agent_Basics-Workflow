import os
from dotenv import load_dotenv
from openai import OpenAI
from pinecone import Pinecone
load_dotenv()
router_key=os.getenv("ROUTER_KEY")
Pinecone_key=os.getenv("Pinecone_Key")
client=OpenAI(base_url="https://openrouter.ai/api/v1", api_key=router_key)
heading_chunks=[]
with open("c:\\Users\\KAVYASRI-G6\\AI_Learning\\RAG\\doc.txt","r",encoding="utf-8") as file:
    data=file.read().split("#")
#print(data)
for text in data:
    line=text.strip().split("\n",1)
    if not text.strip() or len(line)<2:
        continue
    else:
     heading_chunks.append({
             "heading":line[0],
             "content":line[1]})
#print(heading_chunks)
embeddings=[]
for item in heading_chunks:
 response=client.embeddings.create(
   model="openai/text-embedding-3-small",
   input=item["content"]
   )
 embeddings.append(response.data[0].embedding)
print(response.data)
p_client=Pinecone(api_key=Pinecone_key)
index=p_client.index(host="https://rag-documents-ud8tywj.svc.aped-4627-b74a.pinecone.io")
documents=[]
for i in range(len(heading_chunks)):
 documents.append({
   "id":f"chunk{i}",
   "title":heading_chunks[i]["heading"],
   "content":heading_chunks[i]["content"],
   "embedding":embeddings[i]
 })
index.documents.upsert(
   namespace="doc-set",
   documents=documents
)




