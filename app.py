import streamlit as st
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama

st.title("College RAG Chatbot")

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="db",
    embedding_function=embedding_model
)

retriever = db.as_retriever()

llm = Ollama(model="tinyllama")

query = st.text_input("Ask your question")

if query:

    docs = retriever.invoke(query)

    context = "\n".join([doc.page_content for doc in docs])

    st.write("Retrieved Context")
    st.write(context)

    prompt = f"""
You are a college assistant chatbot.

Answer ONLY from the provided context.

If the answer is not in the context, say:
'I could not find the answer in the knowledge base.'

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    st.success(response)