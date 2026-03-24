from typing import TypedDict, List, Optional, Literal

AgentName = Literal["researcher", "summarizer", "critic"]

class Message(TypedDict):
    role: Literal["user", "assistant", "system"]
    content: str
    agent: Optional[AgentName]

class ResearchState(TypedDict, total=False):
    query: str
    notes: List[str]
    sources: List[str]
    draft: str
    final_answer: str
    error: Optional[str]
    messages: List[Message]
    current_agent: AgentName
