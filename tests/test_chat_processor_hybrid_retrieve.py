
import pytest
from src.chat_processor import ChatProcessor

class MockManager:
    def load(self, owner=None):
        return []

@pytest.fixture
def chat_processor():
    return ChatProcessor(MockManager(), MockManager())

def test_hybrid_retrieve_basic(chat_processor):
    mem_entries = [
        {"id": "1", "text": "I like apples", "timestamp": 1000},
        {"id": "2", "text": "I like oranges", "timestamp": 1000},
        {"id": "3", "text": "Bananas are yellow", "timestamp": 1000},
    ]
    # "apples" should match entry 1
    results = chat_processor._hybrid_retrieve("apples", mem_entries, k=1)
    assert len(results) == 1
    assert results[0]["id"] == "1"

def test_hybrid_retrieve_multiple_matches(chat_processor):
    mem_entries = [
        {"id": "1", "text": "The quick brown fox", "timestamp": 1000},
        {"id": "2", "text": "The quick brown dog", "timestamp": 1000},
        {"id": "3", "text": "Slow red cat", "timestamp": 1000},
    ]
    results = chat_processor._hybrid_retrieve("quick brown", mem_entries, k=2)
    assert len(results) == 2
    ids = {r["id"] for r in results}
    assert "1" in ids
    assert "2" in ids

def test_hybrid_retrieve_empty_corpus(chat_processor):
    assert chat_processor._hybrid_retrieve("test", [], k=5) == []

def test_hybrid_retrieve_no_match(chat_processor):
    mem_entries = [
        {"id": "1", "text": "I like apples", "timestamp": 1000},
    ]
    assert chat_processor._hybrid_retrieve("pancakes", mem_entries, k=1) == []
