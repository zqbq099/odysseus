## 2025-05-15 - BM25 Complexity Optimization
**Learning:** Found an $O(N^2)$ complexity bottleneck in the BM25 retrieval scoring logic within `src/chat_processor.py`. The `avg_len` calculation (a sum over all memories) was happening inside the document-scoring loop, and IDF for query tokens was being recalculated for every document.
**Action:** Always pre-calculate corpus-wide constants (like `avg_len`) and query-specific values (like IDF maps) outside of the inner loop when scoring multiple items. This reduced retrieval time from ~300ms to ~5ms for 2,000 memories.
