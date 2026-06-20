
## 2026-06-20 - [Fast API Token Verification Cache]
**Learning:** API token authentication was hitting `bcrypt.checkpw` on every request, adding ~100-340ms of latency per call. This is a common bottleneck when using secure password hashing for frequently-used API keys.
**Action:** Implement a two-level cache. Level 1: DB to memory map (pre-hashed). Level 2: Raw token to verification result (SHA-256 keyed). Level 2 bypasses bcrypt entirely for recently seen tokens. Ensure invalidation on token CRUD.
