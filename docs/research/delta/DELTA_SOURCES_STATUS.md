# DELTA SOURCES STATUS — Grimes AASTA + ICT Mentorship (v9 F0/F2)

Owner instruction (v9 F2): "Grimes AASTA + ICT mentorship transcripts if owner
supplies (S1-S10, anchors 43+); else MISSING documented verbatim."

STATUS: **MISSING — owner has not supplied the transcripts.** No delta content
was learned, no anchors 43+ were written, and no scenario derives from them.
Nothing is silently absorbed or paraphrased (honesty contract).

## Reserved

- Anchors 43+ are RESERVED for delta sources (Grimes S1-S10 / ICT mentorship).
- When the owner supplies the units, they go through the standard intake
  pipeline (wrapper strip -> PK check -> S1-S10 per-book processing -> recall
  audit -> anchors 43+ -> playbook candidates -> registry v2).

## Verbatim blocker evidence (fresh re-probe 2026-12-11, this sandbox)

| route | result 2026-12-11 | B7 (2026-12-09) original |
| --- | --- | --- |
| www.adamgrimes.com | `curl` exit 124 (timeout 15s) | exit 28 (timeout, HTTP 000) x2 |
| archive.org (advancedsearch) | `Failed to connect ... Could not connect to server` (000) | `429 Too Many Requests` then 000 |
| youtubetranscript.com | `HTTPError 403: Forbidden` | Cloudflare challenge |
| youtube.com transcripts (51-video 2022 playlist enumerated in B7) | not re-fetched: IP-blocked per B7 (`IpBlocked ... YouTube is blocking requests from your IP-allocated range`, 51/51 videos) | same |
| pirate mirrors (scribd etc.) | REFUSED per free/legal-only policy | REFUSED |

## Carry-forward from B7 (verbatim, task.md Broke section, 2026-12-10)

- Grimes AASTA: `curl` to www.adamgrimes.com -> exit 28 (timeout, HTTP 000) x2;
  WebFetch -> Error 408; www.adamhgrimes.com (HTTP 200) -> no free-PDF offer on
  live site; web.archive.org/cdx -> empty responses; archive.org -> 429 Too Many
  Requests then connection failure (000); scribd mirrors found -> REFUSED (not
  free/legal).
- ICT transcripts: youtube-transcript-api -> IpBlocked (51/51 videos incl. 2
  retries); yt-dlp -> "Sign in to confirm you're not a bot" (no cookies
  supplied); transcript sites -> Cloudflare challenge; invidious instances ->
  captcha pages. Playlist enumeration DID succeed (13 mentorship playlists +
  51-video 2022 manifest committed as evidence: inbox/fetch_ledger_b7.json).
- Wyckoff course (B2 carry-over): wyckoffanalytics.com -> Cloudflare challenge;
  archive.org -> 429/000; no PD source.

## Consequence for the build

- No Grimes/ICT-derived scenario exists in data/scenarios/registry.json or
  registry_r2.json; the `agent_derived` scenarios are labeled as such and cite
  learned-book anchors only.
- F2 signal-channel registry is AWAITING-OWNER-LIST (0 channels registered;
  see signal-ingest/channels_registry.json). G12 own-backtest validation is
  wired and enforced before any channel candidate can vote.
