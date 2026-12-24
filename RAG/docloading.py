from langchain_community.document_loaders import TextLoader
loader=TextLoader("c:\\Users\\KAVYASRI-G6\\AI_Learning\\RAG\\text.txt")
docs=loader.load()
print(type(docs))
print(docs[0].page_content)
print(docs[0].metadata)
print(len(docs))