
fixed_chunks=[]
#chunks[0]=""
with open("c:\\Users\\KAVYASRI-G6\\AI_Learning\\RAG\\text.txt","r", encoding="utf-8") as file:
    text=file.read().split()
i=0
chunk=[]
for i in range(0,len(text),100):
   chunk=" ".join(text[i:i+100])
   fixed_chunks.append(chunk)
   chunk=[]
#print("fixed chunks",fixed_chunks)
#####overlapped chunking
overlapped_chunks=[]
chunk_size=100
overlap=20
step=chunk_size-overlap
for i in range(0,len(text),step):
    chunk=" ".join(text[i:i+100])
    overlapped_chunks.append(chunk)
    chunk=[]
#print("overlapped chunks",overlapped_chunks)
#######heading chunks
from langchain_community.document_loaders import TextLoader
loader=TextLoader("c:\\Users\\KAVYASRI-G6\\AI_Learning\\RAG\\doc.md")
docs=loader.load()
chunk=[]
heading_chunks=[]
content=docs[0].page_content##entire content will be as a string
chunk=content.split("\n")##separated as each line
#print(chunk)
#########
#current_chunk=[]
for line in chunk:
    if line.startswith("#"):
     current_chunk=[]
     current_chunk=" ".join(line)
    else:
     current_chunk=" ".join(line) 
    heading_chunks.append(current_chunk)
   
        
print(heading_chunks)

