import tiktoken


encoding = tiktoken.get_encoding("cl100k_base")

text = "I love to be AI Engineer"

tokens = encoding.encode(text)

print(tokens)
print(f"Token count : {len(tokens)}")
print(encoding.decode(tokens))
print(encoding.decode([0,1,2,3,4,5,6,7,8,9,10]))