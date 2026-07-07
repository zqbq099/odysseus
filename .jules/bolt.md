## 2025-05-14 - BM25 Memory Retrieval Optimization
**Learning:** The memory retrieval logic was performing O(N) operations (calculating average document length) inside an O(N) loop over memory entries, resulting in O(N^2) complexity. This caused a significant bottleneck as the user's memory grew.
**Action:** Always pre-calculate corpus-wide statistics (like avg_len and IDF maps) before entering per-document scoring loops in retrieval algorithms.
