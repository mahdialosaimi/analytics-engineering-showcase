#!/usr/bin/env python3
"""Generate SVG diagrams and 200-DPI PNG charts matching the pure-dark design system.

Design tokens mirror the project's authentic UI language:
  Canvas: #090909 (40px subtle dot-grid)   Card: #121212   Elevated: #1C1C1C
  Border: #262626   Text: #F5F5F5 / #8E8E93 / #52525B
  Accent: #F04224 / #FF5738   Positive: #34D399   Negative: #FB7185
  Sharp radii: 4px badges, 6px cards/nodes, 7px frame.

All diagram labels are strictly architectural with zero secrets, domains,
account identifiers, or production source code. Chart 1 uses 100% synthetic
data; Chart 2 plots verified 10-map holdout benchmark metrics.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

# ---------------------------------------------------------------------------
# Authentic Pure-Dark Design Tokens
# ---------------------------------------------------------------------------
BG = "#090909"
SURFACE = "#121212"
ELEVATED = "#1C1C1C"
BORDER = "#262626"
TEXT_PRIMARY = "#F5F5F5"
TEXT_SECONDARY = "#8E8E93"
TEXT_META = "#A1A1AA"
TEXT_MUTED = "#52525B"
ACCENT = "#F04224"
ACCENT_TEXT = "#FF5738"
ACCENT_TINT = "rgba(240, 66, 36, 0.12)"
ACCENT_BORDER = "rgba(240, 66, 36, 0.45)"
POSITIVE = "#34D399"
POSITIVE_TINT = "rgba(52, 211, 153, 0.12)"
POSITIVE_BORDER = "rgba(52, 211, 153, 0.40)"
NEGATIVE = "#FB7185"
NEGATIVE_TINT = "rgba(251, 113, 133, 0.12)"
NEGATIVE_BORDER = "rgba(251, 113, 133, 0.40)"
NEUTRAL = "#52525B"

FONT_DISPLAY = "Inter Tight, Inter, Segoe UI, Arial, DejaVu Sans, sans-serif"
FONT_SANS = "Inter, Segoe UI, Arial, DejaVu Sans, sans-serif"

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def dot_grid_defs(uid: str) -> str:
    return f'''  <defs>
    <pattern id="grid-{uid}" width="40" height="40" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="1" fill="#FFFFFF" fill-opacity="0.03"/>
    </pattern>
    <radialGradient id="glow-{uid}" cx="50%" cy="0%" r="65%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0"/>
    </radialGradient>
  </defs>'''


def svg_header(width: int, height: int, uid: str, eyebrow: str, title: str, subtitle: str, status_label: str, status_color: str, status_text: str, status_border: str) -> str:
    bw = max(92, len(status_label) * 7 + 34)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">
{dot_grid_defs(uid)}
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="7" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="6.5" fill="url(#glow-{uid})"/>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="6.5" fill="url(#grid-{uid})"/>

  <!-- Eyebrow + Title -->
  <text x="32" y="34" font-family="{FONT_SANS}" font-size="10" font-weight="800" letter-spacing="1.2" fill="{TEXT_SECONDARY}">{eyebrow}</text>
  <text x="32" y="60" font-family="{FONT_DISPLAY}" font-size="22" font-weight="800" letter-spacing="-0.4" fill="{TEXT_PRIMARY}">{title}</text>
  <text x="32" y="79" font-family="{FONT_SANS}" font-size="11.5" font-weight="500" fill="{TEXT_META}">{subtitle}</text>

  <!-- Status Pill (sharp 4px radius, dot indicator, uppercase tracked) -->
  <rect x="{width - 32 - bw}" y="24" width="{bw}" height="26" rx="4" fill="{ELEVATED}" stroke="{status_border}" stroke-width="1"/>
  <circle cx="{width - 32 - bw + 14}" cy="37" r="3.5" fill="{status_color}"/>
  <text x="{width - 32 - bw + 24}" y="40.5" font-family="{FONT_SANS}" font-size="9.5" font-weight="800" letter-spacing="0.9" fill="{status_text}">{status_label}</text>

  <!-- Hairline divider -->
  <line x1="32" y1="94" x2="{width - 32}" y2="94" stroke="{BORDER}" stroke-width="1"/>
'''


def svg_card(
    x: int,
    y: int,
    w: int,
    h: int,
    kicker: str,
    title: str,
    lines: list[str],
    accent_color: str | None = None,
    dot_color: str | None = None,
) -> str:
    stroke = BORDER
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{SURFACE}" stroke="{stroke}" stroke-width="1"/>'
    ]
    if accent_color:
        parts.append(
            f'  <rect x="{x}" y="{y + 1}" width="3" height="{h - 2}" rx="1.5" fill="{accent_color}"/>'
        )
    parts.append(
        f'  <text x="{x + 16}" y="{y + 22}" font-family="{FONT_SANS}" font-size="9" font-weight="800" letter-spacing="0.9" fill="{TEXT_SECONDARY}">{kicker}</text>'
    )
    if dot_color:
        parts.append(f'  <circle cx="{x + w - 16}" cy="{y + 18}" r="3.2" fill="{dot_color}"/>')
    parts.append(
        f'  <text x="{x + 16}" y="{y + 42}" font-family="{FONT_DISPLAY}" font-size="13.5" font-weight="700" letter-spacing="-0.2" fill="{TEXT_PRIMARY}">{title}</text>'
    )
    parts.append(
        f'  <line x1="{x + 16}" y1="{y + 52}" x2="{x + w - 16}" y2="{y + 52}" stroke="{BORDER}" stroke-width="1"/>'
    )
    for idx, line in enumerate(lines):
        ly = y + 70 + idx * 17
        parts.append(
            f'  <text x="{x + 16}" y="{ly}" font-family="{FONT_SANS}" font-size="10.6" font-weight="500" fill="{TEXT_META}">{line}</text>'
        )
    return "\n".join(parts) + "\n"


def svg_arrow(x1: int, y1: int, x2: int, y2: int, color: str = TEXT_MUTED, label: str = "") -> str:
    dx, dy = x2 - x1, y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1.0)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    tip_len, tip_w = 6, 3.5
    ax, ay = x2 - ux * tip_len, y2 - uy * tip_len
    pts = f"{x2},{y2} {ax + px * tip_w:.1f},{ay + py * tip_w:.1f} {ax - px * tip_w:.1f},{ay - py * tip_w:.1f}"
    out = (
        f'  <line x1="{x1}" y1="{y1}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{color}" stroke-width="1.4"/>\n'
        f'  <polygon points="{pts}" fill="{color}"/>\n'
    )
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 7
        out += f'  <text x="{mx:.1f}" y="{my:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9" font-weight="700" letter-spacing="0.5" fill="{TEXT_SECONDARY}">{label}</text>\n'
    return out


def generate_banner() -> None:
    w, h = 1200, 310
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Analytics Engineering Showcase">
{dot_grid_defs("banner")}
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="7" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="6.5" fill="url(#glow-banner)"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="6.5" fill="url(#grid-banner)"/>

  <!-- Top Row: Owner + Status Pill -->
  <text x="48" y="48" font-family="{FONT_DISPLAY}" font-size="15" font-weight="800" letter-spacing="0.6" fill="{TEXT_PRIMARY}">MAHDI ALOSAIMI</text>
  <text x="196" y="48" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{TEXT_MUTED}">·</text>
  <text x="212" y="48" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{TEXT_SECONDARY}">Riyadh, Saudi Arabia</text>
  <text x="348" y="48" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{TEXT_MUTED}">·</text>
  <text x="364" y="48" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{TEXT_SECONDARY}">MIS Graduate</text>

  <rect x="974" y="28" width="178" height="28" rx="4" fill="{ELEVATED}" stroke="{ACCENT_BORDER}" stroke-width="1"/>
  <circle cx="990" cy="42" r="3.8" fill="{ACCENT}"/>
  <text x="1002" y="45.5" font-family="{FONT_SANS}" font-size="9.5" font-weight="800" letter-spacing="1.0" fill="{ACCENT_TEXT}">SHOWCASE ONLY</text>

  <!-- Center Hero Block -->
  <text x="48" y="122" font-family="{FONT_DISPLAY}" font-size="44" font-weight="900" letter-spacing="-1.0" fill="{TEXT_PRIMARY}">ANALYTICS &amp; SYSTEMS ENGINEERING</text>
  <text x="48" y="156" font-family="{FONT_SANS}" font-size="16" font-weight="600" fill="{TEXT_META}">Data Analyst<tspan fill="{TEXT_MUTED}">  ·  </tspan>BI &amp; Reporting<tspan fill="{TEXT_MUTED}">  ·  </tspan>Rating Systems<tspan fill="{TEXT_MUTED}">  ·  </tspan>Edge Delivery<tspan fill="{TEXT_MUTED}">  ·  </tspan>Video Extraction</text>

  <!-- Bottom 3-Card Structural Strip (exact opengraph-image layout) -->
  <rect x="48" y="196" width="352" height="78" rx="6" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="48" y="197" width="3" height="76" rx="1.5" fill="{POSITIVE}"/>
  <text x="68" y="221" font-family="{FONT_SANS}" font-size="10" font-weight="800" letter-spacing="1.0" fill="{TEXT_SECONDARY}">01 · RATING ENGINE</text>
  <circle cx="382" cy="217" r="3.2" fill="{POSITIVE}"/>
  <text x="68" y="247" font-family="{FONT_DISPLAY}" font-size="16" font-weight="700" letter-spacing="-0.2" fill="{TEXT_PRIMARY}">7 Circuits · 120+ Player Pool</text>
  <text x="68" y="264" font-family="{FONT_SANS}" font-size="10.5" font-weight="500" fill="{TEXT_SECONDARY}">Production · 1.00 Lobby-Normalized Scale</text>

  <rect x="424" y="196" width="352" height="78" rx="6" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="424" y="197" width="3" height="76" rx="1.5" fill="{POSITIVE}"/>
  <text x="444" y="221" font-family="{FONT_SANS}" font-size="10" font-weight="800" letter-spacing="1.0" fill="{TEXT_SECONDARY}">02 · EDGE DELIVERY</text>
  <circle cx="758" cy="217" r="3.2" fill="{POSITIVE}"/>
  <text x="444" y="247" font-family="{FONT_DISPLAY}" font-size="16" font-weight="700" letter-spacing="-0.2" fill="{TEXT_PRIMARY}">Workers · Storage · Edge WAF</text>
  <text x="444" y="264" font-family="{FONT_SANS}" font-size="10.5" font-weight="500" fill="{TEXT_SECONDARY}">Production · HTTP/3 · Brotli · Strict TLS</text>

  <rect x="800" y="196" width="352" height="78" rx="6" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="800" y="197" width="3" height="76" rx="1.5" fill="{ACCENT}"/>
  <text x="820" y="221" font-family="{FONT_SANS}" font-size="10" font-weight="800" letter-spacing="1.0" fill="{TEXT_SECONDARY}">03 · VIDEO PIPELINE</text>
  <circle cx="1134" cy="217" r="3.2" fill="{ACCENT}"/>
  <text x="820" y="247" font-family="{FONT_DISPLAY}" font-size="16" font-weight="700" letter-spacing="-0.2" fill="{TEXT_PRIMARY}">74 Maps · 0.9943 Event F1</text>
  <text x="820" y="264" font-family="{FONT_SANS}" font-size="10.5" font-weight="500" fill="{TEXT_SECONDARY}">In Development · 10.1×–15.1× Realtime</text>
</svg>
'''
    (ASSETS / "banner-overview.svg").write_text(svg, encoding="utf-8")


def generate_rating_engine_svg() -> None:
    w, h = 1200, 424
    parts = [
        svg_header(
            w, h, "m01",
            "MODULE 01 · ARCHITECTURE",
            "MULTI-ROLE PERFORMANCE RATING ENGINE",
            "7 Regional Circuits + Global Finals  ·  12 Finalist Teams  ·  22 Series  ·  120+ Player Pool",
            "PRODUCTION",
            POSITIVE, POSITIVE, POSITIVE_BORDER,
        )
    ]

    parts.append(svg_card(32, 118, 206, 138, "01 · INGESTION", "Desktop QC Intake", [
        "HTML / JSON / TSV parsing",
        "Clipboard capture + undo",
        "Live-event entry mode",
        "Entity autocomplete",
    ], dot_color=TEXT_MUTED))

    parts.append(svg_card(266, 118, 224, 138, "02 · VALIDATION", "Anomaly Detection", [
        "Illegal 5-player comps",
        "Zero rows & bound errors",
        "Lethality/output ratios",
        "Duplicate IDs & maps",
    ], accent_color=NEGATIVE, dot_color=NEGATIVE))

    parts.append(svg_card(518, 118, 260, 138, "03 · SCORING CORE", "Role Rating Engine", [
        "1.00 lobby-normalized",
        "Zero win bonus",
        "3 Roles → 9 Archetypes",
        "Empty-stat discounting",
    ], accent_color=ACCENT, dot_color=ACCENT))

    parts.append(svg_card(806, 118, 182, 138, "04 · RATING VIEWS", "Raw & Adjusted", [
        "Raw: intra-map impact",
        "Adjusted: Elo strength,",
        "stakes & regional",
        "context scaling",
    ], accent_color=POSITIVE, dot_color=POSITIVE))

    parts.append(svg_card(1016, 118, 152, 138, "05 · PUBLISH", "Web Exports", [
        "Summary CSVs",
        "Elo sync ledger",
        "Incremental JSON",
        "Manifest feed",
    ], dot_color=POSITIVE))

    # Bottom structural strip
    parts.append(svg_card(266, 282, 224, 102, "IMPUTATION", "Dual-Anchor Repair", [
        "Disconnects / missing",
        "Verified event counts",
        "& team output pacing",
    ]))
    parts.append(svg_card(518, 282, 260, 102, "CONSISTENCY", "2×2 Target Matrix", [
        "Win ≥ 1.10 · Draw ≥ 1.00",
        "Loss ≥ 0.90 map target",
        "4 archetype quadrants",
    ], accent_color=POSITIVE))
    parts.append(svg_card(806, 282, 362, 102, "GUARDRAILS", "Analytical Scope", [
        "Vectorized Pandas / NumPy (zero loops)",
        "Complements qualitative film review",
        "Off-stat intent & comms excluded",
    ]))

    parts.append(svg_arrow(238, 187, 266, 187, ACCENT))
    parts.append(svg_arrow(490, 187, 518, 187, ACCENT))
    parts.append(svg_arrow(778, 187, 806, 187, POSITIVE))
    parts.append(svg_arrow(988, 187, 1016, 187, POSITIVE))
    parts.append(svg_arrow(378, 256, 378, 282, TEXT_MUTED, "FLAGGED"))
    parts.append(svg_arrow(490, 333, 518, 224, TEXT_MUTED))
    parts.append(svg_arrow(648, 256, 648, 282, POSITIVE))

    parts.append(
        f'  <text x="32" y="406" font-family="{FONT_SANS}" font-size="9.5" font-weight="600" fill="{TEXT_SECONDARY}">Conceptual architecture only · Coefficients, weight matrices, parity scalars, and raw datasets are proprietary and excluded.</text>\n</svg>\n'
    )
    (ASSETS / "architecture-rating-engine.svg").write_text("".join(parts), encoding="utf-8")


def generate_edge_delivery_svg() -> None:
    w, h = 1200, 412
    parts = [
        svg_header(
            w, h, "m02",
            "MODULE 02 · VERIFIED TOPOLOGY",
            "EDGE-DELIVERED WEB ANALYTICS PLATFORM",
            "1 Worker  ·  2 Zone Routes  ·  1 Pages SPA  ·  3 Object Storage Buckets  ·  Identifiers Redacted",
            "PRODUCTION",
            POSITIVE, POSITIVE, POSITIVE_BORDER,
        )
    ]

    # Dashed Zone Frame
    parts.append(
        f'  <rect x="272" y="114" width="650" height="258" rx="6" fill="none" stroke="{BORDER}" stroke-width="1.2" stroke-dasharray="5 4"/>\n'
        f'  <rect x="288" y="104" width="196" height="19" rx="3" fill="{ELEVATED}" stroke="{BORDER}" stroke-width="1"/>\n'
        f'  <text x="386" y="116.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" font-weight="800" letter-spacing="0.9" fill="{ACCENT_TEXT}">EDGE ZONE &amp; SECURITY</text>\n'
    )

    parts.append(svg_card(32, 136, 200, 214, "CLIENT LAYER", "End-User Browsers", [
        "HTTP/3 (QUIC) enabled",
        "Brotli compression on",
        "TLS 1.2+ · Strict SSL",
        "Aggressive cache level",
        "4-hr browser TTL",
        "Medium security level",
    ], dot_color=TEXT_MUTED))

    parts.append(svg_card(292, 132, 276, 112, "TRAFFIC & WAF", "Proxy & Rulesets", [
        "Proxied A, AAAA & 3 CNAMEs",
        "Managed DDoS L7 + Free WAF",
        "3 custom WAF (2 block, 1 skip)",
    ], accent_color=POSITIVE, dot_color=POSITIVE))

    parts.append(svg_card(292, 256, 276, 100, "POLICY RULES", "Cache & Redirects", [
        "1 rate-limiting block rule",
        "1 cache rule · 2 redirects",
        "1 config · Normalization on",
    ]))

    parts.append(svg_card(612, 132, 288, 112, "EDGE COMPUTE", "Serverless Worker", [
        "2 zone routes bound",
        "1 static assets binding",
        "2 object storage bindings",
    ], accent_color=ACCENT, dot_color=ACCENT))

    parts.append(svg_card(612, 256, 288, 100, "STATIC HOSTING", "SPA Build (Pages)", [
        "Production dist output",
        "Custom domain routed",
        "No DB / KV / Queue bindings",
    ], accent_color=POSITIVE, dot_color=POSITIVE))

    parts.append(svg_card(958, 136, 210, 214, "STORAGE LAYER", "Object Storage", [
        "3 account-level buckets",
        "2 bound to edge Worker",
        "Versioned manifests",
        "Incremental JSON sync",
        "Decoupled from UI",
        "Read-optimized layer",
    ], accent_color=POSITIVE, dot_color=POSITIVE))

    parts.append(svg_arrow(232, 188, 292, 188, ACCENT, "TLS"))
    parts.append(svg_arrow(232, 306, 292, 306, TEXT_MUTED, "CACHE"))
    parts.append(svg_arrow(568, 188, 612, 188, ACCENT, "ROUTE"))
    parts.append(svg_arrow(568, 306, 612, 306, POSITIVE, "SPA"))
    parts.append(svg_arrow(900, 188, 958, 188, POSITIVE, "BIND"))

    parts.append(
        f'  <text x="32" y="394" font-family="{FONT_SANS}" font-size="9.5" font-weight="600" fill="{TEXT_SECONDARY}">Verified present only · Not provisioned: SQL DB (0), KV (0), Queues (0), bot-challenge widget (0), Early Hints (off), Worker observability (off).</text>\n</svg>\n'
    )
    (ASSETS / "architecture-edge-delivery.svg").write_text("".join(parts), encoding="utf-8")


def generate_video_pipeline_svg() -> None:
    w, h = 1200, 444
    parts = [
        svg_header(
            w, h, "m03",
            "MODULE 03 · MULTI-PASS PIPELINE",
            "AUTOMATED VIDEO EVENT EXTRACTION",
            "74 Maps  ·  1,120 Engagements  ·  5,113 Events  ·  2,668 Ability Triggers  ·  8 GB VRAM Budget",
            "IN DEVELOPMENT",
            ACCENT, ACCENT_TEXT, ACCENT_BORDER,
        )
    ]

    parts.append(svg_card(32, 118, 248, 128, "INGESTION", "Zero-Download Stream", [
        "Fragment-level streaming",
        "Keep-alive + prefetch",
        "RAM LRU fragment cache",
        "Stall-recovery watchdog",
    ], dot_color=TEXT_MUTED))

    parts.append(svg_card(316, 118, 254, 128, "PASS 0 · CPU", "Segment Scanner", [
        "Low-res keyframe sampling",
        "Broadcast HUD detection",
        "Filters replays/highlights",
        "Live progress tracking",
    ], dot_color=TEXT_MUTED))

    parts.append(svg_card(606, 118, 288, 128, "PASS 1 · GPU", "Deterministic Extract", [
        "OpenCV + hybrid OCR",
        "HUD, kill feed & ability %",
        "Mode-aware clocks & obj.",
        "1–2 FPS + boundary probes",
    ], accent_color=ACCENT, dot_color=ACCENT))

    parts.append(svg_card(930, 118, 238, 128, "VRAM GATE", "Memory Release", [
        "Explicit OCR teardown",
        "Garbage collection barrier",
        "0 MB VRAM held on exit",
        "Fits 8 GB consumer GPU",
    ], accent_color=POSITIVE, dot_color=POSITIVE))

    parts.append(svg_card(32, 284, 248, 114, "FALLBACK", "Manual Review Queue", [
        "Unresolved edge cases",
        "0 unresolved in 74 maps",
        "Cropped evidence saved",
    ], accent_color=NEGATIVE, dot_color=NEGATIVE))

    parts.append(svg_card(316, 284, 278, 114, "PASS 2 · OPTIONAL", "Selective VLM Audit", [
        "Flagged anomalies only",
        "Cropped frames (no VOD)",
        "Constrained Pydantic",
    ], accent_color=ACCENT, dot_color=ACCENT))

    parts.append(svg_card(630, 284, 264, 114, "COMMIT", "Atomic JSON / NDJSON", [
        "Temp write → atomic swap",
        "Per-map structured JSON",
        "Aggregated event ledger",
    ], accent_color=POSITIVE, dot_color=POSITIVE))

    parts.append(svg_card(930, 284, 238, 114, "RECONCILE", "4 Hard Invariants", [
        "Exact death checksum",
        "Elimination upper bound",
        "Clock & fight sanity",
    ], accent_color=POSITIVE, dot_color=POSITIVE))

    parts.append(svg_arrow(280, 182, 316, 182, TEXT_MUTED))
    parts.append(svg_arrow(570, 182, 606, 182, ACCENT))
    parts.append(svg_arrow(894, 182, 930, 182, POSITIVE))

    parts.append(
        f'  <path d="M 1049 246 L 1049 266 L 455 266 L 455 284" fill="none" stroke="{POSITIVE}" stroke-width="1.4"/>\n'
        f'  <polygon points="455,284 451.5,278 458.5,278" fill="{POSITIVE}"/>\n'
        f'  <text x="752" y="261" text-anchor="middle" font-family="{FONT_SANS}" font-size="9" font-weight="700" letter-spacing="0.6" fill="{TEXT_SECONDARY}">ISSUES &gt; 0 · SEQUENTIAL GPU HANDOFF</text>\n'
    )

    parts.append(svg_arrow(316, 341, 280, 341, NEGATIVE, "EDGE"))
    parts.append(svg_arrow(594, 341, 630, 341, POSITIVE, "VALID"))
    parts.append(svg_arrow(894, 341, 930, 341, POSITIVE))

    parts.append(
        f'  <text x="32" y="424" font-family="{FONT_SANS}" font-size="9.5" font-weight="600" fill="{TEXT_SECONDARY}">Throughput: 10.1×–15.1× realtime (40–65 s per 10-min 720p30 map on 8 GB VRAM) · Pixel ROI coordinates &amp; internal prompts excluded.</text>\n</svg>\n'
    )
    (ASSETS / "architecture-video-pipeline.svg").write_text("".join(parts), encoding="utf-8")


def generate_consistency_chart() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": BORDER,
        "axes.linewidth": 1.0,
    })

    fig, ax = plt.subplots(figsize=(9.6, 5.8), dpi=200)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(SURFACE)

    border_rect = FancyBboxPatch(
        (0.008, 0.012), 0.984, 0.976,
        boxstyle="round,pad=0.0,rounding_size=0.012",
        transform=fig.transFigure,
        fill=False, edgecolor=BORDER, linewidth=1.2, zorder=10,
    )
    fig.patches.append(border_rect)

    players = [
        ("SYN-T01", 1.13, 81, "Tank"),
        ("SYN-D01", 1.17, 74, "Damage"),
        ("SYN-S01", 1.09, 78, "Support"),
        ("SYN-D02", 1.11, 68, "Damage"),
        ("SYN-D03", 1.14, 48, "Damage"),
        ("SYN-T02", 1.06, 53, "Tank"),
        ("SYN-D04", 1.08, 42, "Damage"),
        ("SYN-S02", 0.98, 76, "Support"),
        ("SYN-T03", 0.96, 69, "Tank"),
        ("SYN-S03", 0.99, 64, "Support"),
        ("SYN-D05", 0.94, 49, "Damage"),
        ("SYN-T04", 0.89, 39, "Tank"),
        ("SYN-S04", 0.92, 44, "Support"),
        ("SYN-D06", 0.86, 33, "Damage"),
    ]

    x_split, y_split = 1.00, 60.0
    ax.axvspan(x_split, 1.24, ymin=(y_split - 24) / 68, ymax=1.0, color=POSITIVE, alpha=0.07, zorder=0)
    ax.axvspan(x_split, 1.24, ymin=0.0, ymax=(y_split - 24) / 68, color=ACCENT, alpha=0.05, zorder=0)
    ax.axvspan(0.82, x_split, ymin=(y_split - 24) / 68, ymax=1.0, color=NEUTRAL, alpha=0.06, zorder=0)
    ax.axvspan(0.82, x_split, ymin=0.0, ymax=(y_split - 24) / 68, color=NEGATIVE, alpha=0.05, zorder=0)

    ax.axvline(x_split, color=POSITIVE, linestyle="--", linewidth=1.1, alpha=0.85, zorder=1)
    ax.axhline(y_split, color=POSITIVE, linestyle="--", linewidth=1.1, alpha=0.85, zorder=1)

    q_style = dict(fontsize=8.6, fontweight="bold", alpha=0.95)
    ax.text(1.228, 89.2, "RELIABLE STAR", ha="right", va="top", color=POSITIVE, **q_style)
    ax.text(1.228, 26.8, "HIGH PEAK CARRY", ha="right", va="bottom", color=ACCENT_TEXT, **q_style)
    ax.text(0.832, 89.2, "STEADY FLOOR", ha="left", va="top", color=TEXT_SECONDARY, **q_style)
    ax.text(0.832, 26.8, "LOW IMPACT", ha="left", va="bottom", color=NEGATIVE, **q_style)

    role_colors = {"Tank": POSITIVE, "Damage": ACCENT, "Support": TEXT_META}
    role_markers = {"Tank": "s", "Damage": "o", "Support": "^"}

    for role in ["Tank", "Damage", "Support"]:
        subset = [p for p in players if p[3] == role]
        ax.scatter(
            [p[1] for p in subset],
            [p[2] for p in subset],
            s=86,
            c=role_colors[role],
            marker=role_markers[role],
            edgecolors=BG,
            linewidths=0.9,
            label=f"{role} (synthetic)",
            zorder=4,
        )

    offsets = {
        "SYN-T01": (0, 8), "SYN-D01": (0, 8), "SYN-S01": (-4, -13), "SYN-D02": (0, -13),
        "SYN-D03": (0, 8), "SYN-T02": (0, 8), "SYN-D04": (0, -13), "SYN-S02": (0, 8),
        "SYN-T03": (0, 8), "SYN-S03": (4, -13), "SYN-D05": (0, 8), "SYN-T04": (0, -13),
        "SYN-S04": (0, 8), "SYN-D06": (0, 8),
    }
    for pid, xv, yv, _ in players:
        ox, oy = offsets.get(pid, (0, 8))
        ax.annotate(pid, (xv, yv), xytext=(ox, oy), textcoords="offset points", ha="center", fontsize=7.2, color=TEXT_PRIMARY, zorder=5)

    ax.set_xlim(0.82, 1.24)
    ax.set_ylim(24, 92)
    ax.set_xticks([0.85, 0.90, 0.95, 1.00, 1.05, 1.10, 1.15, 1.20])
    ax.set_yticks([30, 40, 50, 60, 70, 80, 90])
    ax.tick_params(colors=TEXT_SECONDARY, labelsize=8.4, length=3)
    ax.grid(color=BORDER, linestyle=":", linewidth=0.7, alpha=0.8)

    ax.set_xlabel("LOBBY-NORMALIZED RATING (1.00 = MAP LOBBY AVERAGE)", color=TEXT_SECONDARY, fontsize=8.2, fontweight="bold", labelpad=9)
    ax.set_ylabel("CONSISTENCY (%)", color=TEXT_SECONDARY, fontsize=8.2, fontweight="bold", labelpad=9)

    leg = ax.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3,
        frameon=True, facecolor=ELEVATED, edgecolor=BORDER, fontsize=8.0, labelcolor=TEXT_PRIMARY,
    )
    leg.get_frame().set_linewidth(0.8)

    fig.text(0.095, 0.944, "MODULE 01  ·  SYNTHETIC ILLUSTRATION", fontsize=7.6, fontweight="bold", color=TEXT_SECONDARY)
    fig.text(0.095, 0.896, "RATING VS. OUTCOME-ADJUSTED CONSISTENCY", fontsize=13.6, fontweight="bold", color=TEXT_PRIMARY)
    fig.text(0.095, 0.861, "Synthetic Data  ·  Targets: Win ≥ 1.20  ·  Draw ≥ 1.00  ·  Loss ≥ 0.80", fontsize=8.6, color=TEXT_META)

    fig.subplots_adjust(left=0.095, right=0.96, top=0.825, bottom=0.20)
    fig.savefig(ASSETS / "chart-consistency-matrix.png", dpi=200, facecolor=BG)
    plt.close(fig)


def generate_extraction_benchmarks_chart() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": BORDER,
        "axes.linewidth": 1.0,
    })

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.2, 5.3), dpi=200,
        gridspec_kw={"width_ratios": [1.35, 1.0]},
    )
    fig.patch.set_facecolor(BG)

    border_rect = FancyBboxPatch(
        (0.008, 0.012), 0.984, 0.976,
        boxstyle="round,pad=0.0,rounding_size=0.012",
        transform=fig.transFigure,
        fill=False, edgecolor=BORDER, linewidth=1.2, zorder=10,
    )
    fig.patches.append(border_rect)

    metrics = ["Precision", "Recall", "F1 Score"]
    legacy = [0.9847, 0.9171, 0.9497]
    current = [1.0000, 0.9886, 0.9943]
    x = np.arange(len(metrics))
    width = 0.34

    ax1.set_facecolor(SURFACE)
    b1 = ax1.bar(x - width / 2, legacy, width, label="Legacy Baseline", color=NEUTRAL, edgecolor=BG, linewidth=0.8, zorder=3)
    b2 = ax1.bar(x + width / 2, current, width, label="Current Pipeline", color=ACCENT, edgecolor=BG, linewidth=0.8, zorder=3)

    ax1.set_ylim(0.84, 1.03)
    ax1.set_xticks(x)
    ax1.set_xticklabels(metrics, color=TEXT_PRIMARY, fontsize=9, fontweight="bold")
    ax1.set_yticks([0.85, 0.90, 0.95, 1.00])
    ax1.tick_params(colors=TEXT_SECONDARY, labelsize=8.3)
    ax1.grid(axis="y", color=BORDER, linestyle=":", linewidth=0.7, zorder=0)
    ax1.set_title("ABILITY / EVENT EXTRACTION (n = 350)", color=TEXT_SECONDARY, fontsize=8.4, fontweight="bold", pad=10)

    for bar in b1:
        val = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 0.004, f"{val:.4f}", ha="center", va="bottom", fontsize=7.6, color=TEXT_META)
    for bar in b2:
        val = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 0.004, f"{val:.4f}", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color=TEXT_PRIMARY)

    leg1 = ax1.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2,
        frameon=True, facecolor=ELEVATED, edgecolor=BORDER, fontsize=7.9, labelcolor=TEXT_PRIMARY,
    )
    leg1.get_frame().set_linewidth(0.8)

    s_labels = [
        "Exact Boundary\n(125 / 141)",
        "Micro B³ F1\n(Grouping)",
        "Macro B³ F1\n(Grouping)",
        "Death Alignment\n(704 / 704)",
    ]
    s_vals = [125 / 141, 0.9822, 0.9834, 1.0000]
    y_pos = np.arange(len(s_labels))

    ax2.set_facecolor(SURFACE)
    bars2 = ax2.barh(y_pos, s_vals, height=0.52, color=POSITIVE, edgecolor=BG, linewidth=0.8, zorder=3)
    ax2.set_xlim(0.75, 1.07)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(s_labels, color=TEXT_PRIMARY, fontsize=8.2)
    ax2.set_xticks([0.80, 0.90, 1.00])
    ax2.tick_params(colors=TEXT_SECONDARY, labelsize=8.3)
    ax2.grid(axis="x", color=BORDER, linestyle=":", linewidth=0.7, zorder=0)
    ax2.set_title("STRUCTURAL HOLDOUT QUALITY", color=TEXT_SECONDARY, fontsize=8.4, fontweight="bold", pad=10)

    for bar, val, is_pct in zip(bars2, s_vals, [True, False, False, True]):
        ax2.text(
            val + 0.006, bar.get_y() + bar.get_height() / 2,
            f"{val * 100:.1f}%" if is_pct else f"{val:.4f}",
            va="center", ha="left", fontsize=7.8, fontweight="bold", color=TEXT_PRIMARY,
        )

    fig.text(0.068, 0.942, "MODULE 03  ·  10-MAP HOLDOUT BENCHMARK", fontsize=7.6, fontweight="bold", color=TEXT_SECONDARY)
    fig.text(0.068, 0.893, "VIDEO EXTRACTION VALIDATION: LEGACY VS. CURRENT", fontsize=13.4, fontweight="bold", color=TEXT_PRIMARY)
    fig.text(0.068, 0.856, "0 Survivor Violations  ·  TP 346 / FP 0 / FN 4 vs. Legacy TP 321 / FP 5 / FN 29", fontsize=8.5, color=TEXT_META)
    fig.text(0.068, 0.030, "Measured on single 8 GB VRAM consumer GPU at 720p30  ·  10.1×–15.1× realtime throughput", fontsize=7.9, color=TEXT_SECONDARY)

    fig.subplots_adjust(left=0.068, right=0.965, top=0.79, bottom=0.19, wspace=0.36)
    fig.savefig(ASSETS / "chart-extraction-benchmarks.png", dpi=200, facecolor=BG)
    plt.close(fig)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    generate_banner()
    generate_rating_engine_svg()
    generate_edge_delivery_svg()
    generate_video_pipeline_svg()
    generate_consistency_chart()
    generate_extraction_benchmarks_chart()
    print(f"Generated 6 visual assets (authentic pure-dark design system) in {ASSETS}")


if __name__ == "__main__":
    main()
