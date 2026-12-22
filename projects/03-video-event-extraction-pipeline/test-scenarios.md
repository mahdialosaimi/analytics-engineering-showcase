# Automated Test Summary (Module 03)

High-level summary of regression and invariant checks. Test fixtures, coordinates, and source code are excluded.

| Suite | Result | Scope |
| :--- | :---: | :--- |
| **Pass-1 regression (`pytest`)** | **42 / 42 passing** (`3.93 s`) | HUD state transitions, OCR noise guards, clocks, boundaries |
| **Tier 4 & logic audit** | **49 / 49 passing** *(prior run, unchanged)* | Outcome tags, resource efficiency, invariant checks |
| **10-map holdout eval** | **704 / 704 deaths · 0 survivor violations** | B³ grouping F1 and 1:1 event alignment |

## What is tested

- **OCR noise guards:** Multi-tick checks reject 1–2 frame charge spikes while keeping real rapid gains.
- **Pre-unlock gating:** Blocks ability triggers before initial unlock cues.
- **Fades & cutaways:** Keeps pending death events when HUD overlays fade or cut to non-HUD shots.
- **Replay wipes:** Clears pending state on replay/highlight stingers to stop duplicate events.
- **Static clocks:** Frozen pre-round clocks do not trigger false broadcast-drop alerts.
- **Speed guards:** Rejects impossible OCR meter jumps on objective progress.
- **Round-end & OT tails:** Suppresses post-round noise and extends capture during overtime.
- **Low-bitrate retries:** Upscaled OCR retries recover soft 720p rebroadcast frames.
- **Reconciliation invariants:** Exact death checksum, elimination upper bound, survivor count math, and atomic temp-to-rename writes.
