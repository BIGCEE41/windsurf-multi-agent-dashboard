import numpy as np
from typing import List, Dict, Any
from dataclasses import dataclass

@dataclass
class VectorMemory:
    """Vector-based memory system for storing and retrieving research information"""
    
    def __init__(self, dimension: int = 1536):
        self.dimension = dimension
        self.vectors: List[np.ndarray] = []
        self.metadata: List[Dict[str, Any]] = []
    
    def add_vector(self, vector: np.ndarray, metadata: Dict[str, Any]) -> None:
        """Add a vector with associated metadata"""
        if len(vector) != self.dimension:
            raise ValueError(f"Vector dimension {len(vector)} doesn't match expected {self.dimension}")
        
        self.vectors.append(vector)
        self.metadata.append(metadata)
    
    def search(self, query_vector: np.ndarray, top_k: int = 5) -> List[Dict[str, Any]]:
        """Search for most similar vectors"""
        if len(self.vectors) == 0:
            return []
        
        similarities = []
        for i, stored_vector in enumerate(self.vectors):
            similarity = np.dot(query_vector, stored_vector) / (
                np.linalg.norm(query_vector) * np.linalg.norm(stored_vector)
            )
            similarities.append((similarity, i))
        
        similarities.sort(reverse=True)
        
        results = []
        for similarity, idx in similarities[:top_k]:
            result = self.metadata[idx].copy()
            result['similarity'] = similarity
            results.append(result)
        
        return results
    
    def get_all(self) -> List[Dict[str, Any]]:
        """Get all stored memories"""
        return self.metadata
    
    def clear(self) -> None:
        """Clear all memories"""
        self.vectors = []
        self.metadata = []
    
    def size(self) -> int:
        """Get number of stored memories"""
        return len(self.vectors)

# Example usage
if __name__ == "__main__":
    # Create vector memory
    memory = VectorMemory(dimension=1536)
    
    # Add some example vectors (in real use, these would be embeddings from text)
    example_vector1 = np.random.rand(1536)
    example_vector2 = np.random.rand(1536)
    
    memory.add_vector(example_vector1, {
        "content": "Reinforcement learning uses rewards",
        "source": "research_agent",
        "timestamp": "2024-01-01"
    })
    
    memory.add_vector(example_vector2, {
        "content": "Supervised learning uses labeled data",
        "source": "research_agent", 
        "timestamp": "2024-01-01"
    })
    
    # Search for similar content
    query = np.random.rand(1536)
    results = memory.search(query, top_k=2)
    
    print(f"Memory size: {memory.size()}")
    print(f"Search results: {results}")
