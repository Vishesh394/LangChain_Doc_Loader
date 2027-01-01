from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader=DirectoryLoader(
    path='dummy_pdfs',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs=loader.load()

# loaded all the pdf files in the dirrectory in docs list
#  below loop will print the metadata of all the document object of pdf files loaded in the memory

for doc in docs:
    print(doc.metadata) 

