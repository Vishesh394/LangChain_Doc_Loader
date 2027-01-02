# it is a document loader in langchain -> used to load and extract text from webpages.
# uses BeautifulSoup library under the hood to parse HTML and extract visible text.
# when to use: for blog, news article or public websites where the content is primarily text-based and static.
# disadv: Doesn't handle dynamic content or javaScriot heavy pages well( use SeleniumURLLoader for that)
#  load only static content(what's in the HTML, not what load after the page renders)


import os
os.environ["LANGCHAIN_HANDLER"] = "langchain_community.document_loaders.WebBaseLoader"
from langchain_community.document_loaders import WebBaseLoader
url = "https://en.wikipedia.org/wiki/Python_(programming_language)"
loader=WebBaseLoader(url)
docs=loader.load()
print(len(docs))

print(docs[0].metadata)
print(docs[0].page_content)