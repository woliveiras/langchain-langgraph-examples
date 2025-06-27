# LangChain vs LangGraph: From Simple Chains to Complex AI Agents

This repository contains example code for the article: [LangChain vs LangGraph: From Simple Chains to Complex AI Agents](https://woliveiras.github.io/posts/langchain-vs-langgraph-from-simple-chains-to-complex-ai-agents/).

## Overview

The project demonstrates the conceptual and practical differences between LangChain and LangGraph, two powerful frameworks for building AI agent applications in Python. You will find:

- A simple Retrieval-Augmented Generation (RAG) pipeline using LangChain
- An agent workflow with conditional logic and tool use using LangGraph
- Examples that run entirely on your local machine using [Ollama](https://ollama.com/) for LLMs and embeddings

## Requirements

- Python 3.8+
- [Ollama](https://ollama.com/) installed and running
- The following Ollama models pulled:
  - `llama3`
  - `nomic-embed-text`

## Setup

1. **Clone this repository**

```sh
git clone git@github.com:woliveiras/langchain-langgraph-examples.git
cd langchain-langgraph-examples
```

2. **Pull the required models with Ollama**

```sh
ollama pull llama3
ollama pull nomic-embed-text
```

3. **Create and activate a virtual environment**

```sh
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

4. **Install dependencies**

```sh
pip install -r requirements.txt
```

## Running the Examples

- To run the LangChain example:

```sh
python langchain_ollama_example.py
```

- To run the LangGraph example:

```sh
python langgraph_ollama_example.py
```

You will see output in your terminal showing how each framework processes requests using your local models.

## Files

- `langchain_ollama_example.py`: Demonstrates a simple RAG pipeline using LangChain and Ollama.
- `langgraph_ollama_example.py`: Demonstrates an agent workflow with conditional logic using LangGraph and Ollama.
- `requirements.txt`: Python dependencies for the project.
- `.gitignore`: Standard Python and VS Code ignores.

## References

- [LangChain Documentation](https://python.langchain.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Ollama](https://ollama.com/)
- [Original Article](https://woliveiras.github.io/posts/langchain-vs-langgraph-from-simple-chains-to-complex-ai-agents/)
