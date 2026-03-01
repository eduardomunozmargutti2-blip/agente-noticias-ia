from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from . import langchain_integration
from .config import OPENAI_API_KEY

app = FastAPI(title="agente-noticias-ia", version="0.1")


class LLMRequest(BaseModel):
    prompt: str


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/llm-test")
async def llm_test(req: LLMRequest):
    if not OPENAI_API_KEY:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY not configured")
    try:
        resp = langchain_integration.generate_short_headline(req.prompt)
        return {"prompt": req.prompt, "result": resp}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

