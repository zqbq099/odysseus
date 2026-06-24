## 2025-05-15 - API Token Auth Cache
**Learning:** Bcrypt is intentionally slow (~350ms) to prevent brute-force attacks on stored hashes, but performing this check on every API request introduces significant overhead. SHA-256 is fast and secure for use as a cache key when the secret itself is high-entropy (like an API token).
**Action:** Use an in-memory cache for verified secrets, cross-referenced against a primary authority to handle revocation, to achieve sub-millisecond authentication overhead.
