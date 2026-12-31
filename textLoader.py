from langchain_community.document_loaders import TextLoader

loader = TextLoader('new_year_poem.txt')
docs= loader.load()
print(type(docs))
print(len(docs))
print(docs[0])
print(type(docs[0]))
print(docs[0].page_content)
print(docs[0].metadata)   # provide metadata for the docs
