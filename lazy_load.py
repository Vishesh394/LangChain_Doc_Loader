
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
loader= DirectoryLoader(
    path='dummy_pdfs',
    glob='*.pdf',
    loader_cls=PyPDFLoader

)

docs=loader.lazy_load() # This will return a generator of documents

for doc in docs:
    print(doc.metadata)

    