from .state import ResearchState, Message
from .tools import web_search
from .memory import add_note, add_source, add_memory, get_memory_context
from .agent import researcher_llm, summarizer_llm, critic_llm
from utils.logger import log_agent

def _append_message(state: ResearchState, role: str, content: str, agent: str | None):
    messages = state.get("messages", [])
    messages.append(Message(role=role, content=content, agent=agent))  # type: ignore
    state["messages"] = messages

def node_researcher(state: ResearchState) -> ResearchState:
    state["current_agent"] = "researcher"
    query = state["query"]

    # Get relevant memory context
    memory_context = get_memory_context(query, top_k=3)
    
    results = web_search(query, num_results=5)
    for r in results:
        add_source(state, r)

    prompt = (
        "You are the RESEARCHER agent.\n"
        f"User query: {query}\n"
        "Relevant memory context:\n" + memory_context + "\n\n"
        "You have collected these sources:\n" + "\n".join(results) + "\n\n"
        "Extract key facts and observations. Be detailed but factual."
    )
    resp = researcher_llm.invoke(prompt)
    research_notes = resp.content

    # Store research in memory
    add_memory(research_notes, "researcher")
    add_note(state, "Researcher collected and analyzed sources.")
    _append_message(state, "assistant", research_notes, "researcher")

    log_agent("researcher", research_notes)

    return state

def node_summarizer(state: ResearchState) -> ResearchState:
    state["current_agent"] = "summarizer"
    messages = state.get("messages", [])
    researcher_output = "\n\n".join(
        m["content"] for m in messages if m.get("agent") == "researcher"
    )

    # Get relevant memory context
    memory_context = get_memory_context(state["query"], top_k=2)

    prompt = (
        "You are the SUMMARIZER agent.\n"
        f"User query: {state['query']}\n\n"
        "Relevant memory context:\n" + memory_context + "\n\n"
        "Researcher notes:\n"
        f"{researcher_output}\n\n"
        "Write a clear, structured draft answer for the user."
    )
    resp = summarizer_llm.invoke(prompt)
    draft = resp.content

    # Store draft in memory
    add_memory(draft, "summarizer")
    state["draft"] = draft
    add_note(state, "Summarizer produced a draft answer.")
    _append_message(state, "assistant", draft, "summarizer")

    log_agent("summarizer", draft)

    return state

def node_critic(state: ResearchState) -> ResearchState:
    state["current_agent"] = "critic"
    draft = state.get("draft", "")

    # Get relevant memory context
    memory_context = get_memory_context(state["query"], top_k=2)

    prompt = (
        "You are the CRITIC agent.\n"
        f"User query: {state['query']}\n\n"
        "Relevant memory context:\n" + memory_context + "\n\n"
        "Draft answer:\n"
        f"{draft}\n\n"
        "1. List weaknesses or missing points.\n"
        "2. Then provide an improved final answer."
    )
    resp = critic_llm.invoke(prompt)
    critic_output = resp.content

    # Store final answer in memory
    add_memory(critic_output, "critic")
    state["final_answer"] = critic_output
    add_note(state, "Critic reviewed and improved the answer.")
    _append_message(state, "assistant", critic_output, "critic")

    log_agent("critic", critic_output)

    return state
