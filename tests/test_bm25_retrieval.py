
import sys
import os
import time
from unittest.mock import MagicMock

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.chat_processor import ChatProcessor

def test_hybrid_retrieve_correctness():
    cp = ChatProcessor(MagicMock(), MagicMock())
    cp.memory_vector = MagicMock()
    cp.memory_vector.healthy = False

    now = time.time()
    memories = [
        {"id": "1", "text": "The quick brown jumpingfox jumps over the lazy dog.", "timestamp": now, "category": "fact"},
        {"id": "2", "text": "Artificial intelligence is transforming the world.", "timestamp": now, "category": "fact"},
        {"id": "3", "text": "The jumpingfox is a clever creature.", "timestamp": now, "category": "fact"},
    ]

    # Test query for 'jumpingfox'
    results = cp._hybrid_retrieve("jumpingfox", memories, k=2)
    result_ids = [m["id"] for m in results]

    print(f"Results for 'jumpingfox': {result_ids}")
    assert "1" in result_ids or "3" in result_ids
    assert len(results) <= 2

    # Test query for 'intelligence'
    results = cp._hybrid_retrieve("intelligence", memories, k=1)
    result_ids = [m["id"] for m in results]
    print(f"Results for 'intelligence': {result_ids}")
    assert results[0]["id"] == "2"

    print("Retrieval correctness test passed!")

if __name__ == "__main__":
    test_hybrid_retrieve_correctness()
