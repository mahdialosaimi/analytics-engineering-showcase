# Video event extraction pipeline

Status: In development (private research pipeline, closed source).

## Problem

Post-match scoreboards show totals only. They do not show who struck first, when fights started and ended, or how ultimates were used. Logging that by hand from hours of video is slow and error-prone.

![Broadcast frame to event record](../../assets/example-video-frame-extraction.png)

## How it works

1. Streams only the video fragments it needs from YouTube, without saving full broadcasts to disk.
2. Skips replays, breaks, and highlight reels.
3. Reads the top bar (active players, ultimate charge, objective progress) and the event log (who eliminated whom).
4. Captures end-of-map scoreboard frames and extracts player totals via OCR to cross-check every map.
5. Sends only tiny cropped frames of ambiguous moments to a second AI check, never the full video.
6. Runs four sanity checks before saving each map as structured data.

![Extraction validation and findings](../../assets/overview-benchmarks.png)

## Verified results

| Check | Result |
| :--- | :--- |
| Dataset processed | 74 maps (22 series, 6 broadcasts), 1,113 fights, 5,113 eliminations/deaths, 2,655 ultimate triggers |
| VOD integrity | 72 / 74 complete (2 false positives: 2-frame OCR typo and brief teamfight flash, visually confirmed continuous), 0 unresolved |
| End-of-map scoreboards | 72 / 74 captured (WebP q90, avg 101.7 KB, 7.15 MB total); OCR at 279 ms/map achieved 72 / 72 exact all-10-player death match (0 violations) and 71 / 72 complete all-6 stats |
| Ultimate-trigger F1 (10-map holdout) | 0.9943 (zero false positives) |
| Death alignment (10-map holdout) | 704 / 704 (100.0%) death conservation (696 / 704 within 2.5 s) |
| Fight grouping (10-map holdout) | 0.9831 Micro B3 F1, 0.9858 Macro B3 F1, 119 / 141 (84.4%) exact fights, 0 survivor violations |
| Speed | 13.4x to 19.4x realtime (~31 to 45 s per 10-min map on one 8 GB VRAM GPU; 72-map rerun in 74.9 min) |
| Automated tests | 61 / 61 passing (`pytest`, 5.49 s across scoreboard, Pass-1, Tier 4, and logic-audit suites) |

## Example analytical outputs

- First knockout (single-wave fights): 84.2% win rate (n = 1,020). Untraded: 92.2% (n = 774). Traded: 58.9% (n = 246).
- Multi-wave overtime first knockout: 65.4% win rate (n = 26).
- Ultimate timing win rates: already-winning fight + extra ultimate 98.2% (n = 167), contested fight 57.3% (n = 1,978), panic last-ditch 3.7% (n = 82), mandatory last-ditch 2.0% (n = 51).

## Limits and next step

- Fight grouping approaches human-labeling consistency (0.9831 Micro B3 F1). AI boundary judging was retired at 11 / 16 (target was 13 / 16 or higher).
- Next step: lightweight CPU portrait check for assists and ultimate sub-types (0 MB extra VRAM).

## Technical details

- OpenCV, GPU OCR (TensorRT hybrid FP16/FP32 with CUDA/CPU fallback), resolution-scaled non-death icon template matching, reactive HTTP 429/403 cooldown, explicit VRAM release between passes (fits 8 GB VRAM), Vision-LLM audit with Pydantic schemas, atomic temp-to-rename JSON/NDJSON writes.
- Four invariants: exact death-count checksum, elimination upper bound, mode-clock consistency, engagement-count band.
- Files: [`sample-event-schema.json`](sample-event-schema.json), [`test-scenarios.md`](test-scenarios.md).
