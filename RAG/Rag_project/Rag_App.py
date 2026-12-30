import os
from dotenv import load_dotenv
from openai import OpenAI
from pinecone import Pinecone
load_dotenv()
router_key=os.getenv("ROUTER_KEY")
Pinecone_key=os.getenv("Pinecone_Key")
client=OpenAI(base_url="https://openrouter.ai/api/v1", api_key=router_key)
######chunking#######
files=os.listdir("..\\rag_topic_documents")
#print(files)
chunks=[]
for f in files:
 with open(f"c:\\Users\\KAVYASRI-G6\\AI_Learning\\RAG\\rag_topic_documents\\{f}","r",encoding="utf-8") as file:
    data=file.read()
    #print(data)
    chunks.append({
      "topic":f,
      "content":data
    })
#print(chunks)
######Creating Embeddings#####
embeddings=[]
for item in chunks:
  response=client.embeddings.create(
    model="openai/text-embedding-3-small",
    input=item["content"]
    )
  embeddings.append(response.data[0].embedding)
#print(response.data)
#####Creating Pinecone documents#####
p_client=Pinecone(api_key=Pinecone_key)
index=p_client.index(host="https://rag-documents-ud8tywj.svc.aped-4627-b74a.pinecone.io")
documents=[]
for i in range(len(chunks)):
 documents.append({
    "_id":f"chunk{i}",
    "category":chunks[i]["topic"],
    "body":chunks[i]["content"],
    "embedding":embeddings[i]
 })
#####Inserting documents in VectorDB#####
index.documents.upsert(
   namespace="rag_project",
   documents=documents
)
#####Retrieval and answer generation#####
def get_data(input):
  response1= client.embeddings.create(
      model="openai/text-embedding-3-small",
      input=input
   )
#print(response.data)
  query=response1.data[0].embedding
  response2=client.responses.create(
    model="gpt-4o-mini",
    input=f"""Classify this question: {input}
    Compare the {input} with {[item["content"] for item in chunks]} and 
    get the file name from available topics: {[item["topic"] for item in chunks]}
    Return ONLY the exact filename from the available topics.
    Do not provide explanations, sentences, or quotation marks.
    If no topic matches, return null.
    """
  )
  topic=response2.output_text
  print(repr(topic))
  results=index.documents.search(
    namespace="rag_project",
    top_k=2,
    score_by=[{
      "type":"dense_vector",
      "fields":["embedding"],
      "values":query
    }],
    #filter={"category":{"$eq":topic}},
    include_fields=["category","body"]
  )
  print(results)
  retrieved=[]
  for match in results.matches:
    data=match.to_dict()
    retrieved.append({
      "title":data["category"],
      "body":data["body"]
    })
  response=client.responses.create(
      model="gpt-4o-mini",
      input=f"""Answer the user's question only using the provided document content:{retrieved}
                  User question: {input}
                  Provide only the relevant answer.
                  If the answer is not available in the retrieved content,
                  say that you don't have sufficient information.""")
  source=[item["title"] for item in retrieved]
  if not source:
    return response.output_text
  return {"source":source,
          "content":response.output_text}



