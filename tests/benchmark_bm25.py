
import time
import math
from src.chat_processor import ChatProcessor

class MockManager:
    def load(self, owner=None):
        return []

def benchmark():
    cp = ChatProcessor(MockManager(), MockManager())

    # Generate 2000 mock memories
    mem_entries = []
    for i in range(2000):
        mem_entries.append({
            "id": f"mem_{i}",
            "text": f"This is memory entry number {i} with some extra words to make it look like a real document. Token_X and Token_Y.",
            "timestamp": time.time() - (i * 3600)
        })

    # Add a target memory
    mem_entries[1000]["text"] += " TARGET_TOKEN"

    query = "TARGET_TOKEN"

    # Warmup
    cp._hybrid_retrieve(query, mem_entries[:10], k=5)

    start_time = time.time()
    results = cp._hybrid_retrieve(query, mem_entries, k=5)
    end_time = time.time()

    print(f"Retrieved {len(results)} results in {end_time - start_time:.4f} seconds")
    for mem in results:
        print(f"Result: {mem['id']}")

if __name__ == "__main__":
    benchmark()
