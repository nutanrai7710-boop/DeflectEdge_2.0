
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from hybrid_engine import analyze_prompt

from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="DeflectEdge Security Suite V2",
    version="2.0"
)

app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PromptInput(BaseModel):
    text: str


@app.get("/")
def home():
    return {
        "message": "DeflectEdge Hybrid AI Security Engine is Online"
    }


@app.post("/scan")
@limiter.limit("5/minute")
def check_prompt(request: Request, data: PromptInput):

    # Existing hybrid engine remains the primary decision engine.
    result = analyze_prompt(data.text)

    # Transformer works as an independent advisory layer.
    try:
        from transformer_engine import analyze_with_transformer

        transformer_result = analyze_with_transformer(data.text)

        result["transformer_analysis"] = transformer_result
        result["transformer_status"] = "available"

    except Exception:
        result["transformer_analysis"] = None
        result["transformer_status"] = "unavailable"

    # Preserve all existing hybrid response fields.
    return result
