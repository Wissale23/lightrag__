import os
import asyncio
from lightrag import LightRAG, QueryParam
from lightrag.llm.ollama import ollama_model_complete, ollama_embed
from lightrag.utils import EmbeddingFunc, logger, set_verbose_debug
from lightrag.operate import _build_query_context
from lightrag.rerank import RerankModel, jina_rerank
from httpx import AsyncClient, Timeout

timeout = Timeout(30.0)  # seconds
client = AsyncClient(timeout=timeout)


WORKING_DIR = "/Users/wissalezegzaoui/Desktop/ollama_qwen"

if not os.path.exists(WORKING_DIR):
    os.makedirs(WORKING_DIR)

# reranking function

rerank_model = RerankModel(
        rerank_func= jina_rerank,
        kwargs={
            "model": "jina-reranker-v1-base-en",
            "api_key": os.environ["JINA_API_KEY"],
            "base_url": "https://api.jina.ai/v1/rerank"
        }
    )


OLLAMA_BASE_URL = "http://ese-vm-127.ese.ic.ac.uk:8080/ollama"
OLLAMA_API_KEY = os.environ["OLLAMA_API_KEY"]

async def wrapped_ollama_complete(prompt, system_prompt=None, history_messages=[], **kwargs):
    kwargs["api_key"] = OLLAMA_API_KEY
    kwargs["host"] = OLLAMA_BASE_URL
    return await ollama_model_complete(prompt,system_prompt=system_prompt,history_messages=history_messages,**kwargs)
    
    
rag = LightRAG(
    working_dir= WORKING_DIR,
    llm_model_func = wrapped_ollama_complete,
    llm_model_name=os.getenv("LLM_MODEL", "gemma3n:latest"),
    summary_max_tokens=8192,
    embedding_func=EmbeddingFunc(
            embedding_dim=768,
            max_token_size=8192,
            func=lambda texts: ollama_embed(texts,embed_model="nomic-embed-text:latest"),host=os.getenv("EMBEDDING_BINDING_HOST", OLLAMA_BASE_URL)
    ),
    rerank_model_func = rerank_model.rerank
)


file_paths = [
    "/Users/wissalezegzaoui/Desktop/lightrag_pyy/new_notes_1.md",
    "/Users/wissalezegzaoui/Desktop/lightrag_pyy/new_notes_2.md",
    "/Users/wissalezegzaoui/Desktop/lightrag_pyy/new_notes_3.md",
    "/Users/wissalezegzaoui/Desktop/lightrag_pyy/new_notes_4.md"
    
]

for path in file_paths:
    with open(path) as f:
        rag.insert(f.read())


prompt = "What is electric charge and what is Coulomb’s law?"

'''
    # Perform naive search
print("\n=====================")
print("Query mode: naive")
print("=====================")
resp = rag.query(question, param=QueryParam(mode="naive"))
print(resp)

# Perform local search
print("\n=====================")
print("Query mode: local")
print("=====================")
resp = rag.query(question,param=QueryParam(mode="local"))
print(resp)

# Perform global search
print("\n=====================")
print("Query mode: global")
print("=====================")
resp = rag.query(question,param=QueryParam(mode="global"))
print(resp)

'''

# Perform hybrid search
print("\n=====================")
print("Query mode: hybrid")
print("=====================")

resp = rag.query(prompt,param=QueryParam(mode="hybrid",stream=True))
print(resp)
