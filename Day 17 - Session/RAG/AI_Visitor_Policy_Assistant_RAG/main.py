from services.llm_service import ask_visitor_policy
from services.rag_service import retrieve_policy
from models.models import VisitorRequest , VisitorResponse
from fastapi import FastAPI , HTTPException

app = FastAPI(
    description="VISITOR POLICY RAG",
    version="1.0.0"
)

@app.get(
    "/"
)
def home():
    return{
        "message":"VISITOR PLOCY HOME PAGE"
    }


@app.post(
    "/ask",
    response_model=VisitorResponse
)
def genrate_response(request:VisitorRequest):

    try:
        return ask_visitor_policy(request.question)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Document response failed"
        )