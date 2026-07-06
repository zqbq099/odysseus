## 2025-05-22 - O(N) BM25 Scoring Optimization
**Learning:** The BM25 average document length calculation was O(N) (using sum() over all document lengths) and was being called inside the per-document scoring loop. This resulted in O(N²) complexity for memory retrieval, which becomes a major bottleneck as the number of memories grows (measured ~80x slower at 2000 entries).
**Action:** Always pull corpus-wide statistics and query-specific calculations (like IDF) outside of the per-document scoring loop to ensure O(N) retrieval complexity.
