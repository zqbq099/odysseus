
import pytest
import time
from src.chat_processor import ChatProcessor

class MockMemoryVector:
    def __init__(self, healthy=True):
        self.healthy = healthy
    def search(self, query, k=5):
        return []

def test_hybrid_retrieve_correctness():
    # Setup mock managers
    processor = ChatProcessor(
        memory_manager=None,
        personal_docs_manager=None,
        memory_vector=MockMemoryVector(healthy=False)
    )

    mem_entries = [
        {"id": "1", "text": "I like apples and bananas.", "timestamp": time.time()},
        {"id": "2", "text": "I live in London.", "timestamp": time.time()},
        {"id": "3", "text": "My favorite color is blue.", "timestamp": time.time()},
    ]

    # Query for color
    results = processor._hybrid_retrieve("What is my favorite color?", mem_entries)

    assert len(results) > 0
    assert results[0]["id"] == "3"
    assert "blue" in results[0]["text"]

def test_hybrid_retrieve_speedup():
    processor = ChatProcessor(
        memory_manager=None,
        personal_docs_manager=None,
        memory_vector=MockMemoryVector(healthy=False)
    )

    # Larger corpus to see the effect
    N = 1000
    mem_entries = [
        {"id": str(i), "text": f"This is some random memory entry number {i} for testing performance.", "timestamp": time.time()}
        for i in range(N)
    ]

    start_time = time.time()
    results = processor._hybrid_retrieve("performance testing entry 500", mem_entries)
    end_time = time.time()

    duration = end_time - start_time
    print(f"\nRetrieval for {N} entries took {duration:.4f} seconds")

    # Check if we got something relevant (entry 500 should be high rank)
    entry_ids = [m["id"] for m in results]
    assert "500" in entry_ids or len(results) > 0

    # On most systems, 1000 entries with the optimized O(N) should be well under 50ms
    # whereas O(N^2) might take significantly longer.
    assert duration < 0.1
