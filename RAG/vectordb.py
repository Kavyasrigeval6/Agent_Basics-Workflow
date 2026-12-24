from pinecone import Pinecone, SchemaBuilder
import os
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("Pinecone_Key")
client=Pinecone(api_key=api_key)
schema=(
    SchemaBuilder()
    .add_string_field("title",full_text_search={})
    .add_string_field(name="body",full_text_search={})
    .add_dense_vector_field(name="embedding",dimension=1536,metric="cosine")
    .build()      
)
client.indexes.create(name="rag-documents",schema=schema)
