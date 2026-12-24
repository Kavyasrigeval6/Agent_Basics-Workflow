import tiktoken
text="Practising tokenization"
encoding=tiktoken.get_encoding("o200k_base")
tokens=encoding.encode(text)
print("TokenIDs;", tokens)
print("No of Tokens",len(tokens))
for i in tokens:
    print(encoding.decode([i]))