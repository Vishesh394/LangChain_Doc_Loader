from langchain_community.document_loaders import PyPDFLoader 
loader = PyPDFLoader('Resume.pdf')
docs = loader.load()

print(type(docs))

print(len(docs))  # shows the number of document objects in the pdf coz the number of pages in the pdf is also same.

print(docs[0].page_content)
print(docs[0].metadata)
print(docs[1].page_content)
print(docs[1].metadata)


# Limitations: this loader uses pyPDF loader 
# there are arious pdf loaders in langchain_community.document_loaders which can be used to load pdfs of different content types
# for ex: for scanned pdfs -> unstructured pdfs -> pdfplumber loader can be used 













