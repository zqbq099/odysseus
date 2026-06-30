## 2025-05-15 - Optimized BM25 Memory Retrieval
**Learning:** Recalculating collection-wide statistics (like average document length and Inverse Document Frequency) inside a loop that iterates over all memory entries results in O(N²) complexity. For 5000 memories, this caused the retrieval time to spike to ~2 seconds.
**Action:** Pre-calculate all loop-invariant statistics (avg_len, IDF maps) outside of scoring loops to maintain O(N) complexity and ensure sub-100ms retrieval times.
