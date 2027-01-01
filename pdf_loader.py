from langchain_community.document_loaders import PyPDFLoader 
loader = PyPDFLoader('Resume.pdf')
docs = loader.load()

print(type(docs))

print(len(docs))  # shows the number of document objects in the pdf coz the number of pages in the pdf is also same.

print(docs[0].page_content)
print(docs[0].metadata)
