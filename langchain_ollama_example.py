from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama, OllamaEmbeddings

# 1. Set up the LLM and Embeddings model using Ollama
# Make sure Ollama is running with the required models:
# ollama pull llama3
# ollama pull nomic-embed-text
llm = ChatOllama(model="llama3")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 2. Create a simple text source and Vector Store
text_chunks = [
    "LangGraph is a library for building stateful, multi-actor applications with LLMs.",
    "It extends the LangChain ecosystem and enables creating cyclical graphs.",
    "LangChain is primarily used for creating linear sequences of LLM calls (chains).",
    "You can use LangChain Expression Language (LCEL) to compose these chains."
]
# Create a vector store from the text chunks
# This will index the text chunks and allow for efficient retrieval
vectorstore = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

# 3. Create a Prompt Template
template = """
Answer the question based only on the following context:
{context}

Question: {question}
"""
prompt = ChatPromptTemplate.from_template(template)

# 4. Build the RAG Chain using LCEL
retrieval_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# 5. Invoke the chain
question = "What is LangGraph used for?"
response = retrieval_chain.invoke(question)
retrieval_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

print("Question:", question)
print("Answer:", response)

question_two = "What is the main feature of LangChain?"
response_two = retrieval_chain.invoke(question_two)

print("\nQuestion:", question_two)
print("Answer:", response_two)