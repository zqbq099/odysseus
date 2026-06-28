# Bolt's Performance Journal

This journal tracks critical performance-related learnings.

## 2026-06-28 - O(N^2) complexity in memory retrieval
**Learning:** Memory retrieval used O(N^2) complexity because `avg_len` was being re-calculated for the entire corpus within the scoring loop for each memory entry. With 5000 entries, this resulted in 25 million length summations.
**Action:** Always pre-calculate corpus-level statistics (like `avg_len` and IDF maps) outside of per-entry loops to maintain O(N) performance.
