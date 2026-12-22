<p align="center">
  <img src="assets/banner-overview.png" alt="Mahdi Alosaimi, Data and Analytics Engineering" width="100%" />
</p>

Mahdi Alosaimi · Riyadh, Saudi Arabia · [LinkedIn](https://linkedin.com/in/mahdi-alosaimi) · [mahdialosaimi0@gmail.com](mailto:mahdialosaimi0@gmail.com)

Closed source. Visual walkthroughs, sample schemas, and verified counts only. Production code, weights, and raw databases are private.

---

<p align="center">
  <img src="assets/example-single-match-rating.png" alt="Twisted Minds vs. Al Qadsiah single-map rating example" width="100%" />
</p>

<p align="center">
  <img src="assets/overview-edge-delivery.png" alt="Edge web analytics delivery architecture and verified configuration" width="100%" />
</p>

<p align="center">
  <img src="assets/example-video-frame-extraction.png" alt="Broadcast frame to structured event record example" width="100%" />
</p>

<p align="center">
  <img src="assets/overview-benchmarks.png" alt="Video extraction validation and findings" width="100%" />
</p>

---

## Project details

| Module | Status | Write-up | Sample data |
| :--- | :--- | :--- | :--- |
| Rating engine | Production | [01-multi-role-rating-engine](projects/01-multi-role-rating-engine/README.md) | [output schema](projects/01-multi-role-rating-engine/sample-output-schema.json) |
| Edge web delivery | Production | [02-edge-web-analytics-platform](projects/02-edge-web-analytics-platform/README.md) | [manifest schema](projects/02-edge-web-analytics-platform/sample-manifest-schema.json) |
| Video extraction | In development | [03-video-event-extraction-pipeline](projects/03-video-event-extraction-pipeline/README.md) | [event schema](projects/03-video-event-extraction-pipeline/sample-event-schema.json) · [tests](projects/03-video-event-extraction-pipeline/test-scenarios.md) |

## Technical stack

- **Data:** Python (`pandas`, `numpy`), vectorized scoring, Elo adjustment, dual-anchor imputation, CSV/JSON/NDJSON
- **QA & tooling:** CustomTkinter, Pydantic, `pytest` (42/42 passing regression suite; 49/49 logic-audit prior run)
- **Vision & AI:** OpenCV, GPU OCR (TensorRT FP16/FP32 with CUDA/CPU fallback), selective Vision-LLM audit inside 8 GB VRAM
- **Web delivery:** Cloudflare proxied DNS, Workers (1), Pages (1), object storage (3 buckets), WAF, rate limiting, HTTP/3, Brotli
