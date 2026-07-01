## 2025-06-21 - Memory Retrieval Optimization
**Learning:** Memory retrieval in `_hybrid_retrieve` (src/chat_processor.py) was optimized by pre-calculating BM25 constants (`avg_len` and `idf_map`) outside the per-entry retrieval loop. This reduces complexity from O(N²) to O(N), providing a significant speedup (measured at ~8x improvement for 5000 entries).
**Action:** Always look for invariants or aggregate calculations inside hot loops, especially when the loop iterates over user-controlled data sets like chat history or memories.
