from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)
from langchain_huggingface import (
    HuggingFaceEmbeddings
)
from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from config.settings import (AZURE_OPENAI_API_KEY,AZURE_OPENAI_API_VERSION,AZURE_OPENAI_DEPLOYMENT_NAME,AZURE_OPENAI_ENDPOINT)

BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENT_PATH = BASE_DIR/ "data" / "hr_policy.txt"
VECTOR_PATH = BASE_DIR / "vector_store"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLLM-L6-v2"

# def get_embeddings():
#     return HuggingFaceEmbeddings(
#         model_name = EMBEDDING_MODEL
#     )

def get_embeddings():
    return AzureOpenAIEmbeddings(
        azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION

    )

def create_vector_store():
    #step: Load document
    loader = TextLoader(
        str(DOCUMENT_PATH),
        encoding="utf-8"
    )

    documents = loader.load()

    #step 2: Split document
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=30
    )

    chunks = splitter.split_documents(documents)

    #step 3: Genrate embeddings
    embeddings = get_embeddings()

    #step 4: Create file index
    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    #step 5: Save index
    vector_store.save_local(str(VECTOR_PATH))

    return{
        "message":"Vector store created",
        "total_chunks": len(chunks)
    }