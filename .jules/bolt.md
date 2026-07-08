## 2025-05-15 - BM25 Retrieval Complexity Optimization
**Learning:** The memory retrieval logic was using a BM25-inspired scoring algorithm with O(N²) complexity because it recalculated the average document length and Inverse Document Frequency (IDF) for every entry in the corpus. For 2000 entries, this caused a measurable lag of ~330ms.
**Action:** Always hoist corpus-level constants (like average length and IDF maps) outside of the per-entry scoring loop to achieve O(N) complexity. This optimization provided an ~8x speedup in this specific implementation.
