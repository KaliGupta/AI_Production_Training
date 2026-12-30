from service.ingestion_service import create_vector_store
from service.rag_service import ask_hr_policy
from models.rag_model import RAGResponse , RAGRequest
from fastapi import FastAPI , HTTPException

app = FastAPI(
    description="HR POLICY RAG",
    version="1.0.0"
)

@app.get(
    "/"
)
def home():
    return{
        "message":"HR PLOCY HOME PAGE"
    }


@app.post(
    "/ingest"
)
def ingest_documemts():

    try:
        return create_vector_store()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Document ingestion failed"
        )

@app.post(
    "/ask",
    response_model=RAGResponse
)
def genrate_response(request:RAGRequest):

    try:
        return ask_hr_policy(request.question)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Document response failed"
        )