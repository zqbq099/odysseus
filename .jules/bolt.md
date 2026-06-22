## 2025-05-15 - API Token Authentication Bottleneck
**Learning:** API token authentication was performing a linear scan of active tokens and executing `bcrypt.checkpw` on every request. This added significant latency (~100ms) to every authenticated API call.
**Action:** Implemented a secondary in-memory cache (`_verified_token_cache`) keyed by SHA-256 hashes of the raw tokens. This allows subsequent requests to skip the slow bcrypt verification while maintaining security and consistency through the existing cache invalidation mechanism.
