# RAG Pipelines: LightRAG and LangChain

This repository contains two implementations of Retrieval-Augmented Generation (RAG) pipelines developed for local use. The purpose is to demonstrate flexible and modular ways to build RAG systems using different tools and frameworks.

---

##  RAG Pipelines Overview

1. **LightRAG** – A lightweight, local-first RAG pipeline using simple components.
2. **LangChain RAG** – A more advanced, modular RAG pipeline built using the LangChain framework.

---

##  1. LightRAG Pipeline

LightRAG is a minimal RAG system built for fast local experimentation. It uses Ollama for LLMs, Nomic for embedding, and Jina for reranking.

### Installation

Clone the LightRAG repository and install it locally using pip:

```bash
git clone https://github.com/you/lightRAG.git
cd lightRAG
pip install -e .
```
---
##  2. LangChain Pipeline

This pipeline is based on LangChain and leverages its powerful abstraction layers for building RAG architectures.

### Installation

Simply install LangChain via pip:

```bash
pip install langchain
```
