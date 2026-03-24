from fastapi import FastAPI
from api.server import app

@app.get("/")
def root():
    return {"status": "backend running"}

@app.post("/agent/research")
async def run_research_agent(payload: dict):
    query = payload.get("query", "")
    # This would need the research agent implementation
    result = f"Research query received: {query}"
    return {"response": result}
