# Edge web analytics delivery

Status: Production (closed source). Account IDs, zone IDs, domains, bucket names, and tokens are omitted.

## Problem

When a tournament ends and visitors check rankings at the same time, stats need to load quickly and stay protected without running always-on servers or databases.

## How it works

- **Pages (static frontend UI):** Pre-built site served from edge locations close to the visitor.
- **Worker (data/route handler):** Serves versioned JSON files from cloud storage, so updating match data does not require rebuilding the site.
- Edge and browser caching absorb repeat reads during traffic spikes.
- Managed DDoS, WAF, and rate-limiting rules filter abusive traffic before it reaches compute.

![Edge delivery architecture and verified configuration](../../assets/overview-edge-delivery.png)

## Architecture summary

| Area | Setup | Role |
| :--- | :--- | :--- |
| DNS proxy | Proxied routing | Hides origin routing and terminates TLS at the edge |
| Transport | Strict SSL, TLS 1.2+, HTTP/3, Brotli | Encrypted, compressed delivery |
| Caching | Aggressive edge caching, 4-hour browser TTL | Absorbs repeat dashboard reads |
| Security | Managed DDoS, WAF, custom block rules, rate limiting | Filters abuse before it hits compute |
| Compute and storage | 1 Worker (2 routes, static assets + storage bindings), 1 Pages site, 3 storage buckets | Decouples UI deploys from data updates |

Not used: SQL database, key-value store, message queues.

## Sample payload

Synthetic manifest using placeholder URLs: [`sample-manifest-schema.json`](sample-manifest-schema.json).
