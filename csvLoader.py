# this document loader used to load CSV files into the langchain document objects one per row, by default

from langchain_community.document_loaders import CSVLoader
loader=CSVLoader(file_path='dummy_customer_orders.csv')

docs=loader.load()
print(len(docs)) # rowise 
print(docs[0])
print(docs[0].page_content) # first row content of first csv file
print(docs[0].metadata) # metadata of first csv file



# there are a wide range of document loaders available in langchain_community.document_loaders which can be used to load different types of documents like pdfs, text files, csv files, word files, html files, etc.
#  we can create our custom document loader by extending the base class DocumentLoader 
# and implementing the load() method which returns a list of Document objects.
