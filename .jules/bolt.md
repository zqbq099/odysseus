## 2025-05-15 - Caching Verified API Tokens
**Learning:** Bcrypt is intentionally slow (~100ms) to prevent brute-force attacks, but this becomes a bottleneck for API-heavy integrations. Caching the verification result using a fast SHA-256 hash of the token allows subsequent requests to complete in <1ms.
**Action:** Always consider a secondary verification cache for expensive cryptographic checks on authenticated paths.
