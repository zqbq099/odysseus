import pytest
import math
import time
from collections import Counter
from typing import List, Dict
from src.chat_processor import ChatProcessor, _content_tokens

# A copy of the original _bm25_score and _hybrid_retrieve for regression testing
def _bm25_score_original(query_toks, mem_id, mem_token_cache, doc_freq, N):
    mem_toks = mem_token_cache.get(mem_id, set())
    if not mem_toks or not query_toks:
        return 0.0
    score = 0.0
    mem_len = len(mem_toks)
    avg_len = max(sum(len(v) for v in mem_token_cache.values()) / N, 1)
    k1, b = 1.5, 0.75
    for qt in query_toks:
        if qt not in mem_toks:
            continue
        df = doc_freq.get(qt, 0)
        idf = math.log((N - df + 0.5) / (df + 0.5) + 1)
        tf = 1  # binary presence (memory entries are short)
        tf_norm = (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * mem_len / avg_len))
        score += idf * tf_norm
    return score

def hybrid_retrieve_original(message: str, mem_entries: list, k: int = 5) -> list:
    if not mem_entries or not message.strip():
        return []

    now = time.time()
    query_tokens = _content_tokens(message)

    if not query_tokens:
        return []

    N = len(mem_entries)
    doc_freq = Counter()
    mem_token_cache = {}
    for mem in mem_entries:
        toks = set(_content_tokens(mem["text"]))
        mem_token_cache[mem["id"]] = toks
        for t in toks:
            doc_freq[t] += 1

    scored = []
    for mem in mem_entries:
        mid = mem["id"]
        kw = _bm25_score_original(query_tokens, mid, mem_token_cache, doc_freq, N)
        kw_norm = min(kw / 6.0, 1.0) if kw > 0 else 0.0

        ts = mem.get("timestamp", 0)
        days_old = max((now - ts) / 86400, 0)
        recency = 1.0 / (1.0 + days_old * 0.05)

        # Gate: need real relevance
        if kw_norm < 0.08:
            continue
        final = (0.95 * kw_norm) + (0.05 * recency)

        if final > 0.12:
            scored.append((final, mem))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [mem for _, mem in scored[:k]]

class MockMemoryManager:
    def load(self, owner=None):
        return []

class MockPersonalDocsManager:
    pass

@pytest.fixture
def chat_processor():
    return ChatProcessor(MockMemoryManager(), MockPersonalDocsManager())

def test_hybrid_retrieve_regression(chat_processor):
    mem_entries = [
        {"id": "1", "text": "I like pizza and pasta.", "timestamp": time.time() - 100},
        {"id": "2", "text": "My phone number is 123-456-7890.", "timestamp": time.time() - 200, "category": "contact"},
        {"id": "3", "text": "I am an engineer.", "timestamp": time.time() - 300, "category": "identity"},
        {"id": "4", "text": "The weather is nice today.", "timestamp": time.time() - 400},
        {"id": "5", "text": "Pizza is delicious.", "timestamp": time.time() - 50},
    ]

    query = "What is your phone number and do you like pizza?"

    # Before optimization
    original_results = hybrid_retrieve_original(query, mem_entries, k=3)

    # After optimization
    optimized_results = chat_processor._hybrid_retrieve(query, mem_entries, k=3)

    assert [m["id"] for m in original_results] == [m["id"] for m in optimized_results]

def test_hybrid_retrieve_empty_query(chat_processor):
    mem_entries = [{"id": "1", "text": "Some memory", "timestamp": time.time()}]
    results = chat_processor._hybrid_retrieve("", mem_entries)
    assert results == []

def test_hybrid_retrieve_no_memories(chat_processor):
    results = chat_processor._hybrid_retrieve("query", [])
    assert results == []

def test_hybrid_retrieve_no_meaningful_tokens(chat_processor):
    mem_entries = [{"id": "1", "text": "Some memory", "timestamp": time.time()}]
    # "is a" are stopwords and < 3 chars
    results = chat_processor._hybrid_retrieve("is a", mem_entries)
    assert results == []
