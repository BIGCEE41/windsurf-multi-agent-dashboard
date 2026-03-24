from .state import ResearchState
from vector_memory import VectorMemory
import numpy as np

# Global memory instance
vector_memory = VectorMemory(dimension=1536)

def add_note(state: ResearchState, note: str):
    notes = state.get("notes", [])
    notes.append(note)
    state["notes"] = notes

def add_source(state: ResearchState, source: str):
    sources = state.get("sources", [])
    sources.append(source)
    state["sources"] = sources

def add_memory(content: str, source: str = "research_agent", embedding: np.ndarray = None):
    """Add content to vector memory with embedding"""
    if embedding is None:
        # In real use, generate embedding from content using OpenAI
        embedding = np.random.rand(1536)  # Placeholder
    
    metadata = {
        "content": content,
        "source": source,
        "timestamp": "2024-01-01"
    }
    
    vector_memory.add_vector(embedding, metadata)
    return metadata

def search_memory(query_embedding: np.ndarray, top_k: int = 3):
    """Search vector memory for relevant content"""
    return vector_memory.search(query_embedding, top_k)

def get_memory_context(query_text: str, top_k: int = 3) -> str:
    """Get relevant memory context for a query"""
    # Generate embedding for query (placeholder)
    query_embedding = np.random.rand(1536)  # In real use, use OpenAI embedding
    
    # Search for similar memories
    results = search_memory(query_embedding, top_k)
    
    # Format as context string
    context_parts = []
    for result in results:
        context_parts.append(f"- {result['content']} (from {result['source']})")
    
    return "\n".join(context_parts) if context_parts else "No relevant memories found."

def clear_memory():
    """Clear all vector memories"""
    vector_memory.clear()
