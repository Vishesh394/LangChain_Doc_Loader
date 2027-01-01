# directory loader : for loading all the files in a directory and sub-directory.
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader=DirectoryLoader(
    path='dummy_pdfs',
    glob='*.pdf' , # files statisfying the given glob pattern will be loaded.
    loader_cls=PyPDFLoader 
)
docs=loader.load()
print(len(docs)) # 


print(docs[0].page_content) # first page content of first pdf file
print(docs[0].metadata) # metadata of first pdf file
print(docs[9].metadata) 

