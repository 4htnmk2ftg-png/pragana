# Mosaic TV

**Concept and project authorship: Daniel Wanderley Pragana**  
Recife, Pernambuco, Brazil · 31 December 2026 · Prototype v0.1

Modular television using existing Android tablets and iPads: each browser receives a portion of one video and uses a shared server clock, drift correction and per-screen delay. QR pairing, centralized controls, 1–6 rows/columns, bezel compensation, MP4/WebM upload (40 MB), direct video URL and distributed audio test.

## Run the complete prototype

The standalone `worker.mjs` contains the backend, entire frontend and local QR encoder. Deploy it on a Cloudflare Worker with an R2 bucket named `mosaic-tv` bound as `BUCKET` (see `wrangler.toml`). The controller creates a private room key; scanning the QR grants only display access. Open the worker URL, create a room, connect the tablets, and choose their positions.

Audio synchronization is experimental, not sample-accurate. Safari/iPad may require a user tap for playback and system volume adjustment. Device-specific audio latency requires physical validation. DRM streaming services are not supported. Room access expires after 24 hours without controller changes; uploaded media is stored in R2.

## Rights and attribution

Copyright © 2026 Daniel Wanderley Pragana. All rights reserved on the original project. Public availability does not grant permission to use, reproduce, modify or distribute the original code. Third-party QR code encoder (Kazuhiko Arase, MIT) and qrcode-terminal components retain their own notices and licenses; see `THIRD-PARTY-NOTICES.txt` and source headers. This repository documents the concept and version history; it does not establish patent rights or prove global novelty.
