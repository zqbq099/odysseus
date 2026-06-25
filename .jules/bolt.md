## 2026-06-25 - API Token Authentication Cache
**Learning:** Bcrypt is a deliberate CPU bottleneck designed for security, but calling it on every API request in a high-frequency middleware blocks the event loop for ~350ms, causing significant latency and throughput issues.
**Action:** Use a secure, time-limited, and cross-checked in-memory verification cache (keyed by SHA-256 hash) to bypass slow bcrypt checks for already-verified tokens on hot paths.
