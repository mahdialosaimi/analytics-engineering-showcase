# Automated Test Summary (Module 03)

High-level summary of regression and invariant checks. Test fixtures, coordinates, and source code are excluded.

| Suite | Result | Scope |
| :--- | :---: | :--- |
| **Combined regression suite (`pytest`)** | **61 / 61 passing** (`5.49 s`) | Scoreboard capture/OCR, Pass-1 extraction, Tier 4 analytics, logic audit |
| **10-map holdout eval** | **704 / 704 deaths · 0 survivor violations** | B3 grouping F1 (`0.9831` micro / `0.9858` macro), `0.9943` ultimate F1 |
| **Full 74-map scoreboard audit** | **72 / 72 exact 10-player deaths** | End-of-map WebP capture + OCR (`0` death or elimination-bound violations) |

## What is tested

- **OCR noise guards:** Multi-tick checks reject 1–2 frame charge spikes while keeping real rapid gains.
- **Pre-unlock gating:** Blocks ultimate triggers before initial unlock cues.
- **Fades & cutaways:** Retracts mid-round fade deaths if a player revives quickly with no kill-feed confirmation, while keeping real deaths.
- **Replay wipes:** Clears pending state on replay/highlight stingers without dropping live post-stinger kills.
- **Non-death icon templates:** Resolution-scaled matching drops non-death ability-end rows at both 720p and 1080p.
- **Static clocks & speed guards:** Frozen pre-round clocks avoid false drop alerts; impossible meter jumps are rejected.
- **Round-end & OT tails:** Suppresses post-round noise (Control/Flashpoint map-end checks) and extends capture during overtime.
- **Stream resilience:** Reactive cooldown engages only on HTTP 429/403 or stalls (`0 ms` overhead on healthy streams).
- **Reconciliation invariants:** Exact death checksum, elimination upper bound, survivor count math, and atomic temp-to-rename writes.
