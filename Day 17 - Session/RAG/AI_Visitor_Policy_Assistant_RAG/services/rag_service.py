from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)
from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.vectorstores import FAISS


from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_EMBEDDING_DEPLOYMENT,
    AZURE_OPENAI_ENDPOINT
)

BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENT_PATH = BASE_DIR/ "data" / "visitor_policy.txt"

loader = TextLoader(
    DOCUMENT_PATH,
    encoding="utf-8"
)

documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 250,
    chunk_overlap=30
)

chunks = text_splitter.split_documents(documents)

embeddings = AzureOpenAIEmbeddings(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
    azure_deployment=AZURE_OPENAI_EMBEDDING_DEPLOYMENT
)

vector_store = FAISS.from_documents(
    chunks,
    embeddings
)

retreiver = vector_store.as_retriever(
    search_kwargs={
        "k":2
    }
)

def retrieve_policy(question: str):

    relevant_documents = retreiver.invoke(
        question
    )

    context = '\n\n'.join(
        document.page_content
        for document in relevant_documents
    )
    

    return context