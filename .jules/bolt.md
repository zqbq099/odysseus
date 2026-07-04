## 2025-05-15 - BM25 O(N²) Retrieval Bottleneck
**Learning:** Re-calculating corpus-wide statistics like `avg_len` or `idf` inside a per-document scoring loop leads to $O(N^2)$ complexity, causing severe latency (multi-second delays) as memory size grows.
**Action:** Always pre-calculate corpus-level constants (`avg_len`, `idf_map`) before entering the document-level scoring loop.
