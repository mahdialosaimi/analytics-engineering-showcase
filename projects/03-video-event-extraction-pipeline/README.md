# Video event extraction pipeline

Status: In development (private research pipeline, closed source).

## Problem

Post-match scoreboards show totals only. They do not show who struck first, when fights started and ended, or how ultimates were used. Logging that by hand from hours of video is slow and error-prone.

![Broadcast frame to event record](../../assets/example-video-frame-extraction.png)

## How it works

1. Streams only the video fragments it needs from YouTube, without saving full broadcasts to disk.
2. Skips replays, breaks, and highlight reels.
3. Reads the top bar (active players, ultimate charge, objective progress) and the event log (who eliminated whom).
4. Sends only tiny cropped frames of ambiguous moments to a second AI check, never the full video.
5. Runs four sanity checks before saving each map as structured data.

![Extraction validation and findings](../../assets/overview-benchmarks.png)

## Verified results

| Check | Result |
| :--- | :--- |
| Dataset processed | 74 maps (22 series, 6 broadcasts), 1,120 fights, 5,113 eliminations/deaths, 2,668 ultimate triggers |
| Completeness | 73 / 74 complete (1 false alarm from a 2-frame OCR digit typo, visually complete), 0 unresolved |
| Ultimate-trigger F1 (10-map holdout) | 0.9943 (zero false positives) vs. 0.9497 previous version |
| Death alignment (10-map holdout) | 704 / 704 (100.0%) exact scoreboard match |
| Speed | 10.1x to 15.1x realtime (40 to 65 s per 10-min map on one 8 GB VRAM GPU) |
| Automated tests | 42/42 regression tests (`pytest`, 3.93 s) + 49/49 analytics & logic-audit checks (prior run) |

## Example analytical outputs

- First knockout (single-wave fights): 84.3% win rate (n = 1,024). Untraded: 92.4% (n = 774). Traded: 59.2% (n = 250).
- Multi-wave overtime first knockout: 65.4% win rate (n = 26).
- Ultimate timing win rates: already-winning fight + extra ultimate 98.8% (n = 170), contested fight 57.4% (n = 1,982), panic last-ditch 3.7% (n = 82), mandatory last-ditch 1.9% (n = 52).

## Limits and next step

- Fight grouping approaches human-labeling consistency (0.9822 Micro B3 F1). AI boundary judging was retired at 11 / 16 (target was 13 / 16 or higher).
- Next step: lightweight CPU portrait check for assists and ultimate sub-types (0 MB extra VRAM).

## Technical details

- OpenCV, GPU OCR (TensorRT hybrid FP16/FP32 with CUDA/CPU fallback), explicit VRAM release between passes (fits 8 GB VRAM), Vision-LLM audit with Pydantic schemas, atomic temp-to-rename JSON/NDJSON writes.
- Four invariants: exact death-count checksum, elimination upper bound, mode-clock consistency, engagement-count band.
- Files: [`sample-event-schema.json`](sample-event-schema.json), [`test-scenarios.md`](test-scenarios.md).
