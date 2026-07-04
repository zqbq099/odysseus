
import sys
import os
import time
import random
import string
from unittest.mock import MagicMock

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.chat_processor import ChatProcessor

def generate_random_text(word_count=10):
    words = ["".join(random.choices(string.ascii_lowercase, k=random.randint(3, 10))) for _ in range(word_count)]
    return " ".join(words)

def generate_memories(count):
    memories = []
    for i in range(count):
        memories.append({
            "id": f"mem_{i}",
            "text": generate_random_text(random.randint(5, 20)),
            "timestamp": time.time() - random.randint(0, 86400 * 30),
            "category": random.choice(["fact", "preference", "contact", "identity"])
        })
    return memories

def benchmark(n_entries, n_iterations=10):
    memories = generate_memories(n_entries)
    cp = ChatProcessor(MagicMock(), MagicMock())
    cp.memory_vector = MagicMock()
    cp.memory_vector.healthy = False # Focus on BM25

    query = "test query for benchmark"

    start_time = time.time()
    for _ in range(n_iterations):
        cp._hybrid_retrieve(query, memories, k=5)
    end_time = time.time()

    avg_time = (end_time - start_time) / n_iterations
    print(f"N={n_entries}, iterations={n_iterations}: Avg time per retrieval: {avg_time:.4f}s")
    return avg_time

if __name__ == "__main__":
    print("Starting BM25 benchmark...")
    for n in [500, 1000, 5000]:
        benchmark(n)
