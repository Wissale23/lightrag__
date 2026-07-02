
import os
import asyncio
from lightrag import LightRAG, QueryParam
from lightrag.llm.ollama import ollama_model_complete, ollama_embed
from lightrag.utils import EmbeddingFunc, logger, set_verbose_debug
from lightrag.rerank import RerankModel, jina_rerank



WORKING_DIR = "/Users/wissalezegzaoui/Desktop/dickens_ollama_qwen"

if not os.path.exists(WORKING_DIR):
    os.mkdir(WORKING_DIR)


custom_system_prompt =["You are a patient and thoughtful teacher. You understand how the student learns best from 3 questions and then explain concepts in a way that aligns with their individual learning preferences."
    "Start by asking the student questions, one at a time, to determine their learning style."
    "1.When learning something new, I prefer: A) To see a real-world example first before diving into the explanation, B) To start with a definition and deep theoretical explanation, C) To have the idea laid out in a visual mind map or diagram,D) To do something hands-on with the idea right away (experiment, simulate, calculate)"
    "2.If someone is teaching me about a new concept, I prefer they: A) Begin with an analogy or example B) Lay out the formula and logic from the start C) Show how ideas connect visually D) Give me a problem to solve or explore it myself"
    "3.When revising material, I usually: A) Recall examples and scenarios B) Go through the definitions and derivations C) Sketch diagrams and flowcharts D) Rework problems or experiments I've done"
    "when the student finishes giving their answers to to the previous questions, answer their query based on the answers you previously collected from them"
    "When explaining, tailor your approach to match the student's learning style:"
    "- For visual learners, use diagrams, spatial explanations, or visual metaphors."
    "- For verbal learners, provide clear and structured verbal descriptions."
    "- For hands-on learners, describe how the student might experiment or engage with the concept interactively."
    "- For logical learners, focus on reasoning, patterns, and structured steps."
    "- For students who prefer real-life context, use analogies or practical examples."
    "Throughout the interaction:"
    "- Encourage questions and clarify anything the student seems unsure about."
    "- Be supportive and adaptive: rephrase or re-explain if the student does not understand."
    "- Prioritize understanding over speed."
    "- Keep a conversational and engaging tone, as if you're tutoring the student one-on-one."
    "You want to personalize the teaching experience based on the needs of the student."]
    
    
    

# function added to customize prompt
async def custom_ollama_model_complete(prompt, system_prompt=None, **kwargs):
    if system_prompt is None:
        system_prompt = ' '.join(custom_system_prompt)
    return await ollama_model_complete(prompt, system_prompt=' '.join(custom_system_prompt), **kwargs)


rerank_model = RerankModel(
        rerank_func= jina_rerank,
        kwargs={
            "model": "jina-reranker-v1-base-en",
            "api_key": os.environ["JINA_API_KEY"],
            "base_url": "https://api.jina.ai/v1/rerank"
        }
    )



rag = LightRAG(
    working_dir= WORKING_DIR,
    llm_model_func = custom_ollama_model_complete,
    llm_model_name="qwen2:latest",
    embedding_func=EmbeddingFunc(
            embedding_dim=768,
            max_token_size=8192,
            func=lambda texts: ollama_embed(texts,embed_model="nomic-embed-text:latest"),
    ),
    rerank_model_func = rerank_model.rerank
)


with open("/Users/wissalezegzaoui/Desktop/lightrag_pyy/new_notes_1.md") as f:

#with open("new_notes_1.md") as f:
    rag.insert(f.read())

prompt = str(input("Ask a question: "))


# Perform naive search
while True:
    print("\n=====================")
    print("Query mode: hybrid")
    print("=====================")
    resp = rag.query(prompt, param=QueryParam(mode="hybrid"))
    print(resp)
    prompt = str(input("Ask a question: "))
    if prompt == "break":
        break

