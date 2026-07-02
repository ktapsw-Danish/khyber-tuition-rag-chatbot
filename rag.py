"""
Core RAG (Retrieval-Augmented Generation) logic.

This module:
1. Loads company data from data/company_info.txt and data/products.xlsx
2. Splits the text into overlapping chunks
3. Embeds the chunks using Google's Gemini embedding model
4. Stores the embeddings in a FAISS vector index (in memory, built once at startup)
5. Given a question, retrieves the top-3 most relevant chunks and asks Gemini
   to answer using ONLY that retrieved content
"""

import os
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader, UnstructuredExcelLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
load_dotenv()

DATA_DIR = "data"
TXT_PATH = os.path.join(DATA_DIR, "company_info.txt")
XLSX_PATH = os.path.join(DATA_DIR, "products.xlsx")

EMBEDDING_MODEL = "gemini-embedding-001"
LLM_MODEL = "gemini-2.5-flash"

SYSTEM_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template=(
        "You are a helpful assistant that answers questions using ONLY the "
        "company data provided below. Do not use any outside knowledge.\n\n"
        "If the answer is not contained in the context, respond exactly with: "
        "\"I don't know\"\n\n"
        "Context:\n{context}\n\n"
        "Question: {question}\n\n"
        "Answer:"
    ),
)


def load_documents():
    """Load the .txt and .xlsx files and combine them into one document list."""
    documents = []

    txt_loader = TextLoader(TXT_PATH, encoding="utf-8")
    documents.extend(txt_loader.load())

    xlsx_loader = UnstructuredExcelLoader(XLSX_PATH, mode="elements")
    documents.extend(xlsx_loader.load())

    return documents


def build_vector_store():
    """Load, chunk, embed, and index all company documents. Runs once at startup."""
    documents = load_documents()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)

    embeddings = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)
    vector_store = FAISS.from_documents(chunks, embeddings)

    return vector_store


def get_answer(vector_store, question: str) -> str:
    """Retrieve the top-3 relevant chunks for a question and ask Gemini to answer."""
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    relevant_docs = retriever.invoke(question)

    context = "\n\n".join(doc.page_content for doc in relevant_docs)

    llm = ChatGoogleGenerativeAI(model=LLM_MODEL, temperature=0)
    prompt = SYSTEM_PROMPT.format(context=context, question=question)

    response = llm.invoke(prompt)
    return response.content
