from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Preloan Sentiment AI Agent", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/analyze/text")
async def analyze_text():
    # TODO: 实现舆情分析逻辑
    return {"risk_level": "low", "reasoning": "placeholder"}
