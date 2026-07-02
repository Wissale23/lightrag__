from langchain_ollama.chat_models import ChatOllama
from langchain_core.messages import HumanMessage
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma #try different vector databases
from langchain.schema import Document
import os 
from langchain.text_splitter import RecursiveCharacterTextSplitter

import asyncio
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import Chroma



# for file loading
loader = TextLoader("new_notes_1.md")
documents = loader.load()

# chunking: try other chunking methods
'''
splitter = MarkdownHeaderTextSplitter(headers_to_split_on=[
    ("#", "h1"),
    ("##", "h2"),
    ("###", "h3"),
])
docs = splitter.split_text(documents[0].page_content)
'''
# this is another chunking method too:

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)

# here i am splitting the document into chunks
docs = text_splitter.split_documents(documents)




# for langchain
chunked_docs = [Document(page_content=chunk.page_content) for chunk in docs]


# here is where we use Embedding model and store the vectors in the vector db chroma

embedding_model = OllamaEmbeddings(model="nomic-embed-text:latest") # embedding model used
vector_store = Chroma.from_documents(chunked_docs, embedding_model)


OLLAMA_BASE_URL = "http://ese-vm-127.ese.ic.ac.uk:8080/ollama" # using the right link
OLLAMA_API_KEY = os.environ["OLLAMA_API_KEY"]
OLLAMA_MODEL = "gemma3n:latest"

llm = ChatOllama(
    base_url=OLLAMA_BASE_URL,
    model=OLLAMA_MODEL,
    client_kwargs={
        "headers": {
            "Authorization": f"Bearer {OLLAMA_API_KEY}",
            "Content-Type": "application/json",
        }
    },
    streaming=False,
    verbose=True,
)


def retriever(query):
    results = vector_store.similarity_search(query, k=3) #    Semantic search
    return [doc.page_content for doc in results]

#query = "What is the relationship between electric field lines and electric fields?"
query = "When do we have to sum Coulomb forces and electric fields?"
#query = "What is electric charge and what is Coulomb’s law?"
context_docs = retriever(query)
system_message = f"Answer the question using this knowledge base:\n{chr(10).join(context_docs)}"

response = llm.invoke([
    HumanMessage(content=system_message),
    HumanMessage(content=query)
])

print(response.content)
