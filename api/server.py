from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Literal

from graph.nodes import (
    node_researcher,
    node_summarizer,
    node_critic,
)
from graph.state import ResearchState

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Graph Structure Endpoint
# -----------------------------
@app.get("/graph")
def get_graph_structure():
    return {
        "nodes": [
            {"id": "researcher", "label": "Researcher"},
            {"id": "summarizer", "label": "Summarizer"},
            {"id": "critic", "label": "Critic"},
        ],
        "edges": [
            {"from": "researcher", "to": "summarizer"},
            {"from": "summarizer", "to": "critic"},
        ]
    }

# -----------------------------
# WebSocket Event Model
# -----------------------------
class TraceEvent(BaseModel):
    agent: Literal["researcher", "summarizer", "critic", "system"]
    phase: Literal["start", "end", "done"]
    output: str | None = None
    final_answer: str | None = None

# -----------------------------
# WebSocket Execution
# -----------------------------
@app.websocket("/ws/run")
async def ws_run(websocket: WebSocket):
    await websocket.accept()
    try:
        data = await websocket.receive_json()
        query = data.get("query", "")

        state: ResearchState = {
            "query": query,
            "notes": [],
            "sources": [],
            "messages": [],
        }

        # RESEARCHER
        await websocket.send_json({"agent": "researcher", "phase": "start"})
        node_researcher(state)
        researcher_out = next(
            (m["content"] for m in reversed(state["messages"]) if m.get("agent") == "researcher"),
            ""
        )
        await websocket.send_json({
            "agent": "researcher",
            "phase": "end",
            "output": researcher_out
        })

        # SUMMARIZER
        await websocket.send_json({"agent": "summarizer", "phase": "start"})
        node_summarizer(state)
        summarizer_out = next(
            (m["content"] for m in reversed(state["messages"]) if m.get("agent") == "summarizer"),
            ""
        )
        await websocket.send_json({
            "agent": "summarizer",
            "phase": "end",
            "output": summarizer_out
        })

        # CRITIC
        await websocket.send_json({"agent": "critic", "phase": "start"})
        node_critic(state)
        critic_out = next(
            (m["content"] for m in reversed(state["messages"]) if m.get("agent") == "critic"),
            ""
        )
        await websocket.send_json({
            "agent": "critic",
            "phase": "end",
            "output": critic_out
        })

        # DONE
        await websocket.send_json({
            "agent": "system",
            "phase": "done",
            "final_answer": state.get("final_answer", "")
        })

    except WebSocketDisconnect:
        pass

# -----------------------------
# Serve Web UI
# -----------------------------
app.mount("/ui", StaticFiles(directory="web"), name="ui")
