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
print("=================EVALUATION===================")

from ragas.dataset_schema import SingleTurnSample
from ragas.metrics._factual_correctness import FactualCorrectness

#expected_response = "Atomic particles - electrons and protons - possess a property called electric charge that determines the magnitude and direction of the force between them. The electron charge is given the label 'negative', proton charge is given the label 'positive'. Similarly charged particles repel, dissimilar charges attract. In SI units, charge is measured in Coulombs (C). The charge on an electron is $-1.602 \times 10^{-19} \mathrm{C}$ and the charge on a proton is $+1.602 \times 10^{-19} \mathrm{C}$. Electric charge is therefore in multiples of $1.602 \times 10^{-19} \mathrm{C}$. Coulomb’s law describes the force between two point charges: they exert equal and opposite forces on each other that are directly proportional to the product of their charges $q_1 q_2$, inversely proportional to the square of the distance $r^2$ between them, and act along the straight line connecting them. Mathematically: $F = \frac{q_1 q_2}{4 \pi \varepsilon_r \varepsilon_0 r^2} \hat{r}$. $F$ is the electric force vector, $q_1$ and $q_2$ are the two point charges, $\varepsilon_0$ is the permittivity of free space ($\approx 8.854 \times 10^{-12} \ \mathrm{F/m}$), $\varepsilon_r$ is the relative permittivity of the medium, $r$ is the distance between the charges, $\hat{r}$ is the unit vector pointing from one charge to the other."
#expected_response = "Electric field lines are a visual tool used to represent electric fields, showing the direction and relative strength of the electric field at different points in space. These lines are always tangent to the electric field vector at any given point, meaning the field follows the path of the lines. Since the electric field has only one direction at any point, the lines never intersect, except at points where the field strength is zero. The lines originate from positive charges and terminate at negative charges, indicating the direction of the force a positive test charge would experience. The density of the lines indicates the magnitude of the electric field: closer lines mean a stronger field, while wider spacing represents a weaker field. Although there is no fixed mathematical rule linking line spacing to exact field strength in diagrams, the spacing is used to qualitatively show relative strength. For example, in 2D diagrams, the line spacing does not necessarily follow the physical \$r^2\$ dependence of field strength, but this simplification helps in visual representation. A more accurate depiction would require 3D spacing that follows the actual field behavior, which is much harder to draw."
expected_response = "If we have more than one charge acting on a test charge, their Coulomb forces sum vectorially - ie forces sum linearly. This implies the same therefore for electric field."
sample = SingleTurnSample(
    response=response.content,
    reference=expected_response
)
'''
from ragas.llms import LangchainLLMWrapper
from langchain_ollama import ChatOllama

llm = ChatOllama(model="gemma3n:latest", temperature=0)
evaluator_llm = LangchainLLMWrapper(llm)

async def main_1():
    scorer = FactualCorrectness(llm=evaluator_llm, mode = "F1")
    score = await scorer.single_turn_ascore(sample)
    print("Factual correctness:", score)

# Run it
asyncio.run(main_1())
'''
import asyncio
'''
from ragas.metrics import SemanticSimilarity
from ragas.embeddings import LangchainEmbeddingsWrapper
from langchain.embeddings import OllamaEmbeddings  # assuming you use nomic via Ollama

embedding_model = OllamaEmbeddings(model="nomic-embed-text")  # This runs locally with Ollama


embedding_wrapper = LangchainEmbeddingsWrapper(embedding_model)

# Step 3: Create your sample
sample = SingleTurnSample(
    response=response.content,
    reference=expected_response,
)

scorer = SemanticSimilarity(embeddings=embedding_wrapper)

async def main():
    score = await scorer.single_turn_ascore(sample)
    print(f"Semantic similarity score: {score}")

asyncio.run(main())

from ragas.dataset_schema import SingleTurnSample
from ragas.metrics import BleuScore


scorer = BleuScore()
async def main():
    score = await scorer.single_turn_ascore(sample)
    print(f"BLEU score: {score}")

asyncio.run(main())
'''
from ragas.dataset_schema import SingleTurnSample
from ragas.metrics._string import NonLLMStringSimilarity



scorer = NonLLMStringSimilarity()
async def main():
    score = await scorer.single_turn_ascore(sample)
    print(f"non llm string similarity score: {score}")

asyncio.run(main())
